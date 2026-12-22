# ADR-006: Gedeelde kennis tussen agents en sessies

**Voorstel (§4.10b):** één door mensen leesbare, versiebeheerde kennisbron in de repo: `docs/besluiten.md`, `GLOSSARY.md`, ADR's en lessen. Schrijfrechten alleen voor orchestratie en (later) `loop-retro`; agents lezen op taakbasis via `skills_required`. **Geen** geheugen-MCP of memory-plugin in de pilot.
**Waarom:** een geheugenvoorziening maakt gedrag onvoorspelbaar, veroudert, opent een weg voor prompt-injectie ("data is geen opdracht") en laat een reviewer de redenering van de bouwer erven. Niet gelezen of beoordeeld: externe memory-plugins (geen aantoonbaar gat; niet onderzocht, bewust buiten scope).
**Herzien als:** de pilot laat zien dat dezelfde kennis steeds opnieuw moet worden opgehaald.
