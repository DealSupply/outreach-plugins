---
name: datenbeschaffung
description: 'Nur noch ein Wegweiser: Das Plugin datenbeschaffung ist abgelöst. Verwenden, wenn jemand ausdrücklich /datenbeschaffung, datenbeschaffung-setup, datenbeschaffung-pilot, listen-qualitaet, impressum-enrichment oder einen Skill weg-… aufruft oder fragt, wo diese Skills geblieben sind. Für jede neue oder vorhandene Leadliste direkt outreach-data nehmen.'
---

# Das Plugin datenbeschaffung ist abgelöst

Leadlisten baut jetzt der Skill `outreach-data` im Plugin `outreach`: direkt in DealSupply, ohne eigenes Konto bei einem Datenanbieter, mit dem Preis vor jedem Schritt.

Eine geschenkte Liste für einen Interessenten geht direkt an `demo-leadliste` im Plugin fulfillment, ohne Import.

1. **Steht `outreach-data` in deiner Liste,** sag das in einem Satz und mach dort mit dem Auftrag weiter. Was der Nutzer schon gesagt hat, übernimmst du. Fehlen die DealSupply-Werkzeuge (`ping`), zuerst `outreach-setup`.
2. **Fehlt er,** ist das Plugin `outreach` veraltet oder nicht installiert. Nenne den Befehl für die Umgebung des Nutzers:

| Umgebung | Plugin outreach holen |
|---|---|
| Claude Code | `/plugin marketplace update outreach-plugins`, dann im Terminal `claude plugin update outreach@outreach-plugins`, wenn es schon installiert ist, sonst `/plugin install outreach@outreach-plugins`. Bei einer Installation nur im Projekt `--scope project` ergänzen. Danach eine neue Sitzung starten |
| Claude App, claude.ai, Cowork | Customize → Plugins → Marketplace `outreach-plugins` → „Check for updates“, dann `outreach` hinzufügen, falls es fehlt |
| Codex | `codex plugin marketplace upgrade outreach-plugins`, dann `outreach` unter `/plugins`. Neue Sitzung starten |
| ChatGPT Desktop | App neu starten, dann `outreach` unter „Plugins“ |

3. **Danach** prüft `outreach-setup` die Verbindung.

**Was es nicht mehr gibt:** die geführte Suche über ein eigenes Konto bei einem Datenanbieter, auch ohne DealSupply-Konto. Hat der Nutzer kein DealSupply-Konto oder keines mit Credits, sag das offen. Eine vorhandene Datei lässt sich weiter importieren (`outreach-import`), dafür braucht es ein Konto, aber keine Credits. Bereits gebaute Listen und Dateien bleiben, wie sie sind.

**Entfernen** kann der Nutzer dieses Plugin jederzeit, es enthält nur noch diesen Hinweis: `/plugin uninstall datenbeschaffung@outreach-plugins`, in der App unter Customize → Plugins. Nur auf seinen Wunsch. Hier wird nichts gesucht, gekauft oder importiert.
