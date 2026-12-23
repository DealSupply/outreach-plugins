# Copywriting — siehe `get_copy_rules` und Skill `outreach-copy`

Hier steht bewusst keine Fassung der Copy-Regeln.

- **Die Regeln** (Betreff, Intro, Mail 1 bis 4, Anrede, Ausgabe, Formales, Verbote) stehen nur in der App
  und kommen über `get_copy_rules(campaign_id, parts=[…])` (ab MCP 4.45.0), je Teil mit Prüfliste. Neue
  oder leere Kampagne: die ganzen Regeln in zwei Aufrufen, `["intro"]` und `["mails"]`. Fehlt das Werkzeug,
  fehlen die Regeln: das dem Nutzer sagen, nicht aus dem Gedächtnis schreiben.
- **Der Skill `outreach-copy`** ist vor jeder Zeile Sequenz oder Variablen-Prompt VERBINDLICH zu laden. Er
  führt, was die App nicht liefert: Offer-Karten A-E mit den festen Überleitungen, Werttest, fester zweiter
  Satz und Schlussfrage je Karte, Anrede im Blueprint (`emailAgentConfig.salutation`), erlaubte Platzhalter,
  Prompts von `hallo`, `intro` (nur Kampagnenspezifisches), `uebergang` (ab MCP 4.96.0) und `routing`
  (wörtlich: deutsch aus dem Guide, englisch aus `references/routing-baustein.md`), für
  Erfahrene Tests in Mail 1 und „Angebot je Lead“, die Tabelle „Welcher Teil wofür“ und die Prüfung des
  ganzen Blueprints.
- Dort außerdem: `references/marketing-offer.md`, `references/beispiel-blueprint.md` (vollständiger
  Blueprint), `references/fuer-erfahrene.md`, `references/routing-baustein.md`, `references/copy-lehre.md`
  (Hintergrund ohne eigene Regeln).
