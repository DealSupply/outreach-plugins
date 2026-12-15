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
4. **Stopp vor Optimierung.** Beschwerdequote über 0,3 % oder Bounce Rate über 5 %: eine sofortige Pause empfehlen. Nie ungefragt pausieren.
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

## Phase 2: Startprüfung vor jeder Versandwirkung

Nicht erst nach der Übertragung prüfen. Diese Schranke gilt vor der ersten versandauslösenden Freigabe, einer Adressprüfung bei aktivem Auto-Push, dem Aktivieren der Automatik, dem Übertragen einer Sequenz an bestehende Empfänger und jedem manuellen Push. Die Prüfung löst keine dieser Aktionen aus.

1. Workspace und Zielkampagne zuordnen. `get_campaign_part(campaign_id, part="state")`, aktuelle Sequenz und Varianten lesen. Bei vorhandenem `instantly_status` das Werkzeug `get_instantly_status(campaign_id)` verwenden. Die Daten unter `instantly` sind der gespeicherte Stand. Für Verknüpfung und Mapping das Merkmal `instantly_link`, für Mailtransfer, Auto-Push und Lead-Push `instantly_transfer` aus `ping.features` und das jeweils verfügbare Werkzeug prüfen. Bei unklarer Verbindung, aktivem Job, offener Einrichtung oder unklarem Versandstatus stoppen. Ohne Werkzeug den Stand in der App klären. Eine scheinbar fehlende Verbindung nie durch einen direkten API-Schreibaufruf umgehen.
2. **Stichprobe vor Übertragung:** Die ersten 40 Einstiege der aktuellen Fassung im Prüfmodus ansehen. Bei weniger Empfängern alle prüfen und kleine Basis nennen. Die zehn regulären Reviewfälle sind kein Ersatz. Bei mehr als acht Mängeln unter 40 oder einem systematischen Fehler den Start zurückstellen und eine Korrektur empfehlen. Fehlerhafte Einzelmails ausschließen. Keine Freigabe, Ablehnung oder Neugenerierung zur Probe. Schon erledigte Prüfungen nur für identische Auswahl, unveränderten Text und gleiches Ziel übernehmen.
3. Postfächer, Absender, Signatur, Zustellbarkeit, Sperren, Zeitplan und Limits nach `references/launch-und-optimierung.md` prüfen. Fehlende Zuordnungen erst **nach** der Sequenzübertragung prüfen, wenn die Zielsequenz vorher noch nicht existiert. Bei einer bereits aktiven Zielkampagne Änderungen an der Sequenz vorab auf Folgen für vorhandene Empfänger prüfen. Vor einem Lead-Push müssen alle Pflichtfelder zugeordnet sein. Ohne Beleg keine Startfreigabe empfehlen.
4. `list_leads` mit `campaign_status="approved", fit_level="", research_status="", contact_status="all"` und den wartenden Gesamtbestand prüfen. Bei eingeschalteter Automatik kann die nächste Freigabe oder Adressprüfung **alle wartenden Freigaben** übertragen, nicht nur den aktuellen Lead. Ohne Zustimmung zum vollständigen Umfang nichts auslösen. Eine in Instantly laufende Kampagne kann direkt senden. Die normale Prüfung endet hier mit einem Befund.

## Phase 3: Gesondert beauftragte Übergabe

Jede Aktion benötigt ein eindeutiges Ziel und die jeweils passende Zustimmung. Nie alle Schritte als Folge einer reinen Prüfung abarbeiten. Vor einem weiteren Schritt geänderte Auswahl, laufende Jobs oder neue Warnungen erneut prüfen. Bei fehlender Fähigkeit den entsprechenden Schritt im Reiter Versand zeigen. Keine Schreibabkürzung über `instantly_read` oder den externen Schreibweg.

- **Verknüpfung** (`instantly_link`): Ziel aus `list_instantly_campaigns` wählen. `link_instantly_campaign(campaign_id, instantly_campaign_id)` ohne Bestätigung vorlegen. Beide Kampagnen und `effects` zeigen: Der Abgleich startet, bei zwei Personen je Firma wird der Firmenstopp bei Antwort sofort in Instantly aktiviert. Nur nach Ja hierzu mit `confirm=true` wiederholen. Keine fremde Verknüpfung lösen. Den Abgleich vor der Übertragung prüfen.
- **Sequenz** (`instantly_transfer`): Nach der Startprüfung `transfer_mails_to_instantly` zunächst ohne Bestätigung. Empfängerwirkung und aktuelle Änderungen zeigen. Erst nach Ja `confirm=true`. Eine weitere Vorschau mit fremden oder geänderten Texten ist kein Erfolg. Unterschiede einzeln vorlegen und erst nach neuer Zustimmung mit `confirm=true, confirm_overwrite=true` fortfahren. Keine automatischen Leads anschließen.
- **Zuordnung** (`instantly_link`): `get_instantly_variables` lesen. Vorschläge sind keine bestätigte Zuordnung. Für konkrete Änderungen erst die Quelle zeigen und bestätigen lassen. `set_instantly_variable` pro Schlüssel mit genau einem passenden Wert ausführen, anschließend Pflichtplatzhalter, fehlende Werte und Beispielmail erneut prüfen.
- **Auto-Push** (`instantly_transfer`): Einstellungen zuerst lesen. Zum Einschalten aus ausgeschaltetem Zustand `set_instantly_auto_push(campaign_id, enabled=true)` ohne Bestätigung. Nur bei `status=preview` die Zahlen `leads_waiting`, `unchecked_addresses`, den Filter und `blocked_by` zeigen. Bei unklarem Umfang oder Sperre stoppen. Die Aktivierung überträgt noch nichts, aber die nächste Freigabe oder Adressprüfung löst eine automatische Übergabe aller wartenden geeigneten Leads ohne weitere Einzelrückfrage aus. Erst nach Zustimmung zu genau diesem Umfang und den künftigen Übertragungen unverändert mit `confirm=true` wiederholen. `enabled=false` und `only_deliverable` speichern sofort, deshalb nur nach vorherigem ausdrücklichem Auftrag. Filteränderung getrennt vornehmen und Umfang neu lesen. `only_deliverable=true` hält ungeprüfte und unsichere Adressen bei manueller und automatischer Übertragung zurück, nicht beim CSV-Export.
- **Leads** (`instantly_transfer`): `push_leads_to_instantly(campaign_id)` zunächst ohne Bestätigung. `leads` ist eine Obergrenze. Erste und erneute Kontakte, ungeprüfte Adressen, Filter und laufende Jobs zeigen. Bei null oder laufender Übertragung stoppen. Erst nach Zustimmung mit `confirm=true` und unverändertem `token` bestätigen. Bei ungeprüften Adressen nur nach ausdrücklichem Ja speziell dazu `confirm_unchecked=true`. Bei `selection_changed` erneut vorlegen. `job_ids` über `get_job_status` prüfen, danach `instantly.last_push_outcome`. Keine blinde Wiederholung. `exported_to_instantly` ist kein Versandbeleg.
- **Ohne Integration:** `outreach-export` mit Zweck `sending` und `scope="approved_new"` anbieten. `mark_exported=true` nur auf gesonderten Wunsch, kein automatischer Upload. Ohne Integration bleiben Ziel, Zuordnung und Start beim Nutzer. Eine von der Recherche gefundene Adresse ist kein Zustellnachweis. Kosten einer Adressprüfung vorher anbieten.

Bei Antworten mit `outreach-inbox` zuerst nur die Übersicht zeigen. Keine telefonische Ansprache aus einem Öffnungssignal ableiten.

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
sagt das unter `notes` (`instantly_needs_transfer`), das dem Nutzer weitergeben. Für Anhängen und Entfernen mit `sequence_edit` die gezielten Werkzeuge in `outreach-campaign` nutzen. Eine geänderte Reihenfolge kann die Zuordnung der bisherigen Schrittzahlen verändern. Nur bei fehlendem Einzelweg einen vollständigen Umbau separat abstimmen.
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
