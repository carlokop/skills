"""Eigen controle op de conceptplugin devloop (stdlib). Gebruik: python3 -I tests/controle.py"""
import json, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
fout = []
def f(m): fout.append(m)
def fm(p):
    t = p.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    if not m: f(f"{p}: geen frontmatter"); return {}, t
    d, key = {}, None
    for l in m.group(1).splitlines():
        if re.match(r"^\s+- ", l) and key: d.setdefault(key, []).append(l.split("- ",1)[1].strip())
        elif ":" in l:
            key, v = l.split(":", 1); key = key.strip(); d[key] = v.strip().strip('"') if v.strip() else []
    return d, t
man = json.loads((root/".claude-plugin/plugin.json").read_text())
for k in ("name","version","description"):
    if not man.get(k): f(f"plugin.json: {k} ontbreekt")
if man.get("name") != "devloop": f("naam is niet devloop")
if man.get("version") != "0.1.0": f("versie is niet 0.1.0")
if not re.fullmatch(r"[a-z0-9-]+", man.get("name","")): f("naam niet kebab-case")
for forb in ("hooks","mcpServers","commands"):
    if forb in man: f(f"plugin.json bevat {forb}")
if (root/"hooks").exists() or (root/"bin").exists() or (root/".mcp.json").exists(): f("hooks/, bin/ of .mcp.json aanwezig (mag niet)")
skills = sorted(p for p in (root/"skills").iterdir() if p.is_dir())
if len(skills) != 14: f(f"{len(skills)} skills, verwacht 14")
namen = set()
for s in skills:
    d,_ = fm(s/"SKILL.md")
    if d.get("name") != s.name: f(f"{s.name}: name={d.get('name')!r} wijkt af van mapnaam")
    if not d.get("description"): f(f"{s.name}: description ontbreekt")
    namen.add(s.name)
agents = sorted((root/"agents").glob("*.md"))
if [a.stem for a in agents] != ["simplicity-guard","task-planner"]: f("agents niet precies task-planner en simplicity-guard")
for a in agents:
    d,t = fm(a)
    if d.get("name") != a.stem: f(f"{a.name}: name wijkt af")
    for k in ("description","model","tools"):
        if not d.get(k): f(f"{a.name}: {k} ontbreekt")
    for bad in ("hooks","mcpServers","permissionMode"):
        if bad in d: f(f"{a.name}: veld {bad} wordt in plugins genegeerd")
    for sk in d.get("skills", []):
        if sk not in namen: f(f"{a.name}: skill {sk} niet in deze plugin (extern?)")
for p in list(root.rglob("*.md")):
    if "tests" in p.parts: continue
    for m in re.finditer(r"\]\(([^)#]+)\)", p.read_text(encoding="utf-8")):
        l = m.group(1)
        if l.startswith("http"): continue
        if not (p.parent/l).exists(): f(f"{p.relative_to(root)}: verwijzing bestaat niet: {l}")
print("\n".join(fout) if fout else "OK: geen afwijkingen")
sys.exit(1 if fout else 0)
