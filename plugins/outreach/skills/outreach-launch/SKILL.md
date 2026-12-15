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
Instantly, Hochfahren, Launch-Check, Antwortprüfung, Messung, Diagnose, A/B-Tests,
Antworten). Bei einem Widerspruch zu `outreach-copy` gilt `outreach-copy`; zwischen diesen
Referenzen und dieser SKILL.md gilt diese SKILL.md.

## Wer macht was

| Schritt | Wo | Skill / Werkzeug |
|---|---|---|
| Leads beschaffen (DealSupply zuerst, extern gezielt ergänzen), bereinigen, verifizieren, importieren | beim Kunden, Import in DealSupply | `datenbeschaffung`, `listen-qualitaet`, `import_leads` |
| Kampagne mit Sequenz, Variablen-Prompts, Qualifizierung und Research anlegen | DealSupply | `outreach-campaign`, `outreach-copy` |
| Qualifizieren, recherchieren, Variablen erzeugen | DealSupply | `outreach-pipeline` (`start_lead_run`) |
| Review und Freigabe | DealSupply | `outreach-verify` (`approve_lead_variables`, `reject_lead_variables`) |
| Übergabe an Instantly: Push (Verknüpfung, Variablen-Zuordnung, Sequenz-Übertragung, Lead-Push) oder CSV-Export | Push: DealSupply-Oberfläche, Reiter „Instantly" der Kampagne; CSV: Oberfläche oder MCP | Push: verfügbare Fachwerkzeuge nach Phase 2; CSV: `outreach-export` (Zweck `sending`) |
| Domains, Postfächer, DNS, Warm-up | beim Kunden (Domain-Anbieter, Zapmail, Instantly) | `references/technisches-setup.md` |
| Versand, Zeitplan, Limits, A/B-Varianten | Instantly | `references/launch-und-optimierung.md` |
| Antworten, Nachtelefonieren, Termine | Postfach, Telefon, CRM | `references/launch-und-optimierung.md` |
| Angeschriebene Leads ins CRM Close spiegeln (Stufe, Antwort, Briefing; Smart Views für die Caller) | DealSupply → Close-Org des Kunden; einrichten in der App unter Integrationen → Close | Stand per `get_close_status`, je Kampagne an/aus per `set_close_sync` (ab MCP 4.8.0) |
| Kontaktstatus zurück nach DealSupply (kontaktiert, geantwortet, gesperrt) | DealSupply | Kontaktstatus-Sync der Instantly-Integration, sonst `mark_leads_contacted` |

Instantly kann bei passendem Zugang über `outreach-instantly` gelesen werden. Für DealSupply-Übertragungen die Fachwerkzeuge verwenden. Bei fehlender Funktion über die App führen. Käufe und Abos entscheidet und bezahlt der Kunde. Alle folgenden Empfehlungen zur Versandkonfiguration sind Richtwerte, keine Zusage oder Aufforderung zur automatischen Änderung. Eine Pause nur empfehlen, nie ungefragt setzen.

## Regeln

1. **Setup vor Versand.** Kein echter Versand vor 14 Tagen Warm-up und einem Health Score über 90 %
   (am besten 98 bis 100 %), auch nicht „nur 20 Mails zum Testen". Nie die Hauptdomain für Cold Mailing.
2. **Mehr Volumen heißt mehr Postfächer, nie mehr Mails pro Postfach.** 30 Mails pro Inbox und Tag,
   immer. Langsam hochfahren über „Campaign slow ramp“ am Postfach (Start 2, jeden Tag 2 mehr, an
   Tag 15 bei 30); die Kampagne bekommt gleich Postfächer mal 30 (300 bei 10 Inboxen).
3. **Tracking aus.** Open- und Link-Tracking aus, keine Links in den Mails. Aus einer Öffnung keinen Anruf ableiten.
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
3. Wenn verfügbar `get_instantly_status` lesen. Bei offener Einrichtung, laufendem Job, fehlender Zuordnung oder unklarem Ziel zuerst stoppen. Eine Verknüpfung (`link_instantly_campaign`), die Variablenzuordnung (`get_instantly_variables`, `set_instantly_variable`) und Auto-Push (`set_instantly_auto_push`) nur über die vorhandenen Werkzeuge und auf konkreten Auftrag ändern. Vor Aktivierung die Versandwirkung erklären und bestätigen lassen. Mit `transfer_mails_to_instantly` zuerst Vorschau ohne Bestätigung zeigen. Erst nach ausdrücklichem Ja `confirm=true`. Bei Remote-Unterschieden den zweiten Vergleich zeigen, Überschreiben nur nach erneutem Ja zu genau diesen Änderungen. Mit `push_leads_to_instantly` gesonderte Vorschau einschließlich Empfängerzahl und ungeprüfter Adressen holen. Eine laufende Kampagne kann sofort senden. Nur nach eigenem Ja mit dem aktuellen Vorschau-Token bestätigen. `confirm_unchecked` nur mit expliziter Zustimmung dazu. Bei `selection_changed` neu vorlegen. Kein Wiederholen eines unklaren Pushes, erst Job und Status prüfen.

   Alternativ in der Oberfläche: Im Reiter „Instantly" der Kampagne die Instantly-Kampagne verknüpfen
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
     und wie viele nicht, je Grund mit dem, was zu tun ist. Bei vorhandenem `get_instantly_status` zuerst `last_push_outcome` und aktive Jobs prüfen, fehlende Angaben in der App nachsehen. Ein freigegebener Lead, dessen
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
Bei eingehenden Antworten `outreach-inbox` zuerst nur für die Übersicht nutzen. Keine telefonische Ansprache aus einem Öffnungssignal ableiten.

## Phase 4: Auswertung

Mit `outreach-analytics` nur vergleichbare Kohorten und tatsächliche Erstkontakte auswerten. Öffnungen sind kein Beleg für Interesse. Bei ernsthaften Zustellproblemen zuerst die Ursache klären.

## Phase 5: Eine Änderung empfehlen

`outreach-optimierung` empfiehlt einen passenden Versuch, ohne ihn selbst zu starten. Für Varianten die Entscheidung der App übernehmen, keine selbst erfundene Mindestgröße und keinen automatischen Gewinner setzen.

Tests sind eine Option für Erfahrene (standardmäßig aus): Varianten von Mail 1 gehören nur in den
Launch-Check, wenn der Nutzer beim Anlegen Tests gewählt hat. Getestet wird immer nur eine Variable,
nach dem Stand der App, möglichst in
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
