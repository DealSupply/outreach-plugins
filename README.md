# Outreach Plugins

Ein Marketplace mit drei Plugins für Kunden von DealSupply – für Claude (App, claude.ai,
Cowork, Claude Code) und für ChatGPT Desktop und Codex.

| Plugin | Inhalt | Für wen |
|---|---|---|
| **outreach** | Kampagnen anlegen und ändern, Cold-Mail-Copy nach SOP, Leads importieren, qualifizieren, recherchieren, Mails generieren und prüfen, Launch vorbereiten. Bringt die MCP-Verbindung `dealsupply` (`app.dealsupply.ai`) und in Claude Code die Live-Ansicht (Lead-Vorschau, Fortschritt der Läufe) mit. | alle |
| **datenbeschaffung** | Leads beschaffen. Standard ist DealSupply selbst: Der Einstieg führt zuerst zu Leads finden, Personensuche und ähnlichen Firmen (Plugin `outreach`), ohne eigenes Apify-Konto. Externe Quellen mit eigenem Apify- oder Outscraper-Konto nur als Ausnahme (Shops, Coaches auf Instagram, Händler auf Marktplätzen, Ziele außerhalb DACH, schwacher Pilot in DealSupply): Liste prüfen, als CSV bzw. per `import_leads` übernehmen. Ohne DealSupply-Konto: Adresse und Geschäftsführer aus dem Impressum, Sperrliste aus dem eigenen CRM, Datei für Instantly. | wer Leads braucht, die DealSupply nicht selbst findet, auch ohne DealSupply |
| **fulfillment** | Das Marketing-Offer liefern: prüfen, welches Offer sich mit KI liefern lässt, und für Leads, die geantwortet haben, die versprochene Demo bauen (Webseiten-Entwurf, SEO-Ergebnis, Anzeigen, Leadliste, Muster-Kampagne), nicht auffindbar bei Netlify veröffentlichen und den Link als `demo-url` am Lead speichern. Optional mit RankM8 für SEO-Daten. | wer Karte A oder C nutzt |

Die Skills passen zum Outreach-MCP 4.76.0 mit **128 Tools** und **7 Prompts** (127 Tools, wo das Melden nicht eingerichtet ist, sechs weniger ohne freigeschaltete Signal-Suchen; ältere Server ab 3.0.0 gehen auch, Neues nutzen die Skills nur, wo der Server es kennt). Ab MCP 4.16.0 führen sie Leads finden, die Personensuche und die ähnlichen Firmen; ab MCP 4.40.0 sagen sie vor weiteren Freigaben, wenn ungeprüfte Adressen an Instantly gehen, ab MCP 4.41.0 nennen sie bei Leads finden eine Spanne statt einer Zahl, ab MCP 4.44.0 jedes Gebiet mit seinem Land. Ab MCP 4.45.0 lesen sie die Copy-Regeln der Mails aus der App (`get_copy_rules`); eine eigene Fassung führen sie seit outreach 0.17.0 nicht mehr, ohne `get_copy_rules` sagen sie, dass die Regeln fehlen. Fehler und Wünsche melden sie nach einer Rückfrage ab MCP 4.33.0 (`report_feedback`). Ab MCP 4.27.0 ändern sie eine bestehende Kampagne gezielt, ohne sie zu ersetzen (Skill `outreach-kampagne-aendern`: `get_campaign_part`, `update_campaign_mail`, `update_campaign_setting`); ab MCP 4.57.0 mit Vorschau, Leads mit altem Stand und Sperre beim Schreiben, und weitere Wege (Varianten, Mails anhängen und löschen, Variablen, Verwaltung, Übertragung nach Instantly, „Angebot je Lead“ bis MCP 4.72.0) nur, wenn `ping.features` sie nennt, ab MCP 4.32.0 zählen und filtern sie Leads mit dem Filter der App und kennen gespeicherte Ansichten (`describe_lead_filters`, `count_leads`, `list_lead_views`, `save_lead_view`, `delete_lead_view`), ab MCP 4.37.0 kennen sie Credit-Konten mit eigenem KI-Schlüssel (`own_ai_key`), ab MCP 4.51.0 finden sie Firmen nach Beschreibung (`find_companies`), ab MCP 4.52.0 lesen sie das verbundene Close (`close_read`) und schreiben dort wie in Instantly nur nach Vorschau und Ja (`prepare_external_write`, `confirm_external_write`). Was Credits kostet oder nach Instantly geht (Power-ups im Abo-Lauf, Freigaben mit Auto-Push), läuft erst nach einem Ja. Ab MCP 4.73.0 nennt eine Ablehnung wegen Credits oder Plan selbst, wo der Nutzer nachkauft; ab MCP 4.74.0 korrigieren sie einzelne Werte, entscheiden mehrere Leads auf einmal, prüfen Adressen vor dem Versand, löschen Leads nach Vorschau und Ja, setzen Ersatzwerte der Platzhalter und recherchieren Leads im Lauf auf Wunsch neu. Ab MCP 4.69.0 führen sie Signal-Suchen nach Firmen mit aktuellem Anlass, wo das Konto sie hat; ab MCP 4.75.0 erklären sie die Pause einer Suche in einem dünnen Gebiet (`low_yield`); ab MCP 4.76.0 finden sie Betriebe ohne eigene Website (`only_without_website`) und sagen, wie diese Leads über die Qualifizierung zu einer Adresse kommen. Der MCP verarbeitet
Leads und verwaltet Kampagnen und Listen; er scrapt nicht. Versand läuft beim Kunden
(Instantly o. Ä.), nicht in der Plattform.

Eine Verbindung gilt für alle Workspaces des Nutzers. Gibt es mehrere, fragt `outreach-setup`, in
welchem gearbeitet wird; die Skills geben ihn bei Aufrufen ohne Objekt-ID mit (Workspace-Regel im
Skill `outreach`). Ältere Server ohne `list_workspaces` arbeiten wie bisher im Standard-Workspace.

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

Nach der Installation: Skill **`outreach-setup`** aufrufen (bzw. **`datenbeschaffung-setup`** für das
Plugin datenbeschaffung, **`fulfillment-setup`** für das Plugin fulfillment). Er prüft die Verbindung, räumt alte Skill-Kopien auf und zeigt die ersten Schritte.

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
      outreach-setup      Einrichtung und Prüfung
      outreach-update     Aktualisieren
      outreach-campaign   Kampagne bauen, leere füllen, neu aufsetzen nach der Cold-Mailing-SOP (Vollersatz)
      outreach-kampagne-aendern  bestehende Kampagne gezielt ändern (Vorschau, Ja, Leads mit altem Stand)
      outreach-copy       Angebot, Blueprint und Prüfung der Copy (verbindlich für campaign und verify; die Regeln selbst nur aus der App, get_copy_rules)
      outreach-leads-finden    neue lokale Betriebe über Google Maps finden (Angebot, Zustimmung, Start, Übergabe)
      outreach-personensuche   Entscheider in Firmen finden (optional über Firmen nach Beschreibung), übernehmen, E-Mail-Adressen suchen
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
      fulfillment          Einstieg: Offer finden (vor der Kampagne) oder Demo liefern (nach der Antwort)
      fulfillment-setup    Einrichtung: Outreach-Verbindung, Plugins, Netlify, optional RankM8
      fulfillment-update   Aktualisieren
      demo-webseite        Webseiten-Entwurf aus der bestehenden Website des Leads (eine index.html)
      demo-seo             SEO-Ergebnis: Suchbegriffe auf Seite 2, lokale Suche, Titel, KI-Suchmaschinen
      demo-anzeigen        Meta-/Google-Anzeigen, Stellenanzeige, Content-Plan
      demo-leadliste       Lead-System mit 30–50 passenden Wunschkunden (datenbeschaffung im Geschenk-Modus)
      demo-kampagne        Muster-Kampagne mit Sequenz und 3 Beispiel-Mails (nach outreach-copy)
      demo-ausliefern      Netlify (Connector, CLI oder Drop), noindex, demo-url am Lead, Antwort-Text
      fulfillment-referenzen   Demo-Katalog, Lead-Kontext, Umgebungen, Netlify, Qualität, Recht, Webseiten-Bauplan
```

## Pflege

- Jede Änderung, die Kunden erreichen soll: `version` in **beiden** Manifesten des betroffenen
  Plugins erhöhen (`.claude-plugin/plugin.json` und `plugin.json`) und `CHANGELOG.md` ergänzen.
  Ohne neue Version bekommen installierte Plugins nichts Neues.
- MCP-Tool-Änderungen im Produkt → betroffene Skills im selben Zug nachziehen.
- Neuer oder umbenannter Skill → den Skill-Katalog der App mitziehen (DS-394): im Repo ListM8
  `client/src/pages/McpInfo/skillCatalog.ts` und die Beschreibung `mcp.skill.<name>` in
  `api/translations/messages.de.yaml` und `messages.en.yaml`. Sonst fehlt der Skill auf der Seite
  „MCP & Skills“ der App. Ein entfernter Skill kommt dort ebenso heraus.
- Live-Ansicht: `claude plugin test plugins/outreach`; Copy-Kern des Heartbeat-Skills (liegt in `kern/`, nicht in einem Plugin): `python3 -I kern/test_check_copy.py`; Manifeste: `claude plugin validate .`;
  Skripte der Datenbeschaffung: `python3 -I plugins/datenbeschaffung/tests/test_build_csv.py`,
  `test_dedup.py`, `test_weg_f_saas.py`, `test_instantly.py` (Sperrliste und Datei für Instantly)
- Kein `bin/`-Ordner in einem Plugin (claude.ai lehnt das ganze Plugin sonst ab), keine Symlinks.
- Actor-Empfehlungen/Preise (`datenbeschaffung-referenzen/references/apify-actors.md`,
  `kosten.md`) tragen ein „zuletzt geprüft“-Datum.
