# Outreach Plugins

Ein Marketplace mit drei Plugins für Kunden von DealSupply – für Claude (App, claude.ai,
Cowork, Claude Code) und für ChatGPT Desktop und Codex.

| Plugin | Inhalt | Für wen |
|---|---|---|
| **outreach** | Kampagnen anlegen und ändern, Cold-Mail-Copy nach SOP, Leads importieren, qualifizieren, recherchieren, Mails generieren und prüfen, Launch vorbereiten. Bringt die MCP-Verbindung `dealsupply` (`app.dealsupply.ai`) und in Claude Code die Live-Ansicht (Lead-Vorschau, Fortschritt der Läufe) mit. | alle |
| **datenbeschaffung** | Leads beschaffen. Zuerst passende Suchwege in DealSupply mit kleinen Proben vergleichen: Firmensuche, Personensuche, Google Maps und ähnliche Firmen, je nach Verfügbarkeit auch Signale. Externe Quellen mit eigenem Apify- oder Outscraper-Konto nur als Ausnahme (Shops, Coaches auf Instagram, Händler auf Marktplätzen, Ziele außerhalb DACH, schwacher Pilot in DealSupply): Liste prüfen, als CSV bzw. per `import_leads` übernehmen. Ohne DealSupply-Konto: Adresse und Geschäftsführer aus dem Impressum, Sperrliste aus dem eigenen CRM, Datei für Instantly. | wer Leads braucht, die DealSupply nicht selbst findet, auch ohne DealSupply |
| **fulfillment** | Persönliche Skills und lokale Entwürfe für Websites, SEO, Anzeigen, Video, Leadlisten und Kampagnen. Veröffentlichung und Speichern sind separate Aufträge. | für wiederkehrende Arbeit und ausgewählte Anfragen |

Die verfügbaren Funktionen hängen von den im Workspace freigeschalteten Werkzeugen ab. Keine zweite Verbindung zu Instantly oder Close nötig, wenn der entsprechende Zugriff über DealSupply eingerichtet ist. Ab MCP 4.16.0 führen sie Leads finden, die Personensuche und die ähnlichen Firmen; ab MCP 4.40.0 sagen sie vor weiteren Freigaben, wenn ungeprüfte Adressen an Instantly gehen, ab MCP 4.41.0 nennen sie bei Leads finden eine Spanne statt einer Zahl, ab MCP 4.44.0 jedes Gebiet mit seinem Land. Ab MCP 4.45.0 lesen sie die Copy-Regeln der Mails aus der App (`get_copy_rules`) statt aus einer eigenen Fassung. Fehler und Wünsche melden sie nach einer Rückfrage ab MCP 4.33.0 (`report_feedback`). Ab MCP 4.27.0 ändern sie eine einzelne Mail oder Einstellung einer Kampagne gezielt (`update_campaign_mail`, `update_campaign_setting`, `get_campaign_part`), ab MCP 4.32.0 zählen und filtern sie Leads mit dem Filter der App und kennen gespeicherte Ansichten (`describe_lead_filters`, `count_leads`, `list_lead_views`, `save_lead_view`, `delete_lead_view`), ab MCP 4.37.0 kennen sie Credit-Konten mit eigenem KI-Schlüssel (`own_ai_key`). Der MCP verarbeitet
Leads und verwaltet Kampagnen und Listen; er scrapt nicht. Versand läuft beim Kunden
(Instantly o. Ä.), nicht in der Plattform.

Eine Verbindung gilt für alle Workspaces des Nutzers. Gibt es mehrere, fragt `outreach-setup`, in
welchem gearbeitet wird; die Skills geben ihn bei Aufrufen ohne Objekt-ID mit (Workspace-Regel im
Skill `outreach`). Ältere Server ohne `list_workspaces` arbeiten wie bisher im Standard-Workspace.

## Vor dem ersten Call

[Ohne Installation anfangen](plugins/outreach/skills/outreach-offer/references/start.md) oder mit `outreach:outreach` fragen: „Welchen Türöffner kann ich aus meinem Angebot machen?“ Der Skill `outreach-offer` zeigt [drei Alternativen je Zielgruppe und eine Probe](plugins/outreach/skills/outreach-offer/references/beispiele.md). Das Briefing lässt sich später für Copy und Kampagne übernehmen.

Nach der Wahl zeigt die Beratung mit aktuellen App-Regeln mehrere Muster für dieselbe Zusage. Erst nach der Kampagnenvorbereitung wird ein eigener Skill angeboten. Nach Zustimmung die erste Fassung ansehen und die Richtung abstimmen. Erst danach folgen die wiederverwendbare Vorlage und die zweite Probe. In der [lokalen Offer-Werkstatt](plugins/outreach/skills/outreach-offer/assets/vorlagen.html) lassen sich zwei Website-Einstiege und drei Anzeigen mit Drehplan ausprobieren. Für einen eigenen Entwurf „Neue Firma“ wählen, die Angaben aus dem [Vorlagenablauf](plugins/outreach/skills/outreach-offer/references/vorlagen.md) übernehmen und die einzelne Vorschau lokal speichern. Die Werkstatt selbst ist keine Kundendatei.

Nach Interesse: [Persönliche Demo vorbereiten](plugins/fulfillment/skills/fulfillment-referenzen/references/persoenliche-demo.md). Die [Szenenprobe](plugins/fulfillment/skills/fulfillment-referenzen/references/szenenprobe.html) lokal öffnen. Sie dient nur zum Üben mit zwei fiktiven Betrieben. Sie erzeugt weder eine Kundendatei noch einen Entwurf im Versandpostfach.

## Installation

**Claude Code**

```
/plugin marketplace add DealSupply/outreach-plugins
/plugin install outreach@outreach-plugins
/plugin install datenbeschaffung@outreach-plugins     (optional)
/plugin install fulfillment@outreach-plugins          (optional)
```

**Claude App / claude.ai / Cowork:** Settings → Capabilities → „Code execution and file creation“
(neu „Create and edit files“) einschalten, dann Customize → Plugins → + Add → Add marketplace →
Add from a repository → `DealSupply/outreach-plugins` → Sync → bei `outreach` (und optional
`datenbeschaffung`, `fulfillment`) „Add“ → im Plugin `outreach`, Reiter „Connectors“, bei `dealsupply`
„Connect“. Plugins gibt es in den bezahlten Claude-Tarifen.

**ChatGPT Desktop / Codex**

```
codex plugin marketplace add DealSupply/outreach-plugins
```

danach unter `/plugins` (ChatGPT Desktop: „Plugins“) installieren und neue Session starten. ChatGPT im
Browser kann keine Plugins aus einem Marketplace; dort nur die Verbindung über „Plugins“ → „+“ als
eigenen MCP-Server anlegen (Adresse auf der App-Seite „MCP & Skills“).

**Cursor & andere Agenten (nur Skills):** `npx skills add DealSupply/outreach-plugins`, die
MCP-Verbindung separat über die App-Seite „MCP & Skills“.

Nur bei Einrichtungsbedarf: Skill **`outreach-setup`** aufrufen (bzw. **`datenbeschaffung-setup`** für das
Plugin datenbeschaffung, **`fulfillment-setup`** für das Plugin fulfillment). Er prüft die Verbindung, prüft alte Kopien ohne persönliche Skills zu ersetzen und zeigt die ersten Schritte.

**Umstieg von `akquise`:** Bis outreach 0.5.1 brachte das Plugin die Verbindung `akquise`
(`outreach.akquise.de`) mit. Ab 0.6.0 heißt sie `dealsupply` und zeigt auf `app.dealsupply.ai`. Nach
dem Update `dealsupply` einmal mit DealSupply anmelden (in Claude Code unter `/mcp` als
`plugin:outreach:dealsupply`). Wer bisher nur über Akquise in die App kam, hat oft kein eigenes
Passwort: zuerst in der App über Akquise anmelden (`https://app.dealsupply.ai/sso/akquise`), dann im
selben Browser verbinden, sonst auf der Anmeldeseite „Passwort vergessen“. Eine von Hand angelegte Verbindung
`akquise` wird nicht mehr gepflegt und zeigt die alte Marke Akquise; sie sollte entfernt werden.

**Updates:** Skill `outreach-update`. In Claude Code ist Auto-Update für Marketplaces von
Drittanbietern standardmäßig aus. Wer eine ältere Version hat, aktualisiert einmal von Hand:

```
/plugin marketplace update outreach-plugins
/reload-plugins
```

Bleibt die Version alt: `/plugin` → „Installed“ → „Update now“ bzw.
`claude plugin update outreach@outreach-plugins`. Danach `/plugin` → „Marketplaces“ →
`outreach-plugins` → Auto-Update einschalten. Mehrere Konfigurationsprofile: in jedem Profil.

Das Repo lag bis Oktober 2026 unter `RankM8/outreach-plugins`. GitHub leitet die alte Adresse
weiter; neu installiert wird immer aus `DealSupply/outreach-plugins`.

## Aufbau

```
.claude-plugin/marketplace.json     Marketplace für Claude (liest Codex mit)
.agents/plugins/marketplace.json    Marketplace für ChatGPT/Codex
plugins/
  outreach/
    .claude-plugin/plugin.json      Manifest Claude
    plugin.json                     Manifest portabel (OpenAI)
    .mcp.json / mcp.json            MCP-Verbindung dealsupply (Claude / OpenAI)
    hooks/                          Live-Ansicht für Claude Code (register.tsx, model.ts)
    types/  tests/                  Typen und Tests der Live-Ansicht
    skills/
      outreach            Einstieg, leitet weiter, Workspace-Regel für alle Skills
      outreach-business   Expertise und gewünschte Aufträge verstehen
      outreach-targeting  Wunschkunden und Ausschlüsse festlegen
      outreach-offer      Drei Angebote, Favorit, Probe und Übergabe
      outreach-template   Erste Fassung und abgestimmter Produktionsablauf
      outreach-instantly  Postfächer und Versandstand lesen
      outreach-inbox      Erst Übersicht, dann den ausgewählten Fall bearbeiten
      outreach-close      CRM und Zuständigkeit prüfen
      outreach-analytics  Tatsächliche Kennzahlen einordnen
      outreach-optimierung Einen Engpass und einen Test empfehlen
      outreach-setup      Einrichtung und Prüfung
      outreach-update     Aktualisieren
      outreach-campaign   Kampagne bauen und ändern nach der Cold-Mailing-SOP
      outreach-copy       Cold-Mail-Copy (verbindlich für campaign, generate, verify; ab MCP 4.45.0 mit den Regeln der App)
      outreach-leads-finden    neue lokale Betriebe über Google Maps finden (Angebot, Zustimmung, Start, Übergabe)
      outreach-personensuche   Entscheider in Firmen finden, übernehmen, E-Mail-Adressen suchen
      outreach-aehnliche-firmen  Firmen wie die guten Leads oder wie Beispiel-Websites ansehen und übernehmen
      outreach-import     Leads importieren
      outreach-lists      Listen verwalten, Leads filtern und zählen, Ansichten
      outreach-export     Leads einer Kampagne als Excel oder CSV
      outreach-qualify    Leads qualifizieren
      outreach-research   Leads recherchieren
      outreach-generate   Mail-Variablen erzeugen
      outreach-verify     Review (approve/reject)
      outreach-pipeline   voller Durchlauf, Einstieg für Server-Lauf und Abo-Lauf
      outreach-abo-lauf   Abo-Lauf als Workflow (Haiku baut, Sonnet prüft, nachbessern)
      outreach-launch     Domains, Postfächer, Warm-up, Instantly, Auswertung, Optimierung
  datenbeschaffung/
    .claude-plugin/plugin.json  plugin.json
    skills/
      datenbeschaffung-quellenstrategie   Interne Wege und belegte Lücken
      datenbeschaffung-pilot    Vergleich und gemeinsames Testbudget
      datenbeschaffung-individuell   Sonderquellen und Kundendateien
      datenbeschaffung    Einstieg: Weiche (DealSupply zuerst, extern als Ausnahme) → ICP → Weg → Qualität
      datenbeschaffung-setup   Einrichtung: DealSupply-Verbindung, Apify und Outscraper nur für den externen Weg
      datenbeschaffung-update  Aktualisieren
      weg-*               die Beschaffungswege (Google, Apollo, Maps, Instagram, Plattformen …)
      outscraper-bulk     sehr große Volumina
      impressum-enrichment  kontaktseiten-fallback  enrichment-waterfall
      listen-qualitaet    Pflicht-Endstation: Dedup/Sperrliste → Verifizierung → Stichprobe → Import oder Datei für Instantly
      datenbeschaffung-referenzen   geteilte Referenzen und Skripte
                                    (die Skills lesen über ../datenbeschaffung-referenzen/)
  fulfillment/
    .claude-plugin/plugin.json  plugin.json
    skills/
      fulfillment          Machbarkeit und ausgewählte Zusage prüfen
      fulfillment-skill-builder   Persönlichen Skill nach Richtungsfreigabe erstellen
      demo-creative        Einzelmotiv oder gestaltete Vorschau
      demo-video           Eigene Aufnahme mit vier Standbildern schneiden
      fulfillment-setup    Einrichtung: Outreach-Verbindung, Plugins, Netlify, optional RankM8
      fulfillment-update   Aktualisieren
      demo-webseite        Webseiten-Entwurf aus der bestehenden Website des Leads (eine index.html)
      demo-seo             SEO-Ergebnis: Suchbegriffe auf Seite 2, lokale Suche, Titel, KI-Suchmaschinen
      demo-anzeigen        Meta-/Google-Anzeigen, Stellenanzeige, Content-Plan
      demo-leadliste       Lokale Firmenauswahl ohne Import oder Versand
      demo-kampagne        Muster-Kampagne mit Sequenz und 3 Beispiel-Mails (nach outreach-copy)
      demo-ausliefern      Netlify (Connector, CLI oder Drop), noindex, demo-url am Lead, Antwort-Text
      fulfillment-referenzen   Demo-Katalog, Lead-Kontext, Umgebungen, Netlify, Qualität, Recht, Webseiten-Bauplan
```

## Lokal prüfen

- [Zehn synthetische Kundenreisen](tests/kundenreisen.md) und `python3 -I -B tests/test_kundenreisen.py` für die Übergaben, den lokalen [Pilotvergleich](plugins/datenbeschaffung/skills/datenbeschaffung-pilot/scripts/README.md) und den [Generator für persönliche Skills](plugins/fulfillment/skills/fulfillment-skill-builder/scripts/README.md).
- `python3 -I -B plugins/outreach/tests/test_offer.py` für die Beratung. Mit bereits vorhandenem Playwright und Chromium prüft `node plugins/outreach/tests/offer-vorlagen.cjs` den Editor offline. Keine Installation erforderlich, wenn das Modul für Node erreichbar ist.
- Suchergebnisse sind keine Versandfreigabe. Nur ein gemeinsam bestätigter, begrenzter Pilot, dann Empfehlung und getrennte Entscheidung über die große Suche. Ohne automatische Rückmeldung an Dritte.

## Pflege

- Jede Änderung, die Kunden erreichen soll: `version` in **beiden** Manifesten des betroffenen
  Plugins erhöhen (`.claude-plugin/plugin.json` und `plugin.json`) und `CHANGELOG.md` ergänzen.
  Ohne neue Version bekommen installierte Plugins nichts Neues.
- MCP-Tool-Änderungen im Produkt → betroffene Skills im selben Zug nachziehen.
- Neuer oder umbenannter Skill → den Skill-Katalog der App mitziehen (DS-394): im Repo ListM8
  `client/src/pages/McpInfo/skillCatalog.ts` und die Beschreibung `mcp.skill.<name>` in
  `api/translations/messages.de.yaml` und `messages.en.yaml`. Sonst fehlt der Skill auf der Seite
  „MCP & Skills“ der App. Ein entfernter Skill kommt dort ebenso heraus.
- Live-Ansicht: `claude plugin test plugins/outreach`; Copy-Prüfskript: `python3 -I plugins/outreach/tests/test_check_copy.py`; Manifeste: `claude plugin validate .`;
  Skripte der Datenbeschaffung: `python3 -I plugins/datenbeschaffung/tests/test_build_csv.py`,
  `test_dedup.py`, `test_weg_f_saas.py`, `test_instantly.py` (Sperrliste und Datei für Instantly)
- Kein `bin/`-Ordner in einem Plugin (claude.ai lehnt das ganze Plugin sonst ab), keine Symlinks.
- Actor-Empfehlungen/Preise (`datenbeschaffung-referenzen/references/apify-actors.md`,
  `kosten.md`) tragen ein „zuletzt geprüft“-Datum.
