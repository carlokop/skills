#!/usr/bin/env python3
"""decision-inbox (B8, CONCEPT, niet geactiveerd). Zie README.md.

Inbox-items als bestanden in <hoofdcheckout>/.devloop/inbox/ volgens het sjabloon van 04 par. 4.
Alleen standaardbibliotheek, geen netwerk. Schrijft nooit buiten --dir.
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = geweigerd (regel geschonden), 2 = invoerfout.
"""
import argparse
import datetime
import glob
import json
import os
import re
import sys

TYPEN = ("development starten", "batch starten", "escalatie", "planafwijking", "PR klaar", "release-go",
         "backlog bijna leeg", "vragenpakket", "design system", "ontwerp goedkeuren", "modelkeuze",
         "open securityrisico")
URGENTIE = ("geel", "rood")
MAX_VRAGEN = 6                      # vragenbudget per pakket (06 par. 5; startwaarde)
NIET_ZELF_BESLISSEN = ("modelkeuze", "open securityrisico", "release-go", "design system", "planafwijking")


def uit(obj, code=0):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def weiger(reden):
    uit({"uitslag": "GEWEIGERD", "reden": reden}, 1)


def inbox(a):
    return os.path.join(a.dir, "inbox")


def kop_en_tekst(pad):
    tekst = open(pad, encoding="utf-8").read()
    kop = {}
    m = re.match(r"---\n(.*?)\n---\n", tekst, re.S)
    for r in (m.group(1).splitlines() if m else []):
        k, _, v = r.partition(":")
        v = v.strip()
        try:
            v = json.loads(v) if v.startswith('"') else v
        except ValueError:
            pass
        kop[k.strip()] = v
    return kop, tekst


def items(a):
    res = []
    for pad in sorted(glob.glob(os.path.join(inbox(a), "INB-*.md"))):
        if os.path.islink(pad):  # een symlink wordt niet gelezen of gevolgd (P3-H)
            res.append({"id": re.match(r"INB-\d+", os.path.basename(pad)).group(0) if re.match(r"INB-\d+", os.path.basename(pad))
                        else os.path.basename(pad), "status": "symlink", "bestand": pad})
            continue
        kop, tekst = kop_en_tekst(pad)
        if not re.match(r"---\n(.*?)\n---\n", tekst, re.S):  # item zonder kop: niet crashen, wel zichtbaar maken
            kop["status"] = "geen-kop"
        m = re.match(r"INB-\d+", os.path.basename(pad))
        kop.setdefault("id", m.group(0) if m else os.path.basename(pad))
        kop.setdefault("status", "onbekend")
        kop["bestand"] = pad
        res.append(kop)
    return res


def nieuw_id(a):
    nrs = [int(m.group(1)) for i in items(a) if (m := re.match(r"INB-(\d+)", i["id"]))]
    return f"INB-{max(nrs, default=0) + 1:03d}"


def schrijf_item(a, kop, body, titel):
    os.makedirs(inbox(a), exist_ok=True)
    iid = nieuw_id(a)
    slug = re.sub(r"[^a-z0-9]+", "-", titel.lower()).strip("-")[:40]
    pad = os.path.join(inbox(a), f"{iid}-{slug}.md")
    kop = {"id": iid, **kop, "aangemaakt": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    tekst = "---\n" + "\n".join(f'{k}: {v if not isinstance(v, str) or re.fullmatch(r"[A-Za-z0-9_.-]+", v) else json.dumps(v, ensure_ascii=False)}'
                                for k, v in kop.items()) + "\n---\n" + body
    with open(pad, "x", encoding="utf-8") as f:  # nooit overschrijven
        f.write(tekst)
    return iid, pad


def cmd_nieuw(a):
    if a.type not in TYPEN:
        uit({"uitslag": "FOUT", "reden": f"onbekend type; kies uit: {', '.join(TYPEN)}"}, 2)
    if a.type == "vragenpakket":
        weiger("gebruik 'pakket' voor een vragenpakket")
    if not a.aanbeveling.strip():
        weiger("geen item zonder aanbevolen keuze")
    if len(a.optie) < 2:
        weiger("minstens twee opties (A en B) met gevolgen")
    if a.standaard and (a.risicovol or a.type in NIET_ZELF_BESLISSEN):
        weiger("geen standaardantwoord bij een risicovol item of een besluit dat de gebruiker zelf neemt")
    if a.type == "backlog bijna leeg" and any(i.get("type") == a.type and i["status"] == "open" for i in items(a)):
        weiger("er is al een open verzoek voor de backlog-drempel (een tegelijk, G-14)")
    body = (f"[{a.type}] {a.titel}   urgentie {a.urgentie}\n"
            f"Context: {a.context}\nAanbevolen keuze: {a.aanbeveling}\nOpties en gevolgen:\n"
            + "".join(f"- {o}\n" for o in a.optie)
            + (f"Standaardantwoord als je niet reageert: {a.standaard}\n" if a.standaard else ""))
    kop = {"type": a.type, "titel": a.titel, "urgentie": a.urgentie, "status": "open", "taak": a.taak,
           "blokkerend": "ja" if a.blokkerend else "nee", "risicovol": "ja" if a.risicovol else "nee"}
    iid, pad = schrijf_item(a, kop, body, a.titel)
    uit({"uitslag": "OK", "id": iid, "bestand": pad,
         "onderbreekt_actief": a.urgentie == "rood" and a.blokkerend})


def cmd_pakket(a):
    try:
        vragen = json.load(open(a.vragen, encoding="utf-8"))
    except (OSError, ValueError) as e:
        uit({"uitslag": "FOUT", "reden": str(e)}, 2)
    if not isinstance(vragen, list) or not vragen:
        uit({"uitslag": "FOUT", "reden": "vragenbestand moet een lijst met vragen zijn"}, 2)
    if len(vragen) > a.budget:
        weiger(f"{len(vragen)} vragen is meer dan het budget van {a.budget}; prioriteer")
    regels = []
    for n, v in enumerate(vragen, 1):
        for veld in ("vraag", "waarom"):
            if not str(v.get(veld, "")).strip():
                weiger(f"vraag {n}: veld {veld} ontbreekt")
        if not v["vraag"].startswith("Het gaat om"):
            weiger(f"vraag {n}: begint niet met 'Het gaat om'")
        if v.get("standaard") and (v.get("risicovol") or v.get("product")):
            weiger(f"vraag {n}: geen standaardantwoord bij een productkeuze of risicovolle keuze")
        regels.append(f"{n}. {v['vraag']}\n   Waarom: {v['waarom']}\n"
                      f"   Standaardantwoord: {v.get('standaard') or 'geen (de afhankelijke taak blijft wachten)'}\n"
                      f"   Blokkerend: {'ja' if v.get('blokkerend') else 'nee'}   "
                      f"Risicovol of onomkeerbaar: {'ja' if v.get('risicovol') else 'nee'}\n")
    risicovol = any(v.get("risicovol") for v in vragen)
    blokkerend = any(v.get("blokkerend") for v in vragen)
    urgentie = "rood" if risicovol and blokkerend else "geel"
    titel = f"Vragenpakket {a.plan}"
    body = (f"[vragenpakket] {titel}   urgentie {urgentie}\nContext: {len(vragen)} vragen bij plan {a.plan}\n"
            f"Aanbevolen keuze: {a.aanbeveling}\n" + "".join(regels))
    kop = {"type": "vragenpakket", "titel": titel, "urgentie": urgentie, "status": "open", "taak": "",
           "blokkerend": "ja" if blokkerend else "nee", "risicovol": "ja" if risicovol else "nee",
           "aantal_vragen": len(vragen)}
    iid, pad = schrijf_item(a, kop, body, titel)
    uit({"uitslag": "OK", "id": iid, "bestand": pad, "vragen": len(vragen)})


def cmd_lijst(a):
    ii = [i for i in items(a) if not a.status or i["status"] == a.status]
    uit({"uitslag": "OK", "aantal": len(ii),
         "items": [{k: i.get(k, "") for k in ("id", "type", "titel", "urgentie", "status", "blokkerend", "bestand")} for i in ii]})


def cmd_beantwoord(a):
    for i in items(a):
        if i["id"] == a.id:
            if i["status"] != "open":
                weiger(f"{a.id} heeft status {i['status']}; een antwoord wordt niet overschreven")
            _, tekst = kop_en_tekst(i["bestand"])
            m = re.match(r"(---\n)(.*?)(\n---\n)(.*)", tekst, re.S)  # alleen de regel `status:` in het kopblok
            nieuw_kop = re.sub(r"^status:[ \t]*open[ \t]*$", "status: beantwoord", m.group(2), count=1, flags=re.M) if m else None
            if not m or nieuw_kop == m.group(2):
                weiger(f"{a.id}: geen regel 'status: open' in het kopblok")
            tekst = m.group(1) + nieuw_kop + m.group(3) + m.group(4)
            tekst += f"\nAntwoord ({datetime.date.today()}, {a.door}): {a.antwoord}\n"
            fd = os.open(i["bestand"], os.O_WRONLY | os.O_TRUNC | os.O_NOFOLLOW)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(tekst)
            uit({"uitslag": "OK", "id": a.id, "volgende": "leg het antwoord vast met decision-log"})
    uit({"uitslag": "FOUT", "reden": f"{a.id} niet gevonden"}, 2)


def main():
    p = argparse.ArgumentParser(prog="decision-inbox")
    p.add_argument("--dir", required=True, help="<hoofdcheckout>/.devloop")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("nieuw")
    s.add_argument("--type", required=True)
    s.add_argument("--titel", required=True)
    s.add_argument("--urgentie", choices=URGENTIE, default="geel")
    s.add_argument("--context", required=True)
    s.add_argument("--aanbeveling", required=True)
    s.add_argument("--optie", action="append", default=[], help="'A: tekst en gevolg'; herhaalbaar")
    s.add_argument("--standaard")
    s.add_argument("--taak", default="")
    s.add_argument("--blokkerend", action="store_true")
    s.add_argument("--risicovol", action="store_true")
    s.set_defaults(f=cmd_nieuw)
    s = sub.add_parser("pakket")
    s.add_argument("--plan", required=True)
    s.add_argument("--vragen", required=True, help="JSON-lijst: vraag, waarom, standaard, blokkerend, risicovol, product")
    s.add_argument("--aanbeveling", default="beantwoord de blokkerende vragen eerst")
    s.add_argument("--budget", type=int, default=MAX_VRAGEN)
    s.set_defaults(f=cmd_pakket)
    s = sub.add_parser("lijst")
    s.add_argument("--status", choices=("open", "beantwoord", "aanname", "vervallen"))
    s.set_defaults(f=cmd_lijst)
    s = sub.add_parser("beantwoord")
    s.add_argument("--id", required=True)
    s.add_argument("--antwoord", required=True)
    s.add_argument("--door", default="gebruiker")
    s.set_defaults(f=cmd_beantwoord)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
