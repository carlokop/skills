# ADR-004: Notificatieroute bij "PR ready"

**Voorstel:** primair een **GitHub-notificatie** (de agent-identiteit maakt de PR aan en vraagt Carlo als reviewer; GitHub staat geen review-aanvraag aan de auteur toe, **aanname, te verifiëren**) (werkt buiten Claude Code om, op alle apparaten). Fallback: een **lokale push-melding** vanuit de sessie bij 🔴 en bij ready. Rustige uren: alleen 🔴 onderbreekt; de rest wacht in de Decision Inbox.
**Niet gekozen:** een hook op een GitHub-event (Claude Code kent geen hook op GitHub-events); e-mail (traag, ruis).
**Open:** de exacte pushroute hangt af van wat je al hebt ingesteld; vraag voor pakket 2.
