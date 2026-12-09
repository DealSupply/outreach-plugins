---
name: outreach-launch
description: 'Use when user says "Kampagne launchen", "Kampagne live schalten", "Versand vorbereiten", "Domains einrichten", "Postfächer einrichten", "Zapmail", "SPF DKIM DMARC", "Warm-up", "Warmup", "Instantly einrichten", "Cloudflare Domain", "Health Score", "Campaign slow ramp", "Tracking", "Sendelimit", "Versandvolumen", "Kampagne hochfahren", "Antwortquote verbessern", "Reply Rate verbessern", "Bounce Rate zu hoch", "Mails landen im Spam", "Kampagne auswerten", "Kampagne optimieren", "A/B-Test", "Nachtelefonieren", or asks what happens after the export from DealSupply. Versand-Vorbereitung und Launch außerhalb von DealSupply: Domains, Postfächer, Warm-up, Instantly-Setup, Hochfahren, KPI-Auswertung, Stopp-Schwellen, Optimierung und wann Copy, Offer oder Liste geändert werden.'
---

# Outreach Launch — vom Export zur laufenden Kampagne

> **Live-Ansicht (Claude Code mit Plugin `outreach`):** Ergebnisse von `list_leads`, `import_leads`/`get_job_status` und Lead-Runs erscheinen dort als Karte bzw. im Band über dem Prompt. Dann die Liste **nicht noch einmal als Tabelle** wiederholen – nur kurz zusammenfassen, was der Nutzer wissen oder entscheiden muss. In anderen Umgebungen (Claude-Chat, ChatGPT, Codex) wie gewohnt als kurze Liste ausgeben.

> **Workspace:** Es gilt die Workspace-Regel aus dem Skill `outreach`: Workspace kennen, `workspace` nur bei Aufrufen ohne Objekt-ID mitgeben, vor jedem Schreiben oder Lauf den Workspace nennen.
>
> **Fehler und Wünsche:** Es gilt die Melde-Regel aus dem Skill `outreach`: Nach einem Fehler, den du nicht selbst lösen kannst, fragen, ob du ihn an DealSupply melden sollst, und erst nach einem Ja `report_feedback` mit `attach_last_failure=true` aufrufen. Einen Wunsch, den DealSupply nicht kann, als Wunsch melden anbieten.

DealSupply versendet keine Mails. Es qualifiziert, recherchiert, erzeugt die AI-Variablen und übergibt
die freigegebenen Leads per CSV-Export oder Push an Instantly. Domains, Postfächer, Warm-up,
Versand, Antworten und Telefonate laufen beim Kunden in Instantly (oder einem vergleichbaren
Versandtool). Dieser Skill führt durch genau diesen Teil und sagt, wann die Arbeit zurück in
DealSupply gehört.

Ausführliche Lehre: `references/technisches-setup.md` (Domains, Zapmail, DNS, Postfächer,
Warm-up, Versand-Einstellungen, Kosten) und `references/launch-und-optimierung.md` (Einrichten in
Instantly, Hochfahren, Launch-Check, Nachtelefonieren, KPIs, Stopp-Schwellen, Diagnose, A/B-Tests,
Antworten). Bei einem Widerspruch zu `outreach-copy` gilt `outreach-copy`; zwischen diesen
Referenzen und dieser SKILL.md gilt diese SKILL.md.

## Wer macht was

| Schritt | Wo | Skill / Werkzeug |
|---|---|---|
| Leads beschaffen (eigenes Apify-/Outscraper-Konto), bereinigen, verifizieren, importieren | beim Kunden, Import in DealSupply | `datenbeschaffung`, `listen-qualitaet`, `import_leads` |
| Kampagne mit Sequenz, Variablen-Prompts, Qualifizierung und Research anlegen | DealSupply | `outreach-campaign` (ab MCP 4.61.0 über die Einrichtung der App, sonst Blueprint mit `outreach-copy`) |
| Qualifizieren, recherchieren, Variablen erzeugen | DealSupply | `outreach-pipeline` (`start_lead_run`) |
| Review und Freigabe | DealSupply | `outreach-verify` (`approve_lead_variables`, `reject_lead_variables`) |
| Übergabe an Instantly: Push (Verknüpfung, Variablen-Zuordnung, Sequenz-Übertragung, Lead-Push) oder CSV-Export | Push: DealSupply-Oberfläche, Reiter „Instantly" der Kampagne; CSV: Oberfläche oder MCP | Push: kein MCP-Tool; CSV: `outreach-export` (Zweck `sending`) |
| Domains, Postfächer, DNS, Warm-up | beim Kunden (Domain-Anbieter, Zapmail, Instantly) | `references/technisches-setup.md` |
| Versand, Zeitplan, Limits, A/B-Varianten | Instantly | `references/launch-und-optimierung.md` |
| Antworten, Nachtelefonieren, Termine | Postfach, Telefon, CRM | `references/launch-und-optimierung.md` |
| Angeschriebene Leads ins CRM Close spiegeln (Stufe, Antwort, Briefing; Smart Views für die Caller) | DealSupply → Close-Org des Kunden; einrichten in der App unter Integrationen → Close | Stand per `get_close_status`, je Kampagne an/aus per `set_close_sync` (ab MCP 4.8.0) |
| Kontaktstatus zurück nach DealSupply (kontaktiert, geantwortet, gesperrt) | DealSupply | Kontaktstatus-Sync der Instantly-Integration, sonst `mark_leads_contacted` |

Der Agent kann weder Instantly noch Zapmail noch einen Domain-Anbieter bedienen. Er erklärt die
Schritte, prüft Angaben des Nutzers gegen die Checklisten und erledigt die DealSupply-Seite per MCP.
Käufe und Abos (Domains, Zapmail, Instantly) entscheidet und bezahlt der Kunde.

## Regeln

1. **Setup vor Versand.** Kein echter Versand vor 14 Tagen Warm-up und einem Health Score über 90 %
   (am besten 98 bis 100 %), auch nicht „nur 20 Mails zum Testen". Nie die Hauptdomain für Cold Mailing.
2. **Mehr Volumen heißt mehr Postfächer, nie mehr Mails pro Postfach.** 30 Mails pro Inbox und Tag,
   immer. Langsam hochfahren über „Campaign slow ramp“ am Postfach (Start 2, jeden Tag 2 mehr, an
   Tag 15 bei 30); die Kampagne bekommt gleich Postfächer mal 30 (300 bei 10 Inboxen).
3. **Tracking aus.** Open- und Link-Tracking aus, keine Links in den Mails. Einschalten nur, wer
   Öffnungen nutzt, um in den ersten Minuten anzurufen (selbst oder mit Cold-Calling-Team).
4. **Stopp vor Optimierung.** Beschwerdequote über 0,3 % oder Bounce Rate über 5 %: Versand
   anhalten, nicht weiterlaufen lassen.
5. **Sperren gelten im ganzen Workspace und dauerhaft.** Abmeldungen und Beschwerden werden in
   DealSupply zu `do_not_contact`; einen Lead nur aus der Kampagne zu nehmen reicht nicht. `do_not_contact` nie
   zurücksetzen.
6. **Nichts behaupten, was nicht passiert ist.** Weder Versand noch Zustellung noch Antworten aus
   DealSupply ableiten, solange der Nutzer oder der Kontaktstatus es nicht belegt.

## Phase 1: Setup (parallel zur Arbeit in DealSupply)

`references/technisches-setup.md` durchgehen: 5 Sekundärdomains beim Domain-Anbieter (oder
Cloudflare), mit Zapmail verbunden, 10 Postfächer bei Google oder Microsoft mit echtem Namen und
Profilbild, SPF/DKIM/DMARC (DMARC mit `p=none` und Reporting-Adresse), Export nach Instantly,
Warm-up für alle Postfächer (Flamme grün), Daily campaign limit 30 und Campaign slow ramp,
Versand-Einstellungen. Während der 14 Tage Warm-up
entstehen Liste und Kampagne in DealSupply. Am Ende die Checkliste „Setup fertig?" mit dem Nutzer
abhaken.

## Phase 2: Übergabe aus DealSupply

1. `list_campaigns` und `export_campaign_blueprint(campaign_id)`: Stimmt die Kampagne, sind Sequenz
   und Variablen nach `outreach-copy` geprüft? Ab MCP 4.27.0 zeigt
   `get_campaign_part(campaign_id, part="state")`, ob die Mails schon in Instantly stehen
   (`mails_in_instantly`) und ob Instantly einen älteren Text hält als DealSupply
   (`instantly_outdated`: dann fehlt noch die Übertragung der Änderungen).
2. Freigegebene Leads prüfen: `list_leads` mit `campaign_status="approved"`. Fehlt der Review noch,
   zuerst `outreach-verify`. Ab MCP 4.32.0 nennt `list_lead_views(place="review", campaign_id,
   with_counts=true)` die Zahlen der Review-Reiter der App in einem Aufruf (offen, freigegeben,
   exportiert, abgelehnt), ohne die Leads zu laden.
3. Übergabe in der Oberfläche: Im Reiter „Instantly" der Kampagne die Instantly-Kampagne verknüpfen
   oder anlegen, die Sequenz übertragen, die Variablen-Zuordnung vervollständigen (ungemappte
   Pflicht-Platzhalter blockieren den Push), die Vorschau mit einem freigegebenen Lead ansehen,
   dann die Leads pushen. Auto-Push überträgt Freigaben sofort, aus der Oberfläche wie über den MCP
   (`approve_lead_variables`); ohne Auto-Push das offene Delta (Pipeline-Streifen „Ausstehend") per
   Push-Button übertragen.
   Ohne Integration: CSV-Export der Kampagne (`outreach-export`, Zweck `sending`, `scope="approved_new"`,
   `mark_exported=true`) in Instantly hochladen und die Variablen dort zuordnen.
   Export und Push nehmen nie Leads ohne Versandadresse mit (ab MCP 4.0.0).
   **Ungeprüfte Adressen (DealSupply ab v4.22.0, MCP 4.40.0):** Eine Adresse, die nie geprüft wurde, kann
   unzustellbar sein, und viele Rückläufer schaden dem Ruf der Absender-Domain. Deshalb vor der ersten
   Übertragung einer Kampagne mit dem Nutzer klären:
   - Beim Übertragen von Hand fragt die App nach, wenn Versandadressen ungeprüft sind. Der E-Mail-Check
     steht im Reiter „Versand“ der Kampagne („Jetzt prüfen“, die App nennt dort die Credits, die er kostet)
     und als Power-up im Lauf (`list_power_ups`). Nicht jedes Konto hat ihn; fehlt er, die Prüfung in
     Instantly einschalten.
   - Die Einstellung „Nur zustellbare Adressen“ im selben Reiter (je Kampagne, nur in der App schaltbar):
     Ist sie an, gehen nur Leads mit dem Prüfergebnis „zustellbar“ an Instantly, von Hand wie automatisch.
     Ungeprüfte und unsichere Adressen bleiben freigegeben in der App, bis eine Prüfung sie als zustellbar
     bestätigt.
     Der CSV-Export bleibt davon unberührt.
   - Mit Auto-Push fragt niemand nach: Freigaben werden gesammelt und kurz darauf übertragen. Über den MCP nennt
     `approve_lead_variables` dann `instantly.unchecked_addresses` und `instantly.only_deliverable`
     (`outreach-verify`); eine Zahl über 0 dem Nutzer vor weiteren Freigaben sagen.
   - Nach einer Übertragung zeigt die App im Reiter „Versand“, wie viele Leads in Instantly angekommen sind
     und wie viele nicht, je Grund mit dem, was zu tun ist. Über den MCP gibt es diese Zahlen nicht: Fragt
     der Nutzer, warum Leads in Instantly fehlen, dorthin verweisen. Ein freigegebener Lead, dessen
     Kontaktstatus noch `not_contacted` ist, ist nicht angekommen oder wartet noch.
   Adressen, die erst die Recherche gefunden hat (Leads ohne E-Mail importiert), sind nicht
   verifiziert: vor dem Versand die Verifizierung in Instantly einschalten oder die Adressen
   nachprüfen (`listen-qualitaet`, Schritt 3).
4. Übertragene Leads tragen danach den Kontaktstatus `exported_to_instantly` (prüfbar mit
   `search_leads(contact_status="exported_to_instantly")`).

## Phase 3: Launch

Kampagne in Instantly einrichten, Launch-Check und Hochfahren nach
`references/launch-und-optimierung.md`. Kern des Launch-Checks ist die Stichprobe der ersten
40 AI-Opener: Fallen mehr als 8 durch, nicht starten, sondern in DealSupply nachschärfen (Ablehnung mit
`reject_lead_variables` plus `set_lead_email_feedback`, Prompt über `outreach-campaign`).
Ab Tag 1 nachtelefonieren.

## Phase 4: Auswerten (wöchentlich, ab Woche 4)

30 Minuten pro Woche mit den Instantly-Zahlen gegen die KPI-Benchmarks. Diagnose immer in der Kette
Beschwerden und Bounces → Open Rate → Reply Rate → Termine. Einzelne Tage nicht bewerten.

Richtwerte (Stand 17.11.2026, Tabelle in `references/launch-und-optimierung.md`): Antwortrate ab 5 % gut,
Ziel 10 bis 20 %, hängt stark vom Angebot ab. Positive Antworten mindestens 10 % der Antworten, Ziel 20 bis
30 %. Die Öffnungsrate ist keine gute Kennzahl mehr; wenn gemessen, über 50 %, Ziel 80 bis 90 %. Die
Grenzen zum Handeln stehen in der Tabelle unten.

## Phase 5: Optimieren — was ändern?

| Befund | Was ändern | Wo |
|---|---|---|
| Beschwerdequote über 0,3 % | Versand stoppen, Betreff und Zielgruppe prüfen | Instantly, dann `outreach-copy` bzw. `datenbeschaffung` |
| Bounce Rate über 5 % | Versand stoppen, Liste bereinigen und neu verifizieren | `listen-qualitaet`; Bounces landen per Sync als `do_not_contact` |
| Open Rate unter 40 % (nur messbar, wenn Tracking bewusst an ist) | erst Domain-Reputation und Warm-up, dann Betreffzeilen | `references/technisches-setup.md`, `outreach-copy` |
| Reply Rate unter 0,5 % nach 200+ Mails je Variante | **Offer** neu (andere Karte, nicht andere Formulierung) | `outreach-copy` (Marketing-Offer), dann `outreach-campaign` |
| Reply Rate unter 1 %, Mail lang oder generisch | **Copy**: kürzen, `intro`-Prompt schärfen | `outreach-copy`, `outreach-campaign` |
| viele negative Antworten | **Liste**: Zielgruppe falsch, ICP schärfen | `datenbeschaffung` (ICP), Qualifizierung in `outreach-campaign` |
| Antworten, aber keine Termine | nachtelefonieren, nicht die Mail ändern | `references/launch-und-optimierung.md` |

Tests sind eine Option für Erfahrene (standardmäßig aus): Varianten von Mail 1 gehören nur in den
Launch-Check, wenn der Nutzer beim Anlegen Tests gewählt hat. Getestet wird immer nur eine Variable,
mindestens 100 (besser 200) Mails je Variante und 7 Tage, in
der Reihenfolge Offer → Betreff → Opener-Angle → CTA → FUP-Timing. Einen einzelnen Variablen-Prompt
(etwa `intro`) ändert `update_ai_variable`. Betreff, Text oder Wartezeit einer einzelnen Mail ändert
ab MCP 4.27.0 `update_campaign_mail` (Ablauf in `outreach-campaign`, „Gezielt ändern“): Das ist bei
einer laufenden Kampagne der richtige Weg, weil die anderen Mails und alle Varianten samt ihrem Stand
in Instantly bleiben. Das Werkzeug schickt nichts an Instantly: Dort gilt der alte Text, bis der
Nutzer die Änderungen in der App überträgt (Reiter Versand, „Änderungen übertragen“); die Antwort
sagt das unter `notes` (`instantly_needs_transfer`), das dem Nutzer weitergeben. Mails anhängen oder
entfernen und der Umbau der Sequenz laufen über `export_campaign_blueprint` → `edit_campaign`
(Vollersatz der Schritte); stehen die Mails schon in Instantly, fragt der Server ab MCP 4.26.0
eigens nach (`confirm_pushed_sequence_change`), weil die Zahlen in Instantly danach an der falschen
Mail hängen. Auf Servern vor 4.27.0 geht eine einzelne Mail nur über den Vollersatz oder in der App.
Erzeugte Werte bleiben auf jedem Weg stehen; sie stammen aber aus dem alten Prompt, und sie neu zu
generieren kostet erneut, deshalb das vorher ausdrücklich bestätigen lassen. Eine neue
Sequenz-Übertragung ersetzt die Sequenz in Instantly samt dort angelegter Varianten.

## Phase 6: Rückmeldung nach DealSupply

- Mit Instantly-Integration übernimmt der Kontaktstatus-Sync (alle 15 Minuten für Kampagnen mit neuen
  Antworten, Opportunities, Bounces oder Abmeldungen, einmal täglich der volle Abgleich, oder sofort
  über „Jetzt abgleichen") kontaktierte Leads, Antworten (`replied`), Interessierte (`opportunity`) sowie Bounces und
  Abmeldungen (`do_not_contact`) aus dem ganzen Workspace.
- Ohne Integration oder für Abmeldungen per Antwort, Telefon oder Brief:
  `mark_leads_contacted(emails=[…], status="do_not_contact" | "contacted" | "replied" | "opportunity")`,
  im Workspace der Kampagne (`workspace=<uuid>` außerhalb des Standards). Leads ohne E-Mail (ab MCP
  4.0.0) nur über `lead_ids`. Ab MCP 4.32.0 nimmt das Werkzeug statt Adressen oder IDs auch die Leads
  eines Filters oder einer Ansicht der Lead-Datenbank (`filter`, `view_id`; `outreach-lists`, „Filter
  und Ansichten“): vorher mit `count_leads` zählen und die Zahl nennen, mehr als 1000 Treffer und ein
  Filter ohne Bedingung werden abgelehnt. Status werden nie
  herabgestuft; ein Zurücksetzen auf `not_contacted` nur auf ausdrücklichen
  Wunsch und nie für gesperrte Leads.
- Neue Ansprache versendeter Leads ohne Reaktion (etwa über eine neue Domain): In DealSupply fragt der
  KI-Lauf beim Start, ob sie neu bearbeitet werden sollen. Per MCP entweder direkt
  `start_lead_run(reset_contacted=true)` (vorher `quote_lead_run(reset_contacted=true)` für den Preis)
  oder erst `mark_leads_contacted(status="not_contacted", confirm_reset=true)`, dann `start_lead_run`;
  beides nur nach ausdrücklicher Zustimmung des Nutzers. Der Server setzt auf beiden Wegen nur
  kontaktierte Leads ohne Reaktion und mit beendeter Instantly-Sequenz zurück; `mark_leads_contacted`
  meldet den Rest in `reset_blocked`. Neu generierte Mails brauchen eine neue Freigabe und gehen
  nur in eine andere Instantly-Kampagne als die bisherige; liegt der Lead noch in der verknüpften,
  hält DealSupply ihn zurück.
- Hochgeladene, noch nicht angeschriebene Leads in eine andere Kampagne holen (etwa eine Sie-Fassung):
  erst in Instantly löschen, dann `mark_leads_contacted(status="not_contacted", confirm_reset=true)`.
  Ab MCP 4.23.0 (`ping`) setzt der Aufruf sie nicht selbst zurück, sondern startet einen Job und nennt
  ihn in `release_job.job_id`. Der Job prüft bei Instantly, ob der Lead dort fehlt und ob seine
  Kampagne ihm eine Mail geschickt hat; Instantly erlaubt dafür nur 20 Abfragen pro Minute, große
  Mengen dauern Minuten. Mit `get_job_status` abwarten (etwa jede Minute, nicht schneller) und das
  Ergebnis aus `execution.progress_message` dem Nutzer sagen. Die Recherche bleibt, der Lead darf
  wieder in dieselbe Instantly-Kampagne. Gründe im Ergebnis: `exported` liegt noch in Instantly,
  dort löschen und erneut aufrufen; `exported_sent` hat schon eine Mail bekommen, bleibt gesperrt,
  nicht wiederholen; `exported_unverified` ließ sich nicht bestätigen (anderer Workspace verbunden,
  Schlüssel ohne Leserecht für Mails), dem Nutzer sagen, nicht wiederholen; `instantly_unavailable`
  Instantly hat nicht geantwortet, in ein paar Minuten erneut aufrufen. Ältere Server melden
  `reset_blocked.exported` und setzen nicht zurück.
  Ab MCP 4.36.0 gibt der Job Leads aus älteren Übertragungen nur gemeinsam frei: Führt deren
  Instantly-Kampagne eine Adresse oder hat sie eine angeschrieben, die zu keinem Lead des Kontos gehört
  (etwa von Hand hochgeladen oder seither geändert), bleiben alle diese Leads der Kampagne gesperrt. Das Ergebnis nennt sie in einem
  eigenen Satz und zählt die unbekannten Adressen: dem Nutzer so weitergeben und nicht wiederholen,
  bevor er die fremden Adressen in Instantly geklärt hat. Einzeln lassen sich solche Leads auch in der
  App nicht zurücksetzen.
- Die nächste Liste entsteht, während die Kampagne läuft (`datenbeschaffung`); der Bestandsabgleich
  dort berücksichtigt den Kontaktstatus.

## Verwandt

- `outreach-copy` — Copy-Regeln, Betreffzeilen, Offer; gilt bei Widersprüchen.
- `outreach-campaign`, `outreach-pipeline`, `outreach-verify` — die DealSupply-Seite bis zur Freigabe.
- `datenbeschaffung` und `listen-qualitaet` — Liste, ICP, Verifizierung, Sperren.
