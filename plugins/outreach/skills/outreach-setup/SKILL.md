---
name: outreach-setup
description: Richtet das Outreach-Plugin ein und prüft die Einrichtung. Verwenden bei „outreach einrichten“, „setup“, „Plugin einrichten“, „MCP verbinden“, „funktioniert die Verbindung“, „welche Workspaces habe ich“, „Workspace wechseln“, „alte Skills aufräumen“ oder auf Wunsch nach der Installation. Keine Voraussetzung für Beratung oder Demo-Entwürfe. Führt durch Verbindung, Workspace-Wahl, Prüfung, Aufräumen alter Skill-Kopien und erste Schritte: ohne kostenpflichtige Aktionen.
---

# Outreach einrichten

Ziel: Das Plugin ist installiert, die Verbindung zur Outreach-App steht, es gibt keine doppelten
alten Skills, und der Nutzer weiß, wo er anfängt. **Nichts Kostenpflichtiges** in diesem Ablauf:
keine Lead-Läufe, kein Scraping, keine Generierung. Nur lesende Prüfungen.

**Beratung zuerst.** Für Zielgruppe, Angebot und eine Demo im Gespräch brauchst du keine Verbindung.
Erst bei ausdrücklichem Setup-Wunsch oder wenn der vereinbarte nächste Schritt die App braucht,
den nötigen Abschnitt ausführen. Aus „Kundengespräch v1“ und „Offer-Briefing v1“ Ziel, Datenweg
und bisherige Entscheidungen übernehmen. Nach einem Verbindungstest zum offenen Punkt zurückkehren.
Der Test erlaubt weder Aufräumen noch Kampagnenänderungen.

## 1. Umgebung erkennen

Stelle fest, wo du läufst, und nenne es dem Nutzer in einem Satz:

| Umgebung | Woran erkennbar | Besonderheit |
|---|---|---|
| Claude Code (Terminal, Desktop-Code-Tab) | Zugriff auf Dateisystem und Shell | Live-Ansicht (Band, Lead-Vorschau) verfügbar |
| Claude App / claude.ai / Cowork | keine lokale Shell | Verbindung im Plugin `outreach`, Reiter „Connectors“ |
| ChatGPT Desktop / Codex | OpenAI-Umgebung | Verbindung beim ersten Aufruf |
| ChatGPT im Browser | OpenAI ohne Plugins | keine Skills aus dem Marketplace; nur die Verbindung über „Plugins“ → „+“ als eigener MCP-Server |
| Cursor & andere | Skills ohne Plugin | MCP separat über die App-Seite „MCP & Skills“ |

## 2. Verbindung prüfen

Rufe `list_campaigns` auf (nur lesend).

- **Antwort kommt:** Verbindung steht. Zusätzlich `ping` aufrufen und die Server-Version nennen. Ab
  `4.0.0` lassen sich Leads auch nur mit Website (ohne E-Mail) importieren; darunter (auch auf 3.x)
  braucht jeder Lead eine E-Mail. Nenne die Zahl der Kampagnen und weiter mit Schritt 3.
- **Kein Outreach-Tool verfügbar oder Anmeldung nötig:** Das Plugin bringt die Verbindung `dealsupply`
  mit (`app.dealsupply.ai`). Angemeldet wird mit den Zugangsdaten von DealSupply.
  **Konto aus Akquise:** Wer bisher nur über Akquise in die App kam, hat oft kein eigenes Passwort,
  und die Anmeldeseite der Verbindung bietet keinen Akquise-Knopf. Dann erst in der App über Akquise
  anmelden (`https://app.dealsupply.ai/sso/akquise` öffnen oder in Akquise auf den Link zu Outreach
  klicken) und danach im selben Browser die Verbindung anmelden. Geht das nicht, auf der Anmeldeseite
  „Passwort vergessen“ wählen und ein Passwort setzen.
  - Claude Code: `/mcp` öffnen → `plugin:outreach:dealsupply` (so heißt die vom Plugin mitgebrachte
    Verbindung dort) → anmelden.
  - Claude App / claude.ai: Customize → Plugins → `outreach` → Reiter „Connectors“ → bei `dealsupply`
    „Connect“ → bei DealSupply anmelden und „Zugriff erlauben“ bestätigen.
  - ChatGPT Desktop / Codex: beim ersten Aufruf anmelden, in Codex alternativ `codex mcp login dealsupply`.
  - Danach `list_campaigns` erneut aufrufen. Wer sich in der App abmeldet, trennt damit auch seine
    KI-Verbindungen und meldet sie danach neu an.
- **Zwei Verbindungen zur selben Adresse** (eine von Hand angelegt, eine aus dem Plugin): Eine reicht.
  Dem Nutzer empfehlen, die von Hand angelegte zu entfernen. In Claude Code entsteht sie mit dem
  Befehl aus der App,
  `claude mcp add --scope user --transport http dealsupply https://app.dealsupply.ai/_mcp/v1`,
  und verschwindet mit `claude mcp remove dealsupply` (`claude mcp list` zeigt die Namen). Die
  Verbindung des Plugins (`plugin:outreach:dealsupply`) bleibt dabei bestehen.
- **Alte Verbindung `akquise`** (`outreach.akquise.de`, bis Plugin 0.5.1): Das Plugin bringt sie nicht
  mehr mit; sie wird nicht mehr gepflegt und zeigt noch die alte Marke Akquise. Steht sie noch da (von
  Hand angelegt), dem Nutzer empfehlen, sie zu entfernen (Claude Code `claude mcp remove akquise`, Codex
  `codex mcp remove akquise`, Claude App unter Connectors) und `dealsupply` anzumelden.

Steht die Verbindung, zwei weitere lesende Aufrufe:

- `ping`: Server-Version. Diese Skills setzen MCP 3.0.0 voraus. Liegt die Version darunter, kennt der
  Server noch keine Credits; das dem Nutzer sagen, Server-Läufe rechnen dann über das eigene
  OpenRouter-Konto ab. Die Anleitungen beschreiben optionale Funktionen bis MCP 4.142.0. Maßgeblich sind die gemeldete Version, Fähigkeiten und Werkzeuge des aktuell verbundenen Servers. Was neuer ist als 3.0.0, nutzen sie
  nur, wenn der Server es kennt:
  - ab 4.0.0 Leads ohne E-Mail (E-Mail oder eigene Website je Lead), ab 4.4.0 der Kampagnen-Export als
    Datei, ab 4.5.0 Workspaces, ab 4.6.0 Power-ups, ab 4.7.0 englische Kampagnen (`campaign.language`;
    auf älteren Servern ist jede Kampagne deutsch);
  - ab 4.8.0 die Close-Werkzeuge (`get_close_status`, `set_close_sync`), ab 4.9.0 die Freigabe einer in
    der App eingerichteten Kampagne (`release_campaign`, Fehler `setup_open`);
  - ab 4.10.0 Intro-Varianten mit Tags (`<name>__anker`, `<name>__schluss`; ältere Server nennen sie nicht
    in `expectedOutput`, dann werden sie auch nicht mitgeschickt);
  - ab 4.11.0 Schwerpunkte und Angebotsblöcke, zwei Personen je Firma, A/B-Varianten im Blueprint und
    `set_offer_focus`; ab 4.12.0 nennt `save_lead_variables` die Korrekturen des Servers (`server_adjusted`);
  - ab 4.15.0 „Angebot je Lead“ (Station-Antworten `offerPerLead`, `offerCards` im Blueprint, Schlüssel
    `angebot` in `get_lead_data` und `save_lead_variables`, Haupt-Angebot als Nummer 1, ungültige
    Nummer abgelehnt, `offer_per_lead_inconsistent` beim halben Umschalten); auf älteren Servern
    (auch 4.14.x, dort war das Haupt-Angebot die letzte Nummer) legt `outreach-campaign` neue
    Kampagnen immer mit einem Angebot für alle an;
  - ab 4.16.0 das Budget eines Server-Laufs in Credits (`budget_credits`, `remove_budget`), das
    Fortsetzen nach einem Budget-Stopp (`resume_lead_run` mit neuem `budget_credits`), offene Leads in
    `lead_counts.open`, neue Fehlercodes (etwa `budget_used_up`, `budget_too_low`, `lead_mutation_busy`
    bei `delete_list`) und die
    Google-Bewertungen am Lead (`lead.googleReviews`). Auf 4.15.0 gelten die bisherigen Regeln; die
    Skills nennen diese Stellen mit „ab 4.16.0 (laut `ping`)“;
  - ab 4.16.0 außerdem Leads finden über Google Maps (`outreach-leads-finden`) und die Personensuche
    (`outreach-personensuche`) und die ähnlichen Firmen (`outreach-aehnliche-firmen`). Auf älteren
    Servern fehlen diese Werkzeuge; die Skills sagen das dem Nutzer dann. Dazu die Google-Kennungen am Lead (`googlePlaceId`, `googleCid`) und `personKey` bei
    Leads aus der Personensuche;
  - ab 4.17.0 Website-Fakten und Firmenfakten am Lead (`lead.websiteFacts`, `lead.companyFacts`); ab
    4.18.0 trägt `agent.additionalPrompt` nur noch die Anweisung des Agenten-Profils; ab 4.19.0 lehnt die
    E-Mail-Suche der Personensuche ohne aktives Abo ab; ab 4.20.0 ist `credits_so_far` einer Suche das
    Berechnete; ab 4.21.0 meldet eine Suche Störungen der Datenquelle (`disrupted_areas`); ab 4.22.0 läuft
    ein Gebiet an der Obergrenze als Rest-Gebiet weiter;
  - ab 4.24.0 tragen Leads aus Leads finden die Attribute `maps_claim_status` und `maps_star_scores` und
    `get_lead_data` die Liste `lead.mapsRanks` (reine Information); ab 4.25.0 kann eine neue
    Personensuche Credits kosten (`search_cost`), ein Tageslimit gibt es dort nicht mehr; ab 4.28.0
    verwirft eine gestoppte E-Mail-Suche die Adresse, die gerade gesucht wird; ab 4.29.0 die Probe je
    Firma (`one_per_company`) und abgeschaltete Stichworte (`keywords_off`) der Personensuche; ab 4.30.0
    speichert `save_lead_variables` einen Gedankenstrich als Komma;
  - ab 4.26.0 fragt `edit_campaign` eigens nach, bevor es Mails ersetzt, die schon in Instantly stehen
    (`confirm_pushed_sequence_change`), und nennt unter `removed`, was es entfernt hat; ab 4.27.0 ändern
    `update_campaign_mail` und `update_campaign_setting` eine einzelne Mail bzw. Einstellung, ohne die
    Kampagne zu ersetzen, und `get_campaign_part` liest einen Teil samt Stand (`outreach-kampagne-aendern`;
    neuere Wege dort nur, wenn `ping.features` sie nennt). Auf älteren Servern geht das nur über den
    Vollersatz oder in der App;
  - ab 4.31.0 wählt die App die KI-Modelle, der Nutzer stellt nur Denktiefe und Recherche-Stufe ein
    (Seite Agents), nur mit eigenem KI-Schlüssel auch das Modell je Agent; `model_not_priced` und
    `model_missing` sind bei Credits dann ein Fall für den Support;
  - ab 4.32.0 der Filter der App für Leads: `describe_lead_filters`, `count_leads`, `list_lead_views`,
    `save_lead_view`, `delete_lead_view` und die Parameter `filter` und `view_id` an den Lead-Werkzeugen
    (`outreach-lists`, „Filter und Ansichten“; Auswahl eines Laufs in `outreach-pipeline`). Auf älteren
    Servern `filter` und `view_id` nie mitschicken;
  - ab 4.37.0 die Option „Eigener KI-Schlüssel“ eines Credit-Kontos (`own_ai_key` in
    `get_credit_balance`, `list_workspaces`, `quote_lead_run` und `start_lead_run`);
  - ab 4.33.0 Fehler und Wünsche an DealSupply melden (`report_feedback`, Melde-Regel im Skill
    `outreach`), nur wenn der Server das Werkzeug anbietet; sonst verweisen die Skills auf „Melden“ in der App;
  - ab 4.34.0 nennt `find_similar_companies` bei Überlast eine Wartezeit (`rate_limited` mit
    `retry_after`); ab 4.36.0 gibt das Zurücksetzen exportierter Leads ältere Übertragungen nur
    gemeinsam frei (`outreach-launch`);
  - ab 4.38.0 lässt der Import einer Kampagne einen Agenten weg, den das Konto nicht hat (`warnings`),
    und Angebot, Start und Fortsetzen eines Laufs nennen ihn (`agent_unavailable`);
  - ab 4.39.0 reicht der Umkreis einer Suche über Leads finden bis 100 km (vorher 50), und weitere
    Gebiete einer Suche dürfen eigene Rezensionen und Filter haben (`search_settings_differ` entfällt);
  - ab 4.40.0 nennt `approve_lead_variables` bei automatischer Übertragung an Instantly die ungeprüften
    Versandadressen (`instantly.unchecked_addresses`, `instantly.only_deliverable`);
  - ab 4.41.0 nennt das Angebot von Leads finden eine Spanne statt einer Zahl (`estimate.range`,
    `credits.expected_low`, `credits.expected_high`), der Status die Spanne je Lauf (`runs[].estimate`)
    und `budget_left`;
  - ab 4.42.0 bringt eine neue Kampagne aus ähnlichen Firmen die Qualifizierungs-Regeln der
    Ausgangskampagne mit, und `quote_changed` kommt bei der Übernahme nur noch, wenn sich das Angebot
    selbst ändert; ab 4.42.1 stimmen Status und Zähler der ähnlichen Firmen mit dem Angebot überein;
  - ab 4.44.0 nennt Leads finden zu jedem Gebiet das Land (`country`, `country_code`) und das angefragte
    Budget (`credits.budget`), ein Abbruch berechnet nur, was bis dahin gefunden war, die Personensuchen
    findet `list_prospect_searches(kind="people")`, und das Angebot der E-Mail-Suche nennt
    `subscription_required`;
  - ab 4.45.0 liefert `get_copy_rules` die Copy-Regeln der App ganz oder in Teilen (`outreach-copy`,
    „Die Regeln aus der App“); ab 4.45.1 meldet `find_similar_companies` eine Ablehnung der
    Datenquelle ohne Kosten als `rate_limited`; ab 4.46.0 tragen Telefonnummern ihre Art (`phoneType`,
    `lead.phoneLines`: Mobil, Festnetz, Service oder ungeprüft);
  - ab 4.60.0 wartet eine Übernahme der Personensuche bei einer Störung von selbst (`steps[].waiting`);
    ab 4.62.0 nennen Übergaben den Grund zurückgehaltener Leads (`held_back_by`);
  - Die optionale Kampagneneinrichtung hat **keine Ableitung aus der Versionsnummer**. Nur bei `campaign_setup` in `ping.features` und tatsächlich allen sechs Werkzeugen nach der Weiche in `outreach-campaign` verwenden. Das ist keine Aussage über die Verfügbarkeit eines Chats in der App.
  - ab 4.69.0 Signal-Suchen nach Firmen mit aktuellem Anlass (`quote_signal_search`,
    `start_signal_search`; nur in der Tool-Liste, wenn DealSupply sie für das Konto freigeschaltet hat);
    ab 4.75.0 kann eine Suche über Leads finden in einem dünnen Gebiet pausieren (`stop_reason`
    `low_yield`, weitersuchen möglich); ab 4.76.0 findet Leads finden auf Wunsch nur Betriebe ohne
    eigene Website (`only_without_website`), und der Import nimmt Zeilen ohne E-Mail und Website an,
    wenn sie eine Google-Place-ID tragen (alles in `outreach-leads-finden` bzw. `outreach-import`);
  - ab 4.79.0 der Werbe-Check als bezahltes Power-up (nur wo `list_power_ups` ihn nennt); ab 4.91.0
    lassen die Bewertungs-Filter von Leads finden Betriebe weg, bevor sie berechnet werden; ab 4.94.0
    liest `get_instantly_workspace_analytics` auch Instantly-Kampagnen ohne DealSupply; ab 4.96.0 wählt
    die KI den Anfang des Angebotssatzes je Lead (`uebergang`, `outreach-copy`);
  - ab 4.100.0 Land der Empfänger und Form der Mail (`country`, `mail_form`); ab 4.107.0 eine leere
    Kampagne (`create_campaign` mit `name`); ab 4.110.0 von Hand gesetzte Firmenangaben am Lead
    (`source: manual`); ab 4.111.0 nennt das Angebot eines Server-Laufs die Leads ohne E-Mail-Adresse
    (`without_address_count`); ab 4.112.0 nennt `mark_leads_contacted` beim Sperren die Jobs, die Leads
    aus Instantly entfernen sollen (`removal_jobs`, jeden prüfen: `outreach-launch`);
  - ab 4.120.0 stehen Verbote des Kunden bei den Mailregeln (`finalCheck`, `claim_guardrails_rule`); ab 4.122.0
    schaltet `set_power_up` beim Ausschalten ohne `stage` jede Stufe aus; ab 4.123.0 bekommen fertige Leads in
    Instantly keine angehängte Mail; ab 4.124.0 bekommt ein Lead mit fehlendem Text im Export keine Mail
    (`missing_text`); ab 4.126.0 hält der Import Adressen gesperrter Leads auf (`blocked`), ab 4.129.0 auch
    Freigabe, Übertragung und Export (`blocked_address`); ab 4.127.0 bleibt der Vermerk „exportiert“ stehen,
    und eine alte Freigabe endet, wenn ein Lead zurückkommt oder zurückgesetzt wird; ab 4.142.0 wartet eine
    Mail nach einem neuen Ansprechpartner auf den Nutzer (`contact_person_changed`, `outreach-verify`).
- `get_credit_balance`: Abrechnungsmodus und Konto. Bei `billing_mode: credits` die verfügbaren Credits
  (`available`) nennen, bei `credits_visible: false` stattdessen, dass der Nutzer das Guthaben nicht sehen
  darf; ein eigener OpenRouter-Key ist dann nicht nötig. Bei `billing_mode: byok`
  zahlt das Konto die KI mit dem eigenen OpenRouter-Key, der in der App hinterlegt sein muss (Seite
  Agents, früher KI-Modell-Einstellungen). Steht bei `billing_mode: credits` zusätzlich `own_ai_key: true`
  (ab MCP 4.37.0), läuft die KI dieses Credit-Kontos über den eigenen OpenRouter-Schlüssel: Das Guthaben
  nennen und dazusagen, dass es Power-ups und Daten zahlt und die KI im Server-Lauf keine Credits kostet.
  Die Option gehört zum Tarif; ein Admin des Workspaces schaltet sie in den Workspace-Einstellungen,
  Reiter KI. Ein- und Ausschalten beendet laufende Server-Läufe. Fragt der Nutzer danach und fehlt das Feld oder steht es auf `false`, dorthin verweisen;
  ohne die Option im Tarif fehlt die Kachel dort. In beiden Modi aus `account` die Leads im Account (`leads_in_account` von
  `lead_limit`, `-1` = unbegrenzt) nennen. Steht `subscription_required` auf `true`, lässt sich
  nichts anlegen. Den Grund nennt `purchase.blocker`: Bei `payment_pending`, `wallet_blocked` oder
  `not_payer` keinen Plankauf vorschlagen (`payment_pending`: die offene Rechnung bezahlen, `wallet_blocked`: an den Support wenden,
  `not_payer`: die zahlende Person fragen), sonst
  wählt der Nutzer zuerst in der App einen Plan.

## 2b. Workspace wählen

Rufe `list_workspaces` auf (nur lesend). Eine Verbindung gilt für alle Workspaces des Nutzers.

- **Ein Workspace:** in einem Satz nennen („Du arbeitest im Workspace Muster GmbH.“) und weiter.
- **Mehrere:** kurz zeigen (Name, Rolle, Plan; den Standard mit `default: true` markieren) und
  eine bereits getroffene Wahl zuordnen, nur bei Unklarheit nachfragen. Die Wahl gilt für das ganze Gespräch. Ist es nicht der
  Standard, die Kampagnen mit `list_campaigns(workspace=<uuid>)` neu zählen und Guthaben und Plätze
  mit `get_credit_balance(workspace=<uuid>)` neu lesen (Credits gehören zum Workspace). Wie die Skills den
  Workspace mitgeben: Workspace-Regel im Skill `outreach`.
- **Rolle `viewer`:** sagen, dass dort nur Lesen geht (ansehen und exportieren, kein Import, kein
  Lauf, keine Freigabe).
- **Offene Einladungen** in der Antwort nur nennen; annehmen geht in der App.
- **Kein `list_workspaces`** (älterer Server): Schritt still überspringen, alles läuft im
  Standard-Workspace.

## 3. Alte Skill-Kopien aufräumen (nur Claude Code, Codex)

Frühere Installationen per `npx skills add` liegen als Kopien z. B. in `~/.claude/skills/`,
`~/.agents/skills/`, `~/.codex/skills/` oder im Projektordner unter `.claude/skills/`. Sie laden
zusätzlich zum Plugin und sind oft veraltet. **Nur aufräumen, wo das Plugin installiert ist.** In Cursor und
anderen Clients ohne Plugins sind diese Ordner die Installation selbst: dort nichts löschen, sondern mit
`outreach-update` aktualisieren.

1. Suche Ordner mit den Namen `outreach`, `outreach-*`, `fulfillment*`, `demo-*`, `datenbeschaffung*`, `weg-*`, `listen-qualitaet`,
   `impressum-enrichment`, `kontaktseiten-fallback`, `enrichment-waterfall`, `outscraper-bulk`.
2. Nur nachweislich alte Paketkopien zur Löschung vorschlagen. Persönliche `mo-*`-Skills und
   Ordner, die solche Skills enthalten, nie anfassen. Die konkreten Pfade zeigen und nachfragen.
3. Erst nach Bestätigung löschen. Danach in Claude Code `/reload-plugins`.

In der Claude App bzw. claude.ai gibt es keine Kopien; dort entfällt der Schritt.

## 4. Datenbeschaffung

Nur wenn für die Einrichtung relevant und noch offen: „Willst du neue Leads selbst beschaffen (Apify oder Outscraper im eigenen Konto)?“

- **Ja:** Plugin `datenbeschaffung` aus demselben Marketplace installieren und danach
  `datenbeschaffung-setup` ausführen (Apify-Zugang prüfen)
  (Claude Code: `/plugin install datenbeschaffung@outreach-plugins`; Claude App: Customize →
  Plugins → `datenbeschaffung`; Codex: `/plugins`).
- **Nein:** überspringen. Leads lassen sich jederzeit per CSV importieren (`outreach-import`).

## 5. Updates einschalten (Claude Code)

In Claude Code sind Updates fremder Marketplaces standardmäßig aus. Empfehlen:
`/plugin` → Marketplaces → `outreach-plugins` → Auto-Update einschalten. Sonst `outreach-update`.

## 6. Erste Schritte

- **Claude Code:** Die Live-Ansicht zeigt Lead-Vorschauen und laufende Lead-Runs über dem Prompt;
  `/outreach-status` holt die laufenden Läufe des Standard-Workspace ins Band (`zu`/`auf` klappt es ein und aus).
- Weiter mit dem Einstieg `outreach` oder direkt mit `outreach-campaign`.
- Kam der Nutzer mit einem Start-Satz aus der App („Richte mit outreach die Kampagne #123 ein.“),
  nach der Einrichtung direkt damit weiter: `outreach-campaign`, Ablauf „Genannte leere Kampagne
  füllen“, mit der Nummer aus dem Satz.

## Abschluss

Kurz berichten: Umgebung, Verbindung (ja/nein, Anzahl Kampagnen, Server-Version), Workspace (Name
und Rolle, bei mehreren der gewählte), Abrechnungsmodus (Credits mit verfügbarem Guthaben, Credits mit eigenem
KI-Schlüssel oder eigener OpenRouter-Key), Leads im Account, aufgeräumte Kopien, Datenbeschaffung installiert ja/nein,
Auto-Update ja/nein.
