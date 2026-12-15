---
name: outreach-verify
description: Use when user says "outreach:verify", "mcp:verify", "verify emails", "email verification", "prüfe emails", "email review", "emails prüfen", or triggers /mcp:verify.
---

# MCP Verify — AI-Variablen-Review

> **Live-Ansicht (Claude Code mit Plugin `outreach`):** Ergebnisse von `list_leads`, `import_leads`/`get_job_status` und Lead-Runs erscheinen dort als Karte bzw. im Band über dem Prompt. Dann die Liste **nicht noch einmal als Tabelle** wiederholen – nur kurz zusammenfassen, was der Nutzer wissen oder entscheiden muss. In anderen Umgebungen (Claude-Chat, ChatGPT, Codex) wie gewohnt als kurze Liste ausgeben.

> **Workspace:** Es gilt die Workspace-Regel aus dem Skill `outreach`: Workspace kennen, `workspace` nur bei Aufrufen ohne Objekt-ID mitgeben, vor jedem Schreiben oder Lauf den Workspace nennen.
>
> **Fehler und Wünsche:** Es gilt die Melde-Regel aus dem Skill `outreach`: Nach einem Fehler, den du nicht selbst lösen kannst, fragen, ob du ihn an DealSupply melden sollst, und erst nach einem Ja `report_feedback` mit `attach_last_failure=true` aufrufen. Einen Wunsch, den DealSupply nicht kann, als Wunsch melden anbieten.

Dieser Skill orchestriert den automatischen Review von AI-generierten Variablen via MCP Business Tools. Claude prüft jede Variable und fällt je Lead ein Urteil (freigeben, ablehnen, hinweis). Standard ist der Modus „nur Urteil“: Es wird nichts geschrieben. Erst im Modus „entscheiden“, nachdem der Nutzer die Urteile gesehen hat, werden Leads freigegeben (`approve_lead_variables`) oder abgelehnt (`reject_lead_variables`). Behebbare Fehler werden nur nach Zustimmung des Nutzers nachgebessert und danach gegengeprüft.

> **Hinweis zur Parallelisierung:** Wenn dein Client parallele Subagents unterstützt (z.B. Claude Code), spawne pro Lead einen Subagent wie beschrieben. Andernfalls arbeite die Leads **sequentiell** mit exakt denselben Schritten ab — das Ergebnis ist identisch, nur langsamer.

> **Wichtig:** Vor dem Review `ping` und `list_campaigns` prüfen: Konto, Workspace und Kampagne müssen zum Auftrag passen. Die gespeicherten Variablenwerte mit `get_lead_variables` prüfen. Für eine personalisierte Demo, sofern verfügbar, zusätzlich die ganze Mail mit `get_lead_mails` lesen. Fehlt die Vorschau, ausdrücklich nur eine Prüfung von Werten und Vorlage berichten. `approve_lead_variables` setzt den Status `approved` (bereit für den Kampagnenexport, `export_campaign_leads`). Ist die Kampagne mit Instantly verknüpft und Auto-Push an, plant die Freigabe die Übertragung nach Instantly ein, wie in der App; sonst sind Push und Export eigene Schritte. Ab MCP 4.40.0 nennt die Antwort dann unter `instantly.unchecked_addresses`, wie viele freigegebene Leads mit ungeprüfter Versandadresse auf diese Übertragung warten: Ist die Zahl über 0, das dem Nutzer vor weiteren Freigaben sagen (Abschnitt `approve_lead_variables` unten). Während aktiver E-Mail-Läufe warten. Korrigiert wird nie inline: inhaltliche Korrekturen von Werten laufen über eine vollständige neue Version mit `save_lead_variables` oder eine ausdrücklich gestartete Neugenerierung (`start_lead_run`, Stufe `email`, für Mails im Review mit `regenerate_emails=true`; ohne den Schalter überspringt der Lauf sie); Änderungen an einem Variablen-Prompt über `update_ai_variable`, am festen Text einer Mail der Vorlage ab MCP 4.27.0 über `update_campaign_mail` (`outreach-campaign`, „Gezielt ändern“), auf älteren Servern und für den Umbau der Vorlage über `export_campaign_blueprint` + `edit_campaign` (Replace-all der Schritte). Generierte Werte bleiben dabei stehen; sie neu zu erzeugen kostet erneut und braucht die ausdrückliche Zustimmung.

## Prüfauftrag und Entscheidung trennen

- Aus „Kundengespräch v1“ und „Offer-Briefing v1“ die vereinbarte Leistung, deren tatsächlichen Stand und die gewünschte Antwort übernehmen. Passt die Zusage in der Mail dazu? Ist das persönliche Detail für diese Firma und Person belegt? Die gewünschte Auswahl von Copy-Mustern ist keine Prüfung der Produktion. Keine Rückfrage nach dem Arbeitsstand. Im ausdrücklich beauftragten Review die konkreten Freigaben und geltenden Regeln prüfen, nicht die Muster als Nachweis werten. Im Prüfmodus nur berichten, auch keine Adressänderung, kein Feedback und keine Ablehnung speichern.
- Vor jeder Freigabe mit Versandwirkung, auch einer einzelnen bei Auto-Push, zuerst die Startprüfung aus `outreach-launch` durchführen. Das normale Zehner-Review ersetzt diese Prüfung nicht. Keine Probefreigabe für eine Vorschau. Vor einem Adresscheck bei Auto-Push auch die wartende Menge prüfen: Der Check kann sie übertragen. Ohne bestätigten Umfang und geklärten Versandstatus nur lesen.
- Vor „entscheiden“ genau die gezeigten IDs, jeweilige Aktion, Variablenversion, mögliche zweite Person und `get_instantly_status` prüfen. Auto-Push samt Ziel vor dem Ja offenlegen. Ist diese Übertragung nicht mitbestätigt oder der Stand unklar, nicht freigeben. Hat sich die Fassung oder das Urteil geändert, zurück zu „nur Urteil“. Ein Ja zur Korrektur erlaubt weder Freigabe noch Ablehnung. Bei `art=adresse` nur die Alternative vorlegen. Versandadresse ausschließlich nach gesonderter Nutzerwahl durch die Hauptsitzung über `outreach-research` ändern, dann Anrede und Variablen erneut prüfen. Bei unklarer Schreibantwort Status nachlesen statt erneut entscheiden.

## Standard: Stichprobe statt Vollprüfung

Die meisten Fehler sind systematisch (falsche Anrede-Regel, Adressfrage, Prompt-Rangfolge) und zeigen sich
schon an wenigen Leads; eine Vollprüfung kostet etwa so viel wie das Generieren und findet darüber hinaus
nur wenige Einzelfälle. Darum:

- **Stichprobe von 10 Leads** bei einer neuen Kampagne, nach einer Änderung an Prompts oder Plugin und vor
  dem ersten Export. Die 10 über die Liste streuen (verschiedene Scores, persönliche und Sammeladressen).
- Findet die Stichprobe einen wiederkehrenden Fehler: Ursache benennen und eine gezielte Korrektur vorschlagen (Variablen-Prompt über `/outreach-campaign`, sonst im Generator). Nicht im Prüfmodus korrigieren oder neu generieren. Jede dieser Aktionen braucht eine eigene Entscheidung.
- **Vollprüfung nur auf ausdrücklichen Wunsch** des Nutzers (z. B. für eine besonders wertvolle Liste).
- Export und Push nehmen nur freigegebene Leads (`approved`). Nach bestandener Stichprobe den Rest nur
  auf ausdrückliche Bestätigung freigeben: gesammelt in der App oder mit `approve_lead_variables` je Lead
  aus der Hauptsitzung, ohne Prüf-Agenten. Leads mit offenem Hinweis (`fit`, `recht` oder nach dem
  Nachbessern noch offen) bleiben draußen.

> **Pfade:** In `get_lead_data` liegen alle Blöcke unter `lead` (`lead.emailGeneration.language`, `lead.emailGeneration.systemPrompt`, `lead.emailGeneration.salutationRule`, `lead.research`). Immer mit `stage` abrufen; der Mail-Block ist groß, gezielt die benötigten Schlüssel lesen.

## Mit dem verify-agent (Claude Code, Cowork)

Steht der Agent `outreach:verify-agent` zur Verfügung, prüft je Lead genau EIN solcher Agent (Sonnet).
Er schreibt nie Texte, liest `get_lead_variables` und `export_campaign_blueprint`, prüft Fakten gegen
die Recherche, Person, Kampagnenregeln, Copy und Versandhinweise und antwortet mit einer Zeile
`URTEIL lead=… ergebnis=<freigeben|ablehnen|hinweis> art=<text|recherche|adresse|fit|recht|-> geschrieben=… grund=…`.
Die Art sagt, wer einen Befund behebt: `text`, `recherche` und `adresse` werden nachgebessert (Schritt 4),
`fit` und `recht` entscheidet der Nutzer.

1. Kampagnenprüfung (Copy-Prüfung unten) einmal vorab, nicht je Lead. Gibt es `outreach_progress`, die
   Phase mit `outreach_progress(action="start", campaign_id, phase="verify", total=<Leads>)` anmelden; jeder
   Agent meldet sein Urteil selbst (`action="verdict"`), das Band zeigt geprüft / frei / abgelehnt / Hinweis.
   Nach dem Bericht die Phase mit `action="end"` schließen.
2. Leads wie in Phase 2 laden, dann je Lead ein Agent mit dem Auftrag
   „Kampagne <id>, Lead <id> (<Firma>). Server: <name>. Modus: nur Urteil“. Für eine separat bestätigte Entscheidung stattdessen „Modus: entscheiden. Bestätigt: <freigeben oder ablehnen>, Version: <geprüfte Version>, Auto-Push: <aus oder bestätigtes Ziel und Umfang>“. Keine Freigabe delegieren, wenn der Stand nicht sicher prüfbar ist.
   Höchstens 10 gleichzeitig (`run_in_background: true`). Für reine Urteile auch als Workflow nach `outreach-abo-lauf` mit `nur_pruefen: true` möglich. Bei Auto-Push Freigaben einzeln nacheinander ausführen, damit bei ungeprüften Adressen vor der nächsten Freigabe angehalten werden kann.
3. **Erste Läufe einer Kampagne im Modus „nur Urteil“:** Die Prüf-Agents setzen keinen Status. Erst wenn der
   Nutzer die Urteile gesehen hat, „entscheiden“; dann setzt der Agent `approved` bzw. `rejected`.
4. **Nachbessern (nur nach Zustimmung des Nutzers, nie im Modus „nur Urteil“):** Im Modus „nur Urteil“
   wird nichts geschrieben, auch keine nachgebesserte Version: Ein Fehlurteil des Prüfers würde sonst einen
   guten Text überschreiben. Erst die Urteile zeigen (je Lead Ergebnis, Art und Grund) und fragen, ob
   nachgebessert werden soll. Sagt der Nutzer ja, gilt für diesen Lauf:
   - Nur für ausdrücklich ausgewählte Urteile `ablehnen` oder `hinweis` mit `art=text|recherche|adresse` je Lead ein
     `outreach:lead-agent` (Abo, ohne zusätzliche kostenpflichtige Werkzeuge) mit dem Auftrag
     „Kampagne <id>, Lead <id> (<Firma>). Server: <name>. Nachbessern: art=<art>, Befund: <grund>“.
     Er schreibt eine neue Version (`save_lead_variables`), recherchiert bei `recherche` gezielt nach und
     schlägt bei `adresse` die belegte Adresse nur vor. Sie umzustellen ist ein eigener Schritt der Hauptsitzung nach der Nutzerwahl (`outreach-research`). Höchstens 10 gleichzeitig. Gibt es
     `outreach_progress`, die Phase mit `phase="email"` und `total=<Anzahl>` anmelden.
   - **Gegenprüfung:** Je nachgebessertem Lead (`NACHGEBESSERT …`) ein NEUER `verify-agent` im Modus
     „nur Urteil“. Wer geschrieben hat, prüft und gibt nie selbst frei, auch nicht die Hauptsitzung.
   - Höchstens eine Runde je Lead. Besteht die Gegenprüfung nicht oder meldet der Lead-Agent
     `UNVERÄNDERT`, geht der Lead mit Grund an den Nutzer.
   - Ist derselbe Befund bei drei oder mehr Leads aufgetreten, ist er systematisch: nicht einzeln
     nachbessern, sondern die Ursache beheben (Variablen-Prompt über `/outreach-campaign`) und die
     betroffenen Leads neu generieren (siehe Stichprobe oben), ebenfalls erst nach Zustimmung.
   - Ohne Subagents bessert die Hauptsitzung selbst nach (gleiche Regeln, Skill `outreach-copy`), gibt die
     Leads aber nicht frei, sondern legt sie dem Nutzer zur Freigabe vor.
5. **Nach dem Nachbessern gehen an den Nutzer nur noch `fit` und `recht`** sowie Leads, die nach einer Runde Nachbessern noch offen
   sind, jeweils mit einer Empfehlung. Im Bericht steht je nachgebessertem Lead kurz, was geändert wurde
   (alter und neuer Anker, vorgeschlagene Adresse getrennt von einem tatsächlich bestätigten Wechsel).

Ohne diesen Agenten gilt der Ablauf unten mit der Sub-Agent-Vorlage. Sie folgt demselben Verfahren: drei Urteile, Standard ist „nur Urteil“, geschrieben wird erst im Modus „entscheiden“, nachgebessert nur nach Zustimmung (Schritt 4).

## Workflow-Übersicht

```
1. list_campaigns -> Kampagne identifizieren (oder campaign_id aus Argument)
   |
2. list_leads(campaign_id, campaign_status="pending_review", fit_level="", research_status="", limit={batch_size})
   -> Leads mit generierten, noch nicht freigegebenen Variablen
   |
3. Für jeden Lead: Sub-Agent spawnen (parallel, bis zu {batch_size} gleichzeitig)
   -> Jeder Agent: get_lead_variables() -> Review -> Urteil (freigeben | ablehnen | hinweis);
      nur im Modus „entscheiden“ approve_lead_variables() bzw. reject_lead_variables()
   |
4. Batch-Report nach der Vorlage unten: Modus, Urteile (freigeben, ablehnen, hinweis), je Lead Art und Grund;
   geschrieben wird nur im Modus „entscheiden“
   |
5. Nächster Batch (remaining > 0?): im Modus „nur Urteil“ mit offset weiter, sonst list_leads erneut
   |
6. Fertig: Abschluss-Report
```

## Aufruf

| Eingabe | Verhalten |
|---------|-----------|
| `/outreach-verify` | Zeigt Kampagnen via list_campaigns, User wählt |
| `/outreach-verify 76` | Startet direkt für Kampagne 76 |
| `pruefe emails für kampagne 76` | Startet direkt für Kampagne 76 |

## Schritt-für-Schritt Anleitung

### Phase 1: Kampagne bestimmen

Wenn KEINE campaign_id als Argument übergeben wurde:

1. Rufe `list_campaigns` auf (MCP Tool)
2. Zeige dem User die Kampagnen mit `leadCounts.pending_review > 0`
3. Frage: "Für welche Kampagne soll ich Variablen reviewen?"
4. Merke dir die campaign_id
5. Vorprüfung: `list_lead_runs(campaign_id, active_only=true)` — solange für einen Lead ein E-Mail-Job wartet oder läuft (`email_generation_active`) oder ein aktiver Lauf seine E-Mail-Stufe noch vor sich hat (`lead_run_active`), lehnen `approve_lead_variables`/`reject_lead_variables` genau diesen Lead ab (Rennschutz); die übrigen Leads lassen sich reviewen. Erst nach dem Terminal-Status des Laufs reviewen. Nach einer Änderung der Kampagnenkonfiguration (Variablen, Schritte) vorhandene Werte nicht blind freigeben, sondern gegen die aktuelle Konfiguration prüfen (`export_campaign_blueprint`) und bei Abweichung dem Nutzer vorschlagen, neu zu generieren (nur nach Zustimmung des Nutzers, nie im Modus „nur Urteil“; Schritt 4 unter „Mit dem verify-agent“).

Wenn campaign_id als Argument übergeben wurde: dieselbe Vorprüfung auf aktive Läufe (Punkt 5, `list_lead_runs(campaign_id, active_only=true)`), dann zur Copy-Prüfung.

**Copy-Prüfung der Kampagne (Pflicht, einmal pro Kampagne):** Den Skill `outreach-copy` laden und die Sequenz aus `export_campaign_blueprint(campaign_id)` gegen dessen Selbstprüfung und Prüfliste halten; ab MCP 4.45.0 zuerst die ganzen Regeln der App für diese Kampagne lesen, `get_copy_rules(campaign_id, parts=["intro"])` und `get_copy_rules(campaign_id, parts=["mails"])` (die Prüfung einer ganzen Sequenz ist keine kleine Änderung), und wo sie von `outreach-copy` abweichen, nach der App prüfen (`outreach-copy`, „Die Regeln der App zuerst“). Die Punkte: Wortlimits je Step (Anrede und ein Bezug von bis zu 2 Sätzen eingerechnet), EIN CTA, kein Pitch, Offer und `{{ai.intro}}` nur in Step 1, zweiter Satz zum Angebot passend zur Karte (A/B/C der feste Satz der Karte, D/E keiner; mit „Angebot je Lead“ `{{ai.offer_text}}`, `{{ai.angebot_ausfuehrung}}`, `{{ai.offer_cta}}` und Step 3 mit dem neutralen Schluss), Angebotssatz, zweiter Satz und Schlussfrage je ein eigener Absatz, kein Link in Step 1 und kein „Link“ im Schlusssatz, Spam-Wörter, nur erlaubte Platzhalter, Betreffzeilen, Umlaute, `salutation` passend zu Text und `hallo`-Prompt. Ist `campaign.language` `en` (ab MCP 4.7.0), müssen Sequenz und Prompts englisch sein, Anrede `Hi {first name},` bzw. `Hi there,` und Gruß `Best,`; die deutschen Punkte (Umlaute, du/Sie, „…“) entfallen dann (siehe `outreach-copy`, Abschnitt „Kampagnensprache“). Kein Befund: ein fester zweiter Satz statt `{{ai.angebot_ausfuehrung}}` (Standard seit outreach 0.7.0), eine Kampagne ohne Varianten von Mail 1 (Tests sind für Erfahrene und standardmäßig aus) und Mail 3 mit dem neutralen Schluss bei „Angebot je Lead“. Fehlende Varianten sind nur ein Befund, wenn die Kampagne Tests trägt (Variablen `betreff_b` bzw. ein zweites Intro, aber keine passende Variante in Step 1). Funde dem User vor dem Review nennen: Fehler im festen Text oder in den Prompts behebt kein Approve, sie gehören über `/outreach-campaign` korrigiert. Ob trotzdem reviewt wird, entscheidet der User.

**Batch-Größe nur bei offener Auswahl klären.** Bereits genannte IDs und Stichprobengröße gelten über alle Batches. Nur im vereinbarten Umfang weiterblättern, `remaining` allein erweitert den Auftrag nicht.

Frage den User:
"Wie viele Leads pro Batch? (Default: 10)"
- 10 (Standard)
- 50 (Schneller, 50 parallele Agents)
- 100 (Aggressiv)
- 200 (Maximum)

Merke dir die Antwort als `{batch_size}`. Wenn der User einfach Enter drückt oder nichts sagt: `batch_size = 10`.

Dann weiter zu Phase 2.

### Phase 2: Leads laden (Batch)

Rufe auf:
```
list_leads(
  campaign_id = <ID>,
  campaign_status = "pending_review",
  fit_level = "",
  research_status = "",
  limit = {batch_size}
)
```

**WICHTIG:** `campaign_status="pending_review"` filtert auf Leads mit generierten, noch nicht freigegebenen Variablen. `fit_level=""` und `research_status=""` MUESSEN explizit gesetzt werden — die Defaults (`qualified`/`researched`) filtern sonst still mit, und pending_review-Leads aus Server-Runs ohne eigene Qualifizierung/Research tauchen NIE im Review auf ("Keine Leads zur Review" trotz pending_review > 0 in list_campaigns).

Merke dir aus der Response:
- `campaign.name` und `campaign.id`
- `total` (Gesamtzahl zu reviewender Leads)
- `remaining` (verbleibend nach diesem Batch)
- Die `leads[]` mit IDs und Basisdaten

Wenn `leads` leer ist: „Keine offenen Mails in dieser Auswahl.“ Nicht auf eine erfolgte Freigabe schließen.

### Phase 3: Sub-Agents spawnen (parallel)

Für jeden Lead ausschließlich die tatsächlich verfügbare Agent-Signatur nutzen und den Berechtigungsmodus erben. Keine Umgehungsmodi oder nicht unterstützten Background-Parameter setzen; ohne Parallelisierung sequentiell arbeiten.
- `name`: "verify-{lead.company}" (auf 20 Zeichen begrenzen)
- `description`: "Mailvorschau und Variablen für {lead.company} prüfen"

**WICHTIG:** Spawne ALLE Agents eines Batches in EINEM Message-Block, damit sie parallel laufen.

#### Sub-Agent Prompt Template

Für jeden Lead den folgenden Prompt zusammenbauen. **Ersetze die Platzhalter** mit den tatsächlichen Daten aus der list_leads Response:

```
Du reviewst AI-generierte Variablen für einen Lead via MCP Tools.

KAMPAGNE: {campaign.name} (ID: {campaign.id})
LEAD: {lead.company} (ID: {lead.id})
LEAD VERSANDADRESSE: {lead.sendingEmail || lead.email}
LEAD WEBSITE: {lead.website}
MODUS: {nur Urteil | entscheiden}   (Standard: nur Urteil)

## Schritte

1. Rufe get_lead_variables(campaign_id={campaign.id}, lead_id={lead.id}) auf
   Dazu einmal export_campaign_blueprint(campaign_id={campaign.id}) für die Variablen-Prompts, die Anrede
   (emailAgentConfig) und die festen Steps, und einmal get_lead_data(campaign_id={campaign.id},
   lead_id={lead.id}, stage="email"): Nur dort stehen lead.contactStatus, lead.emailVerdicts,
   lead.companyFacts und lead.websiteFacts. Die Antwort ist groß, gezielt diese Schlüssel lesen.
2. Lies JEDE Variable in variables[] sorgfältig (name + value); eine Zeile mit fallback: true ist eine Intro-Variante im Rückfall: Sie zeigt den aktuellen Text von Variante A, ist kein fehlender Wert und kein Befund, weil sie gleich lautet
3. Prüfe Research-Daten und Lead-Stammdaten für Kontext
4. REVIEW — Prüfe JEDE Variable gegen die Verification-Checkliste (siehe unten)
5. URTEIL bilden, genau eines:
   a) freigeben: ALLE Variablen bestehen die Checkliste
   b) ablehnen: MINDESTENS EINE Variable ist unbrauchbar (Entscheidungslogik unten)
   c) hinweis: ein kleiner Befund, der die Mail nicht unbrauchbar macht
6. SCHREIBEN nur nach dem Modus:
   - Modus „nur Urteil“: nichts schreiben, keinen Status setzen.
   - Modus „entscheiden“: nur bei unverändertem Urteil und genau der für diesen Lead bestätigten Aktion, sonst nichts schreiben. Bei freigeben approve_lead_variables(campaign_id={campaign.id}, lead_id={lead.id}),
     bei ablehnen reject_lead_variables(campaign_id={campaign.id}, lead_id={lead.id}, reason="..."),
     bei hinweis nichts schreiben. Nie selbst nachbessern.
     Trägt die Antwort von approve_lead_variables den Schlüssel instantly (ab MCP 4.40.0), an die Antwortzeile
     anhängen: instantly_ungeprueft=<unchecked_addresses> nur_zustellbar=<ja|nein>

## Verification-Checkliste (pro Variable)

Grundlage sind die Abschnitte „Kampagnensprache“, „Anrede und Ansprache“ und „Intro-Regeln“ des Skills outreach-copy (laden). Weichen sie von den Regeln in `lead.emailGeneration.systemPrompt` ab (ab MCP 4.45.0 dieselben wie `get_copy_rules`), gilt `systemPrompt`; je Lead wird `get_copy_rules` nicht aufgerufen. Prüfe JEDE Variable gegen ALLE folgenden Kriterien:

### Personalisierung
- [ ] Bezug zu Research/Website erkennbar? (nicht generisch)
- [ ] Informationen stimmen mit Lead-Daten überein? (Company, Website, Branche, Stadt)

### Sprache & Stil
- [ ] In der Sprache der Kampagne? (`get_lead_data` → `lead.emailGeneration.language`, ab MCP 4.7.0; fehlt es: Deutsch). Bei `en`: alles auf Englisch, `hallo` genau nach `salutationRule` („Hi Vorname,“ bzw. „Hi there,“), natürliches US-Englisch; die deutschen Punkte dieser Liste (Umlaute, „vorallem“, du/Sie, „Hallo …“, deutsche Einstiege und Reaktionen) entfallen, es gelten die Regeln aus `lead.emailGeneration.systemPrompt`. Ein Wert in der falschen Sprache ist ein Ablehnungsgrund.
- [ ] Umlaute korrekt? (echte Ä/Ö/Ü/ä/ö/ü/ß, nicht AE/OE/UE/ae/oe/ue/ss)
- [ ] Kein "vorallem"? (korrekt: "vor allem")
- [ ] Anrede konsistent zwischen allen Variablen und passend zur Kampagnen-Ansprache (`get_lead_data` → `lead.emailGeneration.salutationRule`)? Nie gemischt.
- [ ] Länge angemessen? (nicht zu kurz, nicht zu lang)
- [ ] Keine Leerzeilen am Anfang oder Ende?
- [ ] Keine M-dashes? (nur normale Bindestriche -)

### Copy-Regeln (outreach-copy)
- [ ] hallo: nur die Begrüßungszeile mit Komma. Gibt der Variablen-Prompt der Kampagne eine eigene Form vor, gilt diese; sonst Format passend zur Ansprache (Du: „Hallo Vorname,“ der Person der Versandadresse, bei generischen Adressen des Entscheiders aus der Recherche, Fallback „Hallo,“ (dann Text im Singular, „dein Team“); Sie: „Hallo Frau/Herr Nachname,“ bzw. „Guten Tag,“, nie „Guten Tag Herr/Frau Nachname,“; ohne belegte Anrede „Guten Tag Vorname Nachname,“ (G18))? Nie „Hallo Herr/Frau …“, „Hallo <Firma> Team,“ oder „Hallo zusammen,“, keine Anrede mit ihr/euch, kein erfundener Name oder Titel? Tatsachen über einen Betrieb mit mehreren Personen mit ihr/euer („dass ihr … habt“) sind KEIN Fehler, ein du/ihr-Wechsel im selben Satz schon; Firmenleistungen nie als „du hast …“ an eine Person, die sie nicht selbst erbracht hat.
- [ ] intro: max. 2 Sätze, erster Buchstabe klein, weitere Sätze groß?
- [ ] intro: ausschließlich positiv (Lob/anerkennende Beobachtung), über den Empfänger, kein Problem benannt?
- [ ] intro: keine verbotenen Wörter/Formen („Lücke", „Hürde", „Problem", „leider", „schade", „noch nicht", „fehlt", „begrenzt", „veraltet", „ausbaufähig", „verschenkt Potenzial", Konjunktiv-Wunsch, Ratschlag, Selbstvorstellung/Pitch, Floskel wie „bin auf eure Webseite gestoßen")?
- [ ] intro: Anker nach der Rangfolge des Servers (1. Anzahl und Schnitt mit ein oder zwei Worten zum Inhalt, nur ab 30 Bewertungen und 4,5 und mit belegtem Lob, ohne Schluss > 2. Lob aus Bewertungstexten als Paraphrase, Plural oder „immer wieder“ nur, wenn mindestens drei Rezensionen dieses Lob tragen > 3. abhebendes Website-Detail > 4. Anzahl und Schnitt allein, gleiche Schwellen, gerundet, mit Komma, bei Widerspruch der kleinere Wert > 5. Fallback; bei mehreren tragenden Ankern der mit Bezug zum Angebot); Stellenanzeige als Erkenntnis über den Betrieb, nicht als „du suchst“; zweiter Satz konkret und ohne Vorwegnahme des festen Texts; nichts, das einer anderen Person gehört, der angeschriebenen Person zugeschrieben?
- [ ] intro: Ein Schluss ist nie Pflicht; fehlt er (`closingWritten: kein_abschluss`), ist das nie ein Befund. Nur ein vorhandener Schluss wird geprüft, nach der Rangfolge (hinter Kundenlob, Auszeichnung oder lobendem festem Folgesatz keiner, doppeltes Lob ist ein Befund; sonst eine kurze, schlichte Reaktion in der Vergangenheit direkt hinter dem benannten Detail, die es nicht wiederholen muss; eine Würdigung nur ausnahmsweise mit etwas Neuem, eine Folgerung „das zeigt, wie …“ oder Gutachten-Ton ist ein Befund; ein fehlender Schluss ist keiner), kein Mechanik-Nutzen („so können sich Interessierte vorab ein Bild machen“), kein leeres Prüfer-Urteil über die Qualität der Arbeit („das wirkt vertrauenswürdig“, „da machst du vieles richtig“), ohne Floskel oder Superlativ ohne Detail und ohne Erfundenes (nicht beim Fallback-Satz)? Die Reaktion schlägt der Server je Lead aus einer festen Liste vor: Wiederholungen über die Kampagne sind erwartet und kein Befund; gleich lautende Würdigungen und Mechanik-Nutzen (etwa „Interessierte können sich vorab orientieren“ bei Bewertungszahlen) sind einer.
- [ ] intro: besteht den Austauschtest (passt nicht auf zehn andere Betriebe derselben Branche in der Stadt) und nennt nichts von der Sperrliste der Kampagne außer als Bewertungslob, oder ist wörtlich der Fallback-Satz aus dem Prompt?
- [ ] Keine Frage, kein Ausrufezeichen, kein Link, keine sichtbaren Platzhalter ([…], {{…}}) in hallo/intro?
- [ ] Schließt der feste Folgesatz der Entry-Mail („Genau deshalb …" / „Deswegen war ich so frei …") flüssig an, und bleibt die Entry-Mail mit diesem intro unter 120 Wörtern?
- [ ] Nur bei „Angebot je Lead“ (Mail 1 mit `offer_text`, `angebot_ausfuehrung` und `offer_cta` ohne `offerRole`): `offer_text` und `offer_cta` sind Werte des Servers (Absatz 1 und 3 des gewählten Angebots), kein Befund zum Wortlaut. `angebot_ausfuehrung` (Absatz 2) folgt der Anweisung im Prompt: genau ein Satz, höchstens 25 Wörter, nach der Regel der Karte (C beginnt wörtlich mit „Ich bin gerade noch an den letzten Feinheiten dran, vor allem“ und nennt genau ein Detail, ohne „morgen“; A im Konjunktiv, nie als erledigte Arbeit), nichts über die Lieferzusage hinaus, keine Zahl, die sie nicht nennt, auch keine aus der Recherche (Bewertung, Punkte, Jahre, Kundenzahl), nichts, was das Intro dieses Leads schon nennt (Projekt, Kunde, Produkt, Auszeichnung, Ort, Zahl), keine Frist, kein Gespräch oder Termin, keine Frage, kein Lob, keine Wiederholung von Absatz 1, keine Bedingung im Text, nichts, das nach einem Mangel des Leads klingt, und es passt zum Angebot in `offer_text`. Die Wahl folgt „WAHL DES ANGEBOTS“: ein weiteres Angebot nur, wenn seine Bedingung im `WEBSITE-BEFUND` der Recherche belegt ist („unklar“ oder nicht erwähnt zählt nicht), sonst das Haupt-Angebot (ab MCP 4.15.0 Nummer 1), bei mehreren das mit der kleinsten Nummer. Eine andere Wahl ist ein Ablehnungsgrund.
- [ ] Trägt `angebot_ausfuehrung` die Marke `markWritten: satz_zu_lang` (mehr als 25 Wörter, unverändert gespeichert)? Dann ablehnen; neu geschrieben wird erst nach Zustimmung des Nutzers (Schritt 4 unter „Mit dem verify-agent“).
- [ ] Nennt `routing` bei zwei angeschriebenen Personen (Person 2 mit eigener Mail) die andere Person als Alternative statt offen zu sagen, dass sie auch geschrieben bekam (Fall D)? Dann ablehnen.
- [ ] Nutzt eine Variable Tracking oder Pixel der Website als Aufhänger (`lead.websiteFacts.tracking`, `tagManager`, ab MCP 4.17.0), oder nennt sie eine Website-Tatsache im Defizit-Ton? Dann ablehnen. `checked: false` heißt nicht gelesen, nie „nichts gefunden“.
- [ ] Steht eine Mitarbeiterzahl oder ein Gründungsjahr aus `lead.companyFacts` mit `approximate: true` als genaue Zahl in der Mail? Dann ablehnen.
- [ ] Ein fester zweiter Satz in Mail 1 und eine fehlende `angebot_ausfuehrung` sind kein Befund; fehlende Werte für Varianten (`betreff_b`, zweites Intro) nur, wenn die Kampagne Tests trägt.

### Inhaltliche Korrektheit
- [ ] Keine internen Metriken erwähnt? (SEO-Score, Overall-Score, Fit-Level, Need-Flags, Dimension-Scores, Opportunity Score, ranked Keywords)
- [ ] Keine HTTPS/SSL-Behauptungen? ("ohne HTTPS", "kein SSL" — selbst wenn die Website nur http erreichbar ist)
- [ ] Kein harscher Deficit-Sprech? (ausbaufähig, nicht erreichbar, fehlerhaft, unzureichend, kaum nutzbar, schwach, schlecht)
- [ ] Faktisch korrekt? (keine erfundenen Findings, keine vermeintlichen "Probleme" die nicht existieren)

### Versand
- [ ] Hat der Lead einen Kontaktstatus, der den Versand sperrt (`lead.contactStatus` = `do_not_contact`)? Dann hinweis mit art=recht, nie freigeben.
- [ ] Steht die Versandadresse (`lead.sendingEmail`) in `lead.emailVerdicts` mit Urteil `invalid`? Gibt es eine andere Adresse desselben Betriebs mit `valid`: art=adresse, sonst hinweis mit art=recht.
- [ ] Empfiehlt die Recherche (`lead.research.bestEmail`, Adress-Hinweise im Bericht) eine andere Adresse desselben Betriebs als die Versandadresse, oder ordnet sie die Versandadresse einem Dritten zu? Dann art=adresse bzw. art=recht.

### Technisch
- [ ] Variable hat Status "success" (nicht "error" oder "skipped")
- [ ] Inhalt ist nicht leer

## Entscheidungslogik

- **freigeben** (im Modus „entscheiden“ `approve_lead_variables`): ALLE Variablen passen die Checkliste → freigegeben für CSV-Export; bei verknüpfter Kampagne mit Auto-Push geht der Lead danach nach Instantly
- **hinweis**: ein kleiner Befund, der die Mail nicht unbrauchbar macht (etwa ein doppeltes Lob im Schluss). Nie selbst entscheiden; der Nutzer sieht ihn im Bericht.
- **ablehnen** (im Modus „entscheiden“ `reject_lead_variables(reason=...)`): MINDESTENS EINE Variable bricht die Checkliste oder ist grundlegend unbrauchbar:
  - Komplett generischer Text (kein Personalisierungs-Bezug)
  - Falsche Lead-Informationen (falsches Unternehmen, falsche Branche)
  - Interne Metriken im Text (Score-Werte, Fit-Level etc.)
  - Erfundene Findings, die nicht in der Research stehen
  - Anrede-Mix oder andere Style-Bruch
  - Verstoß gegen die Copy-Regeln aus outreach-copy (Kritik-Opener, mehr als 2 Sätze, Großbuchstabe am Anfang, „Hallo Herr/Frau …" oder „Hallo zusammen," oder Anrede mit ihr/euch; ihr/euer für Tatsachen über den Betrieb und für das, was die Firma bekommt, ist erlaubt)
  - Bei „Angebot je Lead“: Absatz 2 bricht die Regeln der Anweisung, oder das gewählte Angebot passt laut Recherche nicht zum Lead
  - Falsche HTTPS/SSL-Behauptungen

`reason` muss konkret sein (nennt die problematische Variable + den Defekt). Er steht nur im Audit-Log: Beim manuellen Re-Generate via `/outreach-generate` oder `save_lead_variables` den Grund selbst mitgeben; der Server-Lauf liest ihn nicht.

Gib am Ende genau eine Zeile zurück:
URTEIL lead={lead.id} ergebnis=<freigeben|ablehnen|hinweis> art=<text|recherche|adresse|fit|recht|-> geschrieben=<ja|nein> grund=<Variable und Defekt>
```

### Phase 4: Ergebnisse sammeln & Report

Warte bis ALLE Sub-Agents des Batches fertig sind (sie laufen im Background — du wirst benachrichtigt).

Zähle:
- Urteile je Ergebnis: freigeben, ablehnen, hinweis
- Im Modus „entscheiden“ zusätzlich: freigegeben (approve_lead_variables erfolgreich), abgelehnt (reject_lead_variables erfolgreich)
- Im Modus „entscheiden“ (ab MCP 4.40.0): Nennt eine Antwortzeile `instantly_ungeprueft=<n>` mit n über 0, die höchste Zahl des Batches merken. Vor dem nächsten Batch dem Nutzer sagen, was das heißt (Abschnitt `approve_lead_variables`: ungeprüft an Instantly bzw. bei `nur_zustellbar=ja` wartend in der App), und bei ungeprüftem Versand fragen, ob weiter freigegeben werden soll
- Fehler (Agent-Fehler oder Tool-Fehler)

Zeige Batch-Report:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Batch {batch_nr}/{total_batches} abgeschlossen
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Modus: {nur Urteil | entscheiden}
Geprüft: {processed}/{total_leads} Leads
Urteile: freigeben {freigeben_count} | ablehnen {ablehnen_count} | hinweis {hinweis_count} | Fehler: {error_count}
Geschrieben (nur im Modus „entscheiden“): approved {approved_count} | rejected {rejected_count}
Verbleibend: {remaining}

Je Lead mit ablehnen oder hinweis eine Zeile:
{lead.company} (ID {lead.id}): {ablehnen | hinweis}, art={text|recherche|adresse|fit|recht}, {grund}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Phase 5: Nächster Batch oder Abschluss

Wenn `remaining > 0`: Zurück zu Phase 2. Im Modus „entscheiden“ der nächste `list_leads`-Aufruf (entschiedene Leads fallen aus der Auswahl). Im Modus „nur Urteil“ ändert sich kein Status: die Leads einmal laden, die IDs behalten und mit `offset` weitergehen, sonst kommt derselbe Batch wieder.

Wenn `remaining == 0` oder keine Leads mehr: Zeige Abschluss-Report:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MCP Verify abgeschlossen
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Kampagne: {campaign.name} (ID: {campaign.id})
Modus: {nur Urteil | entscheiden}
Gesamt geprüft: {total_processed} Leads
Urteile: freigeben {total_freigeben} | ablehnen {total_ablehnen} | hinweis {total_hinweis} | Fehler: {total_errors}

Im Modus „nur Urteil“:
Status: Nichts geschrieben, kein Lead ist freigegeben oder abgelehnt. Die Urteile sind ein Vorschlag.
        Nächster Schritt: Urteile ansehen, dann „entscheiden“ und, wenn gewünscht, nachbessern.

Im Modus „entscheiden“:
Status: {total_approved} Leads auf "approved" gesetzt (ready für CSV-Export; mit Auto-Push auf dem Weg nach Instantly)
        {total_rejected} Leads auf "rejected" gesetzt (nicht im Export; siehe Hinweis)
        {total_hinweis} Leads mit Hinweis unverändert: Die Entscheidung liegt beim Nutzer.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**WICHTIG — "rejected" ist NICHT final:** Ein rejected-Lead zählt als generierungsbedürftig — der nächste E-Mail-Run bzw. Re-Generate erzeugt neue Variablen und setzt ihn zurück auf pending_review. Der `reason` landet nur im Audit-Log; die Neu-Generierung des Servers sieht ihn nicht. Soll die Begründung künftige Mails beeinflussen, zusätzlich `set_lead_email_feedback(campaign_id, lead_id, liked=false, comment="<Grund>")` setzen: Die jeweils drei jüngsten Urteile je Richtung fließen als Beispiele in den E-Mail-Prompt der Kampagne (Übersicht mit `list_lead_email_feedback`, Rücknahme mit `delete_lead_email_feedback`). Das Urteil ist unabhängig von approve/reject und verlangt erzeugte Variablenwerte sowie einen E-Mail-Schritt. Soll ein Lead DAUERHAFT raus: aus der Kampagne entfernen oder `mark_leads_contacted(lead_ids=[<lead_id>], status="do_not_contact")` setzen — dann wird er in allen Kampagnen seines Workspaces von AI-Jobs und Exporten ausgeschlossen.

## MCP Tool Reference

### list_campaigns

**Optional `workspace`** (uuid aus `list_workspaces`, siehe Workspace-Regel). Gibt die Kampagnen des Workspaces zurück, ohne Angabe die des Standard-Workspaces.

Response-Felder:
- `campaigns[].id` — Kampagnen-ID
- `campaigns[].name` — Name
- `campaigns[].leadCounts.pending_review` — Anzahl Leads zur Review
- `campaigns[].leadCounts.approved` / `.rejected` — Final-Status-Zähler

### list_leads

| Parameter | Typ | Default | Beschreibung |
|-----------|-----|---------|--------------|
| `campaign_id` | int | **required** | Kampagnen-ID |
| `limit` | int | `10` | Anzahl Leads (1-200) |
| `campaign_status` | string | `"processing"` | Campaign-Status-Filter |

**WICHTIG:** Für den Verify-Workflow immer `campaign_status="pending_review"` verwenden!

### get_lead_variables

| Parameter | Typ | Default | Beschreibung |
|-----------|-----|---------|--------------|
| `campaign_id` | int | **required** | Kampagnen-ID |
| `lead_id` | int | **required** | Lead-ID |

Gibt zurück:
- `campaign` (id, name)
- `lead` (id, email, company, website, score, research, qualification = Urteil DIESER Kampagne mit fitLevel und summary, sonst null)
- `version` — aktuelle Variablen-Version
- `variables[]` — Array mit:
  - `name` — Variablen-Name (z.B. "hallo", "intro")
  - `value` — der generierte Text
  - `status` — "success", "error", "skipped"
  - `errorMessage` — bei status=error
  - `generatedAt` — ISO-Timestamp
  - `anchorWritten`, `closingWritten` — Tags einer Intro-Variable (ab MCP 4.10.0; Anker wie `kundenstimme`, `besonderheit`, `ersatzsatz`, `rueckfall`; Schluss `reaktion`, `kein_abschluss`, `wuerdigung`), sonst `null`
  - `fallback: true` — weitere Intro-Variante (`intro_b` …) ohne eigenen Text (keine Zeile, leer, fehlgeschlagen oder wörtlich wie Variante A): `value` ist der aktuelle Text von Variante A, `anchorWritten` ist `rueckfall`. Kein fehlender Wert, kein Ablehnungsgrund
  - `notStored: true` — zusätzlich bei einem Rückfall ohne eigene Zeile
  - `markWritten` — was der Server beim Speichern bemerkt hat, nie eine Ablehnung: `betreff_rueckfall`, `rueckfall_trotz_anker`, `gleicher_gegenstand`, `satz_zu_lang` (der zweite Angebotssatz `angebot_ausfuehrung` hat mehr als 25 Wörter und ist unverändert gespeichert: ein Befund für `ablehnen`, `art=text`); sonst `null`
  - `editedByHandAt` — gesetzt, wenn jemand den Text nach dem Schreiben von Hand geändert hat
  - `offerRole`, `templateState`, `deviationReason`, `deviationConfirmedAt` — ab MCP 4.11.0 bei Angebotsblöcken: `templateState: template` ist die Vorlage des Schwerpunkts (Serverwert, kein Befund zum Wortlaut), `adapted` eine Anpassung mit Grund
- `offerFocus` — ab MCP 4.11.0 der Schwerpunkt des Leads (`focusRank`, `focusLabel`, `fitState`, `checkSource`, `checkAnswers`, `choiceState`)
- `secondPerson` — ab MCP 4.11.0 Person 2 (`email`, `name`, `role`, `eligibility`, `reason`, `status`, eigene `variables`) oder `null`; eine Freigabe gilt für beide Personen
- `totalVariables` — Anzahl Variablen (zählt `notStored`-Zeilen mit)

### approve_lead_variables

| Parameter | Typ | Default | Beschreibung |
|-----------|-----|---------|--------------|
| `campaign_id` | int | **required** | Kampagnen-ID |
| `lead_id` | int | **required** | Lead-ID |

Setzt `LeadCampaignStatus.status = approved`. Voraussetzung: mindestens eine `LeadAIVariableValue` muss existieren — sonst `variables_not_found`. Gesperrt ist nur der einzelne Lead: `email_generation_active`, solange sein E-Mail-Job wartet oder läuft, `lead_run_active`, solange ein aktiver Lauf seine Mail noch schreibt. Die anderen Leads der Kampagne bleiben freigebbar.

Success-Response:
```json
{
  "status": "success",
  "lead_id": 456,
  "campaign_id": 123,
  "variables_approved": 2,
  "campaign_status": "approved"
}
```

Ist die Kampagne mit Instantly verknüpft und die automatische Übertragung an, trägt die Antwort ab MCP 4.40.0 zusätzlich `instantly`:

```json
{ "instantly": { "auto_push": true, "only_deliverable": false, "unchecked_addresses": 12 } }
```

- `unchecked_addresses`: so viele freigegebene Leads warten auf die Übertragung und haben eine Versandadresse ohne gültiges Prüfergebnis (nie geprüft oder die Prüfung ist zu alt), der gerade freigegebene mitgezählt. Die Freigabe wird deswegen nie abgelehnt.
- `only_deliverable`: die Einstellung „Nur zustellbare Adressen“ der Kampagne. Schalten lässt sie sich nur in der App (Kampagne, Reiter „Versand“).
- Ohne Verknüpfung oder ohne automatische Übertragung fehlt der Schlüssel: Dann übergibt die Freigabe nichts an Instantly, und die App fragt beim Übertragen von Hand selbst nach.

**Ungeprüfte Adressen vor weiteren Freigaben ansprechen.** Ist `unchecked_addresses` über 0, nach dieser Freigabe anhalten und dem Nutzer sagen, was gilt, bevor weitere Leads freigegeben werden:

- `only_deliverable: false`: „X freigegebene Leads haben eine ungeprüfte Versandadresse und gehen so an Instantly. Unzustellbare Adressen schaden dem Ruf der Absender-Domain.“ Auf den E-Mail-Check hinweisen: in der App im Reiter „Versand“ („Jetzt prüfen“, die App nennt dort die Credits, die er kostet) oder als Power-up im Lauf (`list_power_ups`). Nicht jedes Konto hat ihn; dann die Prüfung in Instantly nennen. Dazu die Einstellung „Nur zustellbare Adressen“ im selben Reiter nennen. Dann fragen, ob trotzdem weiter freigegeben werden soll.
- `only_deliverable: true`: Nichts Ungeprüftes geht hinaus. Sagen, dass X Leads freigegeben in der App warten, bis eine Prüfung ihre Adresse als zustellbar bestätigt; unsichere Adressen (das Postfach lässt sich nicht bestätigen) warten, bis der Lead eine andere Adresse bekommt oder die Einstellung aus ist. Auf den E-Mail-Check hinweisen. Weiter freigeben ist dann unbedenklich.

Einmal je Kampagne und Gespräch reicht; steigt die Zahl später deutlich, noch einmal nennen. Der CSV-Export ist davon unberührt.

### reject_lead_variables

| Parameter | Typ | Default | Beschreibung |
|-----------|-----|---------|--------------|
| `campaign_id` | int | **required** | Kampagnen-ID |
| `lead_id` | int | **required** | Lead-ID |
| `reason` | string | **required** | Ablehnungsgrund (non-empty) |

Setzt `LeadCampaignStatus.status = rejected`. `reason` wird nur im Logger-Audit-Trail festgehalten (leadId, campaignId, userId, reason). Leerer `reason` => `validation_failed`; ohne erzeugte Werte `variables_not_found`; solange ein aktiver Lauf die Mail dieses Leads noch schreibt `lead_run_active` bzw. `email_generation_active` (nur dieser Lead).

Success-Response:
```json
{
  "status": "success",
  "lead_id": 456,
  "campaign_id": 123,
  "variables_rejected": 2,
  "reason": "Variable 'intro' enthält erfundene HTTPS-Behauptung",
  "campaign_status": "rejected"
}
```

## Fehlerbehandlung

| Fehler | Aktion |
|--------|--------|
| `list_leads` gibt leere leads[] | "Keine Leads zur Review" -> STOP |
| Sub-Agent approve/reject Error | Fehler notieren, weitermachen mit nächstem Lead |
| `variables_not_found` | Keine erzeugten Werte — Lead gehört in die Generierung, nicht ins Review |
| `no_contact_email` (approve) | Ab MCP 4.0.0: der Lead hat keine Versandadresse und darf nicht freigegeben werden. Überspringen, im Report nennen; mit `reject_lead_variables` ablehnen, wenn er aus dem Review verschwinden soll |
| `undeliverable_address` (approve) | Ab MCP 4.6.0: Das Postfach der Versandadresse existiert laut Prüfung nicht. Überspringen, im Report nennen; eine andere Adresse desselben Betriebs nur auf Wunsch des Nutzers mit `switch_primary_email` wählen |
| `foreign_sending_address` (approve) | Die Versandadresse gehört laut Recherche einem anderen Unternehmen: überspringen, im Report nennen |
| `validation_failed` (reject) | `reason` fehlt oder ist leer — konkreten Grund nachliefern |
| `lead_run_active` | Parallel läuft ein Server-Lauf mit E-Mail-Stufe — Review pausieren, `get_lead_run_status` bis Terminal-Status, dann fortsetzen |
| `email_generation_active` | Die Mail dieses Leads wird gerade generiert — Lead überspringen und nach dem Job erneut prüfen, die übrigen weiter reviewen |
| Sub-Agent Timeout/Crash | Als Fehler zählen, im Report erwähnen |
| Alle Agents eines Batches fehlgeschlagen | Warnung ausgeben, User fragen ob fortfahren |
| Netzwerk/MCP-Verbindungsfehler | 1x Retry, dann STOP mit Fehlermeldung |

**Kein automatischer Retry einzelner Leads** — fehlgeschlagene Leads können später mit `/outreach-verify` erneut verarbeitet werden (sie behalten den Status `pending_review` und tauchen wieder in list_leads auf).

## Wichtige Hinweise

1. **Prüfen ohne Rückfragen zu bekannten Angaben:** Standard „nur Urteil“. Entscheidungen und Korrekturen erst nach Sichtung der Ergebnisse separat beauftragen lassen. Nur die jeweils bestätigte Aktion durchführen.
2. **{batch_size}er-Batches** — {batch_size} Leads pro Batch (vom User gewählt, Default 10, Maximum 200).
3. **Parallel:** nur reine Urteile im vereinbarten Rahmen, höchstens zehn gleichzeitig. Freigaben bei Auto-Push einzeln mit aktueller Prüfung.
4. **Idempotent** — Freigegebene/abgelehnte Leads tauchen nicht mehr in list_leads(`pending_review`) auf.
5. **Prüfen und Schreiben getrennt** — Der Prüf-Agent urteilt nur (Approve oder Reject im Modus „entscheiden“). Behebbare Befunde (`text`, `recherche`) bessert ein Lead-Agent mit einer vollständigen neuen Version nach (`save_lead_variables`), aber nur nach Zustimmung des Nutzers und nie im Modus „nur Urteil“; danach prüft ein neuer Prüf-Agent (siehe „Mit dem verify-agent“, Schritt 4). Keine Inline-Korrektur einzelner Felder.
6. **Audit-Trail** — Reject-Reasons werden via Logger persistiert (siehe `RejectLeadVariablesTool`).
