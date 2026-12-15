**Status:** Deels vervangen door CHG-212 (2026-12-15): de melding bij Klaar voor merge is een Jira-commentaar op het epic en een bericht in de hoofdsessie. De Decision Inbox vervalt: vragen voor Carlo staan in de sessie en als VR-commentaar op het epic. Primair GitHub werkt pas met een apart account voor de loop (OPEN-230). De lokale pushmelding blijft uitgesteld tot begeleid-automatisch (pakket 2 U3); rustige uren vervallen.

# ADR-004: Notificatieroute bij "PR ready"

**Voorstel:** primair een **GitHub-notificatie** (de agent-identiteit maakt de PR aan en vraagt Carlo als reviewer; GitHub staat geen review-aanvraag aan de auteur toe, **aanname, te verifiëren**) (werkt buiten Claude Code om, op alle apparaten). Fallback: een **lokale push-melding** vanuit de sessie bij 🔴 en bij ready. Rustige uren: alleen 🔴 onderbreekt; de rest wacht in de Decision Inbox.
**Niet gekozen:** een hook op een GitHub-event (Claude Code kent geen hook op GitHub-events); e-mail (traag, ruis).
**Open:** de exacte pushroute hangt af van wat je al hebt ingesteld; vraag voor pakket 2.
