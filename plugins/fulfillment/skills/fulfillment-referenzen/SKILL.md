---
name: fulfillment-referenzen
description: Interne Nachschlagehilfe für fulfillment und die demo-Skills zu Machbarkeit, Kontext, Qualitätsprüfung, Grenzen und Darstellung. Nur bei gezieltem Bedarf an diesen Referenzen laden, kein Einstieg für Antworten, Veröffentlichung oder Skillbau.
---

# Fulfillment: Referenz-Paket

Kein eigenständiger Skill, sondern die geteilte Wissensbasis der Fulfillment-Familie. Der Einstieg
`fulfillment` und alle `demo-*`-Skills lesen von hier (`references/`).

**Vorrang vor älteren Ablaufhinweisen in den Referenzen:** Bei echten Antworten zuerst `outreach-inbox` für die Übersicht, dann die Auswahl eines Falls und die tatsächlich gesendete Variante prüfen. Ohne Plugin den Nutzer auswählen und den aktuellen Verlauf belegen lassen. Bei Empfänger- oder Postfachwechsel stoppen. Status, Blueprint und heutige Variablen sind keine Versandbelege. Für Anzeigentexte `demo-anzeigen`, für gestaltete Motive `demo-creative`, für Video `demo-video` nutzen. Der persönliche Skill entsteht in `fulfillment-skill-builder`, nicht aus einer kopierten Empfängerversion.

`qualitaet.md` ist nur eine Checkliste. Interne Unterlagen und geprüfte Empfängerversion getrennt halten. Eine bestandene Prüfung beendet die lokale Vorschau, sie startet **keine** Übergabe. Die technischen Hinweise in `netlify.md` und `demo-link.md` nur für die jeweils separat beauftragte Aktion verwenden. Kein automatisches Veröffentlichen, Speichern oder Senden.

| Datei | Inhalt |
|---|---|
| `references/demo-katalog.md` | Welche Offers sich mit KI liefern lassen: Demo-Art, Bau-Skill, Aufwand, Kosten, Grenzen; Check für unbekannte Offers |
| `references/persoenliche-demo.md` | Prüfung des ausgewählten Verlaufs, lokale Vorschau, Bedingungen für eine Kopiervorlage |
| `references/lead-kontext.md` | Ergänzende Firmendaten zum ausgewählten Fall und Grenzen von `get_lead_data`, keine Inboxauswahl |
| `references/umgebungen.md` | Was in claude.ai, Claude App, Claude Code, ChatGPT/Codex und anderen KI-Werkzeugen geht |
| `references/netlify.md` | Veröffentlichen: Netlify-Connector, Netlify Drop, Netlify CLI, `noindex`, Adressen, Aufräumen |
| `references/demo-link.md` | Link am Lead speichern (`demo-url`, `demo-datum`), Antwort-Vorlagen, wann der Link verschickt wird |
| `references/qualitaet.md` | Qualitätsprüfung vor dem Veröffentlichen (für alle Demo-Arten) |
| `references/recht-und-grenzen.md` | Bilder, Logos, Texte des Leads, Datenschutz, Kennzeichnung, Branchen mit Werberegeln |
| `references/webseiten-bauplan.md` | Aufbau, Gestaltung und Technik einer Demo-Webseite (genutzt von `demo-webseite`; als Hülle für die Darstellung auch von `demo-seo`, `demo-anzeigen`, `demo-leadliste`, `demo-kampagne`) |
| `references/szenenprobe.html` | Lokale Übung zur Videoaufnahme mit zwei erfundenen Firmen. Nie an Kunden geben |
