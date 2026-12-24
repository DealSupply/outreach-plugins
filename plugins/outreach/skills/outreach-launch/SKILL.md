---
name: outreach-launch
description: 'Use when user says "Kampagne launchen", "Kampagne live schalten", "Versand vorbereiten", "Domains einrichten", "Postfächer einrichten", "SPF DKIM DMARC", "Warm-up", "Instantly einrichten", "Instantly verknüpfen", "Leads nach Instantly übertragen", "Mails nach Instantly übertragen", "Auto-Push", "Instantly-Kampagne anlegen", "Sendelimit", "Kampagne hochfahren", "Antwortquote verbessern", "Bounce Rate zu hoch", "Mails landen im Spam", "Kampagne auswerten", "Kampagne optimieren", "Nachtelefonieren", or asks what happens after the export from DealSupply. Versand-Vorbereitung und Launch: Domains, Postfächer, Warm-up, Instantly-Setup, Hochfahren, KPI-Auswertung, Stopp-Schwellen und Optimierung. Die Übergabe an Instantly (verknüpfen oder anlegen, Variablen zuordnen, Mails und Leads übertragen, Auto-Push, Zahlen) läuft über die Werkzeuge der Kampagne, wenn ping.features sie nennt, sonst in der App oder per CSV.'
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
| Kampagne mit Sequenz, Variablen-Prompts, Qualifizierung und Research anlegen | DealSupply | `outreach-campaign` nach der Einrichtungsweiche, `outreach-copy` für den Blueprint |
| Qualifizieren, recherchieren, Variablen erzeugen | DealSupply | `outreach-pipeline` (`start_lead_run`) |
| Review und Freigabe | DealSupply | `outreach-verify` (`approve_lead_variables`, `reject_lead_variables`) |
| Übergabe an Instantly: Push (Verknüpfung, Variablen-Zuordnung, Sequenz-Übertragung, Lead-Push) oder CSV-Export | Push: Werkzeuge der Kampagne, sonst Reiter „Versand“ der Kampagne in der App; CSV: Oberfläche oder MCP | Push: Phase 2 unten (`get_instantly_status`, `link_instantly_campaign` oder `create_instantly_campaign`, `set_instantly_variable`, `transfer_mails_to_instantly`, `push_leads_to_instantly`), je nur, wenn `ping.features` den Namen nennt; CSV: `outreach-export` (Zweck `sending`) |
| Domains, Postfächer, DNS, Warm-up | beim Kunden (Domain-Anbieter, Zapmail, Instantly) | `references/technisches-setup.md` |
| Versand, Zeitplan, Limits, A/B-Varianten | Instantly | `references/launch-und-optimierung.md` |
| Antworten, Nachtelefonieren, Termine | Postfach, Telefon, CRM | `references/launch-und-optimierung.md` |
| Angeschriebene Leads ins CRM Close spiegeln (Stufe, Antwort, Briefing; Smart Views für die Caller) | DealSupply → Close-Org des Kunden; einrichten in der App unter Integrationen → Close | Stand per `get_close_status`, je Kampagne an/aus per `set_close_sync` (ab MCP 4.8.0; vor dem Einschalten fragen, ob schon versendete Leads mitgehen oder nur Outreach ab jetzt, `transfer_backlog=false`). Es wirkt sofort und ohne Vorschau, ohne eigene Einstellung ist der Schalter an. Zu `transfer_backlog=false` dazusagen: Wird ein Lead später nur noch gesperrt (Abmeldung, Rückläufer, von Hand), erfährt Close davon nichts, auch wenn er dort schon steht. Jeder solche Aufruf setzt den Beginn neu auf jetzt. Was sonst in Close steht, liest `close_read` |
| Kontaktstatus zurück nach DealSupply (kontaktiert, geantwortet, gesperrt) | DealSupply | Kontaktstatus-Sync der Instantly-Integration (sofort: `sync_instantly`), sonst `mark_leads_contacted` |

Der Agent bedient weder Zapmail noch einen Domain-Anbieter, und in Instantly nur, was über DealSupply geht:
die Übergabe einer Kampagne über ihre eigenen Werkzeuge (Phase 2) und, mit eingeschaltetem Zugang, den
Tunnel für alles andere, etwa Postfächer oder Zahlen: lesen mit `instantly_read` bzw. `close_read` ohne
Rückfrage, schreiben nur nach Regel 9 (`prepare_external_write` → Vorschau zeigen → Ja →
`confirm_external_write`). Aufrufe des Tunnels nie parallel, auch nicht Instantly neben Close: Es läuft immer nur
einer, der zweite bekommt `rate_limited`. Er erklärt die Schritte, prüft Angaben des Nutzers gegen die Checklisten und erledigt die DealSupply-Seite per MCP.
Käufe und Abos (Domains, Zapmail, Instantly) entscheidet und bezahlt der Kunde.

## Regeln

1. **Setup vor Versand.** Kein echter Versand vor 14 Tagen Warm-up und einem Health Score über 90 %
   (am besten 98 bis 100 %), auch nicht „nur 20 Mails zum Testen". Nie die Hauptdomain für Cold Mailing.
2. **Mehr Volumen heißt mehr Postfächer, nie mehr Mails pro Postfach.** 30 Mails pro Inbox und Tag,
   immer. Langsam hochfahren über „Campaign slow ramp“ am Postfach (Start 2, jeden Tag 2 mehr, an
   Tag 15 bei 30); die Kampagne bekommt gleich Postfächer mal 30 (300 bei 10 Inboxen).
3. **Tracking aus.** Open- und Link-Tracking aus, keine Links in den Mails. Aus einer Öffnung keinen Anruf ableiten.
4. **Stopp vor Optimierung.** Beschwerdequote über 0,3 % oder Bounce Rate über 5 %: eine sofortige Pause empfehlen. Nie ungefragt pausieren.
5. **Sperren gelten im ganzen Workspace und dauerhaft, aber nur in DealSupply.** Abmeldungen und Rückläufer macht der
   Abgleich mit Instantly in DealSupply zu `do_not_contact`, Beschwerden trägst du auf Ansage des Nutzers selbst ein; einen Lead nur aus der Kampagne zu nehmen reicht nicht. `do_not_contact` nie
   zurücksetzen. **Eine laufende Sequenz in Instantly stoppt der Status nicht:** Den Kontakt zuerst dort stoppen oder
   entfernen, dann hier sperren (Phase 6).
   Die Sperre gilt für genau diesen Lead und seine zweite Person. Weitere Leads derselben Firma einzeln sperren, sonst
   werden sie weiter angeschrieben.
6. **Nichts behaupten, was nicht passiert ist.** Weder Versand noch Zustellung noch Antworten aus
   DealSupply ableiten, solange der Nutzer oder der Kontaktstatus es nicht belegt.
7. **Was nach Instantly geht, nur nach Vorschau und Ja.** Die Werkzeuge mit einem Bestätigungsschritt
   (verknüpfen, anlegen, Mails oder Leads übertragen, Auto-Push einschalten) antworten ohne `confirm` mit
   einer Vorschau. Sie zeigen, auf das Ja zu genau dieser Vorschau warten, dann mit `confirm=true`. Eigene
   Rückfragen (`confirm_overwrite`, `confirm_unchecked`) nie zusammen mit dem ersten Ja beantworten. Bei sofort gespeicherten Änderungen wie Zuordnung, Filter oder Abschalten der Automatik vorher die Änderung und Folgen im Chat zeigen und das eigene Ja abwarten.
8. **Leads und Mails einer verknüpften Instantly-Kampagne nie über den Tunnel.** `prepare_external_write`
   mit Leads (`POST /leads` mit `campaign`, `POST /leads/add`, `POST /leads/move` mit `to_campaign_id`) oder
   der Sequenz (`PATCH /campaigns/{id}` mit `sequences`) einer verknüpften Kampagne lehnt der Server ab
   MCP 4.70.0 mit `use_campaign_tool` ab und nennt das Werkzeug: `push_leads_to_instantly` bzw.
   `transfer_mails_to_instantly`. Auch auf älteren Servern so halten; sonst führt die App einen falschen
   Stand. Einstellungen der Instantly-Kampagne und Kampagnen ohne Verknüpfung bleiben im Tunnel offen.
9. **Schreiben über den Tunnel nur mit Vorschau und Ja.** Was in Instantly oder Close etwas anlegt, ändert,
   löscht, sendet oder kostet (und kein eigenes Werkzeug der Kampagne hat), geht in drei Schritten:
   1. `prepare_external_write(provider, method, path, query?, body?)` (`provider` `instantly` oder `close`)
      sendet nichts und antwortet mit dem genauen Aufruf, dem verbundenen Konto, den Warnhinweisen
      (`costs_money`, `irreversible`, `sends_messages`, `exposes_data`, `running_campaign`,
      `replaces_values` …) und einer `confirmation_id` (15 Minuten gültig). Vor einem `PATCH` oder `PUT` den
      Stand mit `instantly_read` bzw. `close_read` lesen: Listen und Objekte werden oft als Ganzes ersetzt.
   2. Dem Nutzer Konto, Methode, Adresse, Query, Body und jeden Warnhinweis so zeigen, wie sie kommen, und auf
      sein ausdrückliches Ja zu genau diesem Aufruf warten. Eine leere Liste der Warnhinweise ist keine Entwarnung.
      Der Start einer Instantly-Kampagne (`POST /campaigns/{id}/activate`) ist auch bei einer verknüpften möglich und
      schreibt die Leads darin an: nur nach der Startprüfung (Phase 2) und mit eigenem Ja.
   3. Erst dann `confirm_external_write(confirmation_id)`. Ein Ja gilt für genau eine Vorschau; ein neuer oder
      geänderter Aufruf braucht eine neue. `outcome: unknown`: nie wiederholen, erst den Stand lesen und es
      dem Nutzer sagen. `confirmation_expired`, `connection_changed`, `confirmation_not_found`: es wurde nichts
      gesendet, neue Vorschau.
      `rate_limited` oder `integration_unavailable`: Auch hier ging nichts hinaus, dieselbe `confirmation_id` gilt aber weiter.
   **Auf diesem Weg prüft niemand Sperren oder frühere Kontakte:** Stehen Personen im Aufruf, vorher ihre Adressen und Domains mit
   `check_leads_exist` prüfen und gesperrte weglassen.
   Wo ein eigenes Werkzeug den Wunsch abdeckt (`set_close_sync`, die Werkzeuge der Kampagne in Phase 2), geht
   es über das Werkzeug, nicht über den Tunnel.

## Phase 1: Setup (parallel zur Arbeit in DealSupply)

`references/technisches-setup.md` durchgehen: 5 Sekundärdomains beim Domain-Anbieter (oder
Cloudflare), mit Zapmail verbunden, 10 Postfächer bei Google oder Microsoft mit echtem Namen und
Profilbild, SPF/DKIM/DMARC (DMARC mit `p=none` und Reporting-Adresse), Export nach Instantly,
Warm-up für alle Postfächer (Flamme grün), Daily campaign limit 30 und Campaign slow ramp,
Versand-Einstellungen. Während der 14 Tage Warm-up
entstehen Liste und Kampagne in DealSupply. Am Ende die Checkliste „Setup fertig?" mit dem Nutzer
abhaken.

## Phase 2: Startprüfung vor jeder Versandwirkung

Nicht erst nach der Übertragung prüfen. Diese Schranke gilt vor der ersten versandauslösenden Freigabe, einer Adressprüfung bei aktivem Auto-Push mit „Nur zustellbare Adressen“, dem Aktivieren der Automatik, dem Übertragen einer Sequenz an bestehende Empfänger und jedem manuellen Push. Die Prüfung löst keine dieser Aktionen aus.

1. Workspace und Zielkampagne zuordnen. Mit `campaign_part_edit` den Stand über `get_campaign_part(campaign_id, part="state")` lesen, sonst die App nutzen. Aktuelle Sequenz und Varianten prüfen. Wenn `instantly_status` und das passende Werkzeug verfügbar sind, `get_instantly_status(campaign_id)` verwenden. Die Daten unter `instantly` sind der gespeicherte Stand. Für Verknüpfung und Mapping das Merkmal `instantly_link`, für Mailtransfer, Auto-Push und Lead-Push `instantly_transfer` aus `ping.features` und das jeweils verfügbare Werkzeug prüfen. Bei unklarer Verbindung, aktivem Job, offener Einrichtung oder unklarem Versandstatus stoppen. Ohne Werkzeug den Stand in der App klären. Eine scheinbar fehlende Verbindung nie durch einen direkten API-Schreibaufruf umgehen.
2. **Stichprobe vor Übertragung:** Die ersten 40 Einstiege der aktuellen Fassung im Prüfmodus ansehen. Bei weniger Empfängern alle prüfen und kleine Basis nennen. Die zehn regulären Reviewfälle sind kein Ersatz. Bei mehr als acht Mängeln unter 40 oder einem systematischen Fehler den Start zurückstellen und eine Korrektur empfehlen. Fehlerhafte Einzelmails ausschließen. Keine Freigabe, Ablehnung oder Neugenerierung zur Probe. Schon erledigte Prüfungen nur für identische Auswahl, unveränderten Text und gleiches Ziel übernehmen.
3. Postfächer, Absender, Signatur, Zustellbarkeit, Sperren, Zeitplan und Limits nach `references/launch-und-optimierung.md` prüfen. Fehlende Zuordnungen erst **nach** der Sequenzübertragung prüfen, wenn die Zielsequenz vorher noch nicht existiert. Bei einer bereits aktiven Zielkampagne Änderungen an der Sequenz vorab auf Folgen für vorhandene Empfänger prüfen. Vor einem Lead-Push müssen alle Pflichtfelder zugeordnet sein. Ohne Beleg keine Startfreigabe empfehlen.
4. Den wartenden Gesamtbestand aus `get_instantly_status` nennen (`pushable_lead_count`, eine Obergrenze). Die Leads dazu zeigt `list_leads` mit `campaign_status="approved", fit_level="", research_status="", contact_status="not_contacted", limit=200`; `total` nennt die ganze Zahl, weitere Seiten kommen mit `offset`. Mit `contact_status="all"` zählen auch schon übertragene und angeschriebene Leads mit. Bei eingeschalteter Automatik kann die nächste Freigabe, mit „Nur zustellbare Adressen“ auch eine Adressprüfung, **alle wartenden Freigaben** übertragen, nicht nur den aktuellen Lead. Ohne Zustimmung zum vollständigen Umfang nichts auslösen. Eine in Instantly laufende Kampagne kann direkt senden. Die normale Prüfung endet hier mit einem Befund.

### Gesondert beauftragte Übergabe

Erst nach der Startprüfung und nur im bestätigten Umfang fortfahren. Die folgenden Abschnitte sind Einzelaufträge, keine automatische Kette. Vor dem Push müssen die aktuelle Vorschau, alle Pflichtzuordnungen und der Versandstatus stimmen. Keine Freigabe nur für eine Vorschau erteilen. Jede Vorschau gilt für genau eine Aktion.


1. `list_campaigns`, dann die Kampagne lesen: Stimmt sie, sind Sequenz und Variablen nach `outreach-copy`
   geprüft? Nennt `ping.features` sowohl `campaign_part_edit` als auch `sequence_edit`, `get_campaign_part(campaign_id, part="sequence")`
   (Mails, Betreffe, Wartezeiten, Zahl der Varianten) und `part="variables"`, den Text einer Mail bei Bedarf
   mit `part="mail"`; den ganzen `export_campaign_blueprint(campaign_id)` nur ohne die Fähigkeit. Ab MCP 4.27.0 zeigt
   `get_campaign_part(campaign_id, part="state")`, ob die Mails schon in Instantly stehen
   (`mails_in_instantly`) und ob Instantly einen älteren Text hält als DealSupply
   (`instantly_outdated`: dann fehlt noch die Übertragung der Änderungen). Mit `instantly_status` in
   `ping.features` liest `get_instantly_status(campaign_id)` den ganzen Stand des Reiters Versand (Schritt 3a).
2. Freigegebene Leads prüfen: `list_leads` mit `campaign_status="approved", fit_level="", research_status="", contact_status="not_contacted", limit=200` (ohne `limit` kommen nur 10 Leads, `total` nennt alle). Fehlt der Review noch,
   zuerst `outreach-verify`. Ab MCP 4.32.0 nennt `list_lead_views(place="review", campaign_id,
   with_counts=true)` die Zahlen der Review-Reiter der App in einem Aufruf (offen, freigegeben,
   exportiert, abgelehnt), ohne die Leads zu laden.
3. **Übergabe an Instantly.** Erst klären, ob der Nutzer über die Integration überträgt (Push) oder eine
   Datei hochlädt (CSV). Den Push führt der Agent selbst, Schritt für Schritt, wenn `ping.features` den Namen
   des Schritts nennt; fehlt er, macht der Nutzer diesen Schritt im Reiter „Versand“ der Kampagne (3h). Jedes
   Werkzeug hier trägt `campaign_id` und läuft im Workspace der Kampagne. Den Instantly-Schlüssel speichert der
   Nutzer nur in der App (Integrationen); `instantly_not_connected` heißt: dort zuerst verbinden.

   **3a. Stand lesen (`instantly_status`).** `get_instantly_status(campaign_id)` liest nur den gespeicherten
   Stand im Block `instantly` und fragt Instantly nicht: Verbindung (`has_connection`, `account`), Verknüpfung (`linked`,
   `instantly_campaign_name`), wartende Leads (`pushable_lead_count`, eine Obergrenze), KI-Variablen ohne Wert
   (`missing_values`), Zuordnung (`mapping_checked`, `unmapped_required_count`), Stand der Mails
   (`sequence_outdated`, `remote_sequence_changed`, `first_step_subject_missing`, `placeholder_collision`),
   laufende und letzte Übertragung (`active_push_job_ids`, `last_push_outcome`), warum Instantly nicht sendet
   (`sending_paused_reason`; `null` heißt nicht, dass es sendet, etwa bei einem Entwurf), die Schalter (`auto_push_enabled`, `only_deliverable`) und den Trichter
   (`funnel`, `last_contact_sync_at`). Daraus dem Nutzer sagen, welche der Schritte 3b bis 3g noch fehlen.
   **`linked: false` heißt nur dann „nicht verknüpft“, wenn auch `instantly_campaign_id` leer ist.** Ist sie gefüllt,
   ist die Verknüpfung gestört, und DealSupply überträgt trotzdem weiter, bei `auto_push_enabled` auch nach jeder
   Freigabe. Dann nichts freigeben und nichts übertragen, sondern den Nutzer die Verknüpfung im Reiter „Versand“ prüfen lassen.
   Die Automatik lässt sich in diesem Zustand nicht abschalten, auch nicht über `set_instantly_auto_push`
   (`campaign_not_linked`): Der Nutzer testet die Verknüpfung dort neu oder löst sie, das Lösen beendet auch die Automatik.
   `unlink_instantly_campaign` antwortet hier `unchanged` und löst nichts. Das heißt nicht, dass keine Verknüpfung besteht.

   **3b. Verknüpfen oder anlegen.**
   - Bestehende Instantly-Kampagne (`instantly_link`): `list_instantly_campaigns(campaign_id, search?)` fragt
     Instantly live (höchstens 50, `more`: nach dem Namen suchen). Nutzt der Workspace die Verbindung des Inhabers, sehen alle anderen nur die hier schon verknüpften: Dann muss der Inhaber verknüpfen. Mit der gewählten `id`
     `link_instantly_campaign(campaign_id, instantly_campaign_id)` ohne `confirm`: Die Vorschau nennt unter
     `effects`, was mitgeht (ein Abgleich startet, `sync_starts`; bei zwei Personen je Firma schaltet Instantly
     sofort „Firma bei Antwort stoppen“ ein, dort für alle Leads, auch fremde, und auch nach dem Lösen, `company_stop_written`). Nach dem Ja mit `confirm=true`.
     Verknüpfen überträgt weder Mails noch Leads. **Danach erst den Abgleich abwarten** (`get_instantly_status`, `last_contact_sync_at`), dann Leads übertragen:
     Bis dahin gelten Leads, die schon aus einer anderen Instantly-Kampagne angeschrieben wurden, hier als nicht kontaktiert. Läuft die gewählte Kampagne in Instantly schon,
     schreibt sie jeden übertragenen Lead ohne weiteren Start an, mit den Mails, die sie enthält: vorher 3d und 3c. `instantly_campaign_taken`: Die Instantly-Kampagne gehört
     schon zu einer anderen Kampagne des Kontos.
   - Neue Instantly-Kampagne (`instantly_create`): `create_instantly_campaign(campaign_id)` ohne `confirm` nennt
     Namen und `effects` (Entwurf angelegt, Mails übertragen, Firmen-Stopp). Nach dem Ja mit `confirm=true`. Der
     Entwurf hat keine Leads und keine Postfächer und sendet nichts, bis der Nutzer in Instantly Postfächer
     zuordnet und ihn startet. Leads, die schon in eine frühere Instantly-Kampagne übertragen sind, gehen ohne Zurücksetzen nicht in die neue. `transfer` sagt, ob die Mails angekommen sind; wenn nicht, bleibt die
     Verknüpfung und 3d versucht es erneut. Nach `instantly_failed` nicht wiederholen, der Entwurf kann trotzdem
     entstanden sein: erst mit `list_instantly_campaigns(campaign_id, search=<Name>)` nachsehen und ihn verknüpfen. Fehlt `instantly_create`, legt der Nutzer sie im Reiter „Versand“ an.
   - Schon verknüpft (`already_linked`): nichts anlegen. Lösen nur auf ausdrücklichen Wunsch mit
     `unlink_instantly_campaign` (Vorschau, Ja, `confirm=true`): Die Instantly-Kampagne sendet weiter. Hier
     gehen Zuordnungen, Automatik und der Stand der Mails verloren und kommen beim neuen Verknüpfen nicht zurück;
     Trichter, Quoten und Tests bekommen nichts Neues. Der Filter „Nur zustellbare Adressen“ bleibt dagegen, wie er war. Schon übertragene Leads gehen in eine neue
     Instantly-Kampagne nicht von selbst mit. `transfer_busy`, solange Leads übertragen werden.
     Nutzt der Workspace noch die Instantly-Verbindung des Inhabers, kann danach nur der Inhaber wieder verknüpfen. Das vorher sagen.
   - `setup_open`: Die Einrichtung der Kampagne ist noch offen; erst freigeben (`outreach-campaign`).

   **3c. Variablen zuordnen (`instantly_link`).** `get_instantly_variables(campaign_id)` liest die Platzhalter
   der Mails in Instantly mit Zuordnung und `suggestion`. Platzhalter mit `classification: standard` zählen nicht als offen und halten nie eine Übertragung auf. Ohne Zuordnung füllt sie nur
   `firstName`, `lastName`, `companyName`, `website`, `phone` und `email`; jeder andere und jeder leere Wert wird zur Lücke in der Mail. Fehlt die Sequenz, zuerst nach 3d übertragen. Nach jeder Übertragung die Zuordnung erneut lesen. Fehlende einzeln mit
   `set_instantly_variable(campaign_id, key, source, …)` setzen, `source` `ai_variable` (mit `ai_variable`),
   `lead_field` (`company`, `website`, `phone`, `city`, `email`, `firstName`, `lastName`), `literal` (mit
   `literal`) oder `empty`. Vorschläge dem Nutzer zeigen und nach seinem Ja übernehmen, alle offenen direkt
   nacheinander: Dazwischen können fällige zweite Personen für immer übersprungen werden. Den Platzhalter `email` nicht zuordnen,
   auch nicht nach Vorschlag: Der Wert ersetzt die Versandadresse und hält zweite Personen zurück. `empty` gilt als
   zugeordnet, die Mail geht dann mit einer Lücke hinaus. Bei eingeschalteter Automatik macht die letzte Zuordnung den Weg
   frei: Die nächste Freigabe überträgt alle wartenden Leads. Solange
   `unmapped_required_count` über 0 ist, überträgt DealSupply keine Leads (`mapping_incomplete`). **Bei
   `mapping_checked: false` prüft DealSupply die Platzhalter nicht:** Dann ist auch eine 0 keine Entwarnung, und Mails
   können mit Lücken hinausgehen. Das Lesen mit `get_instantly_variables` ändert daran nichts. Erst eine Zuordnung mit `set_instantly_variable`
   oder die Übertragung der Mails (3d) hält die Platzhalter fest. Leads, die
   schon in Instantly sind, behalten ihre Werte (`transferred_leads_keep_values`).

   **3d. Mails übertragen (`instantly_transfer`).** `transfer_mails_to_instantly(campaign_id)` ohne `confirm`
   ist die Vorschau aus dem gespeicherten Stand (`mails`, `sequence_outdated`, `leads_in_instantly`, was die
   Übertragung stoppen würde). Dem Nutzer sagen: Ab dann sendet Instantly genau diese Texte, auch an Leads, die
   schon in der Instantly-Kampagne sind, auch an solche, die hier inzwischen gesperrt sind: Diese vorher in Instantly entfernen lassen. **Ist eine Mail dazugekommen,** bekommen sie ab MCP 4.123.0 nur
   Leads, deren Mailfolge noch läuft. Wer schon alle Mails hatte, bleibt fertig: das vor dem Ja sagen. Auf älteren Servern aktiviert Instantly laut
   seiner Doku auch fertige Leads wieder, auch lange nach der letzten Mail, außer nach einer Antwort oder mit Interesse. Ob Abgemeldete und Bounces dort ausgenommen sind, ist nicht belegt: dazusagen.
   Die Zahl aus `leads_in_instantly` nennen und eigens fragen, ob diese Leads sie bekommen sollen. Sie zeigt nur, was DealSupply übertragen hat, und kann in beide Richtungen danebenliegen: Zweite Personen und Leads, die jemand direkt in Instantly hochgeladen hat, fehlen, bekommen die neuen Texte aber auch. Wieder entfernte Leads und die einer früher verknüpften Instantly-Kampagne zählen mit. **Bringen die Mails neue Platzhalter mit,**
   gelten die Texte sofort, die Werte für Leads in Instantly folgen erst nach und nach, für fertige Leads gar nicht: Die Kampagne
   vorher vom Nutzer in Instantly pausieren lassen, sonst gehen Mails mit Lücken hinaus. Nach dem Ja mit `confirm=true`. Hält Instantly Mails, die diese
   Kampagne nicht geschrieben hat oder die dort geändert wurden, kommt eine zweite Vorschau mit `differences`
   je Mail und Variante. Bei `reason: remote_has_sequence` (Mails, die nicht von hier stammen) kann `differences` leer sein, ersetzt werden sie trotzdem: eigens fragen, erst dann mit `confirm=true, confirm_overwrite=true`. Nach einer Übertragung die Zuordnungen der neuen Platzhalter erneut prüfen. Gestoppt wird ohne Betreff in
   Mail 1 (`first_step_subject_missing`), bei einem Platzhalter, den Instantly selbst belegt
   (`placeholder_collision`), bei einer Lücke in den Buchstaben der Varianten und ohne Mails (`no_sequence`):
   die Ursache in der Kampagne beheben (`outreach-kampagne-aendern`), dann erneut.
   Bei `not_confirmed` oder `not_recorded` können die neuen Texte schon in Instantly stehen, obwohl der Aufruf scheitert.
   Nie als „nichts passiert“ melden, sondern zuerst die Mails in Instantly ansehen lassen.

   **3e. Vorschau eines Leads.** Mit `lead_mails` zeigt `get_lead_mails(campaign_id, lead_id)` die aktuelle Fassung wie im Export. Fehlende Werte und den Stand in Instantly beachten; einen leer gespeicherten Text nennt `missing` nicht, die Lücke steht nur im Text der Mail. Weder eine Freigabe zur Probe noch den Abruf als Nachweis einer versandten Fassung verwenden.

   **3f. Leads übertragen (`instantly_transfer`).** Vorher müssen in `get_instantly_status` drei Werte stimmen:
   `mapping_checked: true`, `unmapped_required_count: 0`, `sequence_outdated: false`. Ist `sequence_transferred_at` leer, hat DealSupply die Mails nie übertragen; `sequence_outdated` steht dann
   trotzdem auf `false`, und Instantly sendet, was dort steht. Sonst erst 3d und 3c. Bei null Leads, laufendem Job, fehlenden Pflichtwerten oder unbekanntem Ziel nicht erneut übertragen. Das löst Versand aus: Sobald die Instantly-Kampagne läuft,
   schreibt sie die Leads an, und zurücknehmen lässt sich das von hier nicht. `push_leads_to_instantly(campaign_id)`
   ohne `confirm` überträgt nichts und nennt `leads` (Obergrenze), `first_push`, `re_outreach`,
   `unchecked_addresses`, `only_deliverable`, laufende Jobs und ein `token`. Bei `only_deliverable: true` steht `unchecked_addresses` auf 0, obwohl ungeprüfte Adressen in `leads` mitzählen; sie bleiben dann liegen (`unchecked` in `last_push_outcome`). Dem Nutzer die Zahlen zeigen, nach
   seinem Ja `push_leads_to_instantly(campaign_id, confirm=true, token=<aus der Vorschau>)`. Hat sich die Auswahl
   seitdem geändert, kommt `selection_changed` und keiner dieser Leads wird übertragen: neue Vorschau, neues Ja.
   **Bei zwei Personen je Firma** schickt jeder Aufruf mit `confirm=true` fällige zweite Personen mit, auch wenn er die
   Leads ablehnt. Die Vorschau nennt sie nicht: vorher `second_people` aus `get_instantly_status` zeigen und in dieselbe Frage nehmen. Ungeprüfte
   Adressen gehen nur mit `confirm_unchecked=true`, nach einer eigenen Frage (unten). Antwort: `started` mit
   `job_ids`, `already_running` oder `nothing_to_transfer`; zweite Personen je Firma folgen nach eigenem Plan
   (`second_people`). Was angekommen ist und warum nicht, zeigt danach `get_instantly_status` unter
   `instantly.last_push_outcome`. Bei unklarer Antwort zuerst die Aufträge mit `get_job_status` prüfen, niemals blind erneut pushen.
   Soll ein Lead doch nicht hinaus und wartet seine Übertragung noch, hält ihn eine zurückgenommene Freigabe auf
   (`reset_lead_approval`, wenn `ping.features` `approval_reset` nennt). Was schon in Instantly liegt, bleibt dort.
   **Gründe in `last_push_outcome`, die ein Mensch klären muss:** `blocked_address` (ab MCP 4.129.0): Die Versandadresse gehört zu einem anderen, gesperrten
   Lead. Den Lead auslassen oder nach Wunsch des Nutzers eine andere Adresse wählen, die Sperre nie umgehen. `person_changed` (ab MCP 4.142.0): Jemand hat in der App
   einen anderen Ansprechpartner eingetragen, die Mail grüßt noch die frühere Person oder ginge an ihr Postfach. Sie wartet trotz Freigabe:
   `outreach-verify`, „Mail wartet nach neuem Ansprechpartner“.

   **3g. Automatisch übertragen (`instantly_transfer`).** `set_instantly_auto_push(campaign_id, enabled,
   only_deliverable?)` nie von sich aus einschalten, nur auf ausdrücklichen Wunsch. Ist es an, geht jeder
   freigegebene Lead von selbst nach Instantly, ohne Frage je Lead und ohne Frage nach ungeprüften Adressen.
   Einschalten ohne `confirm` ist die Vorschau (`leads_waiting`, `unchecked_addresses`, `blocked_by`); nach dem
   Ja mit `confirm=true`. Es überträgt im Moment nichts; die nächste Freigabe (mit „Nur zustellbare Adressen“ auch eine Adressprüfung, die eine Adresse bestätigt) stößt einen Lauf über alle
   wartenden geeigneten Leads an. Bei `blocked_by` oder unklarem Umfang stoppen. Abschalten und `only_deliverable` gelten sofort.
   Abschalten holt nichts zurück; schon eingeplante Übertragungen und geplante zweite Personen gehen weiter hinaus.
   **Auch bei ausgeschalteter Automatik** folgt die zweite Person einer Firma von selbst, frühestens einen Tag nach der ersten Mail an Person 1. Filter separat vor der Aktivierung setzen und die Vorschau danach neu lesen.
   Hat Instantly beim letzten Mal wegen seines Lead-Limits abgelehnt, setzt die Automatik aus, obwohl der Schalter an bleibt.
   Sie läuft erst wieder, wenn danach eine Übertragung von Hand durchgeht.
   **`only_deliverable=false` bei eingeschalteter Automatik** gibt alle bisher zurückgehaltenen Adressen frei, auch
   ungeprüfte: Die nächste Freigabe überträgt sie mit. Das Werkzeug fragt nicht nach. Vorher die Zahl nennen und ein eigenes Ja holen.
   Die Zahl steht nicht in der Vorschau: Solange der Filter an ist, meldet `unchecked_addresses` dort 0. Die ungeprüften nennt
   `quote_address_check` unter `unchecked.pushable`. Unsichere Adressen fehlen darin; die zuletzt zurückgehaltenen stehen in
   `last_push_outcome`.

   **3h. Ohne die Fähigkeiten** (älterer Server oder Name fehlt in `features`): Im Reiter „Versand“ der
   Kampagne die Instantly-Kampagne verknüpfen oder anlegen, die Sequenz übertragen, die Variablen-Zuordnung
   vervollständigen (ungemappte Pflicht-Platzhalter blockieren den Push), die Vorschau mit einem
   freigegebenen Lead ansehen, dann die Leads pushen. Auto-Push kann nach der nächsten Freigabe oder Adressprüfung (diese nur mit „Nur zustellbare Adressen“) den gesamten geeigneten Bestand übertragen. Das gilt für die
   Oberfläche wie für den MCP (`approve_lead_variables`); ohne Auto-Push die wartenden Leads dort unter
   „Als Nächstes“ mit „Übertragen“ übergeben. Fehlt nur ein Name, nur diesen Schritt in der App.

   **Ohne Integration:** CSV-Export der Kampagne (`outreach-export`, Zweck `sending`, `scope="approved_new"`,
   `mark_exported=true` nur nach gesondertem Wunsch) anbieten. Der Vermerk „exportiert“ ist kein Kontaktstatus: Nach dem Versand anbieten, die Leads als kontaktiert zu markieren (`outreach-export`, Schritt 5). Kein automatischer Upload; bei manueller Übertragung die Variablen zuordnen.
   Der Export mit Zweck `sending` und der Push nehmen nie Leads ohne Versandadresse mit (ab MCP 4.0.0).
   **Ungeprüfte Adressen (DealSupply ab v4.22.0, MCP 4.40.0):** Eine Adresse, die nie geprüft wurde, kann
   unzustellbar sein, und viele Rückläufer schaden dem Ruf der Absender-Domain. Deshalb vor der ersten
   Übertragung einer Kampagne mit dem Nutzer klären:
   - Beim Übertragen fragt die App (bzw. die Vorschau von `push_leads_to_instantly` mit `unchecked_addresses`)
     nach, wenn Versandadressen ungeprüft sind. Der E-Mail-Check steht im Reiter „Versand“ der Kampagne
     („Jetzt prüfen“, die App nennt dort die Credits, die er kostet) und als Power-up im Lauf
     (`list_power_ups`). Nicht jedes Konto hat ihn; fehlt er, die Prüfung in Instantly einschalten.
   - Prüfen über den MCP (ab `address_check` in `ping.features`, MCP 4.74.0): `quote_address_check(campaign_id,
     lead_ids?)` (ohne `lead_ids` die freigegebenen Leads, die noch nicht in Instantly sind) nennt Zahl der
     Adressen und Credits (typisch und höchstens). Das dem Nutzer zeigen; erst nach seinem Ja
     `start_address_check(campaign_id, quote_hash, lead_ids?)` mit denselben `lead_ids`. `quote_changed`: neu
     anbieten. Den Stand liest ein neuer Aufruf von `quote_address_check` (`running`, `last_result`).
     **Vor dem Ja `get_instantly_status` lesen:** Sind die automatische Übertragung (`auto_push_enabled`) und „Nur zustellbare Adressen“ an, überträgt die Prüfung nach dem ersten Treffer alle freigegebenen Leads mit zustellbarer Adresse, nicht nur die gerade geprüften. Ohne den Filter löst erst die nächste Freigabe eine Übertragung aus, dann auch an ungeprüfte Adressen. Das
     gehört in dieselbe Frage wie der Preis: „Die Prüfung kostet bis zu X Credits. Danach gehen die
     wartenden Leads entsprechend der genannten Filtereinstellung automatisch nach Instantly und können angeschrieben werden. Starten?“ Will der Nutzer nur
     prüfen, vorher die automatische Übertragung mit seinem Ja abschalten (`set_instantly_auto_push`).
   - Die Einstellung „Nur zustellbare Adressen“ (je Kampagne; mit `instantly_transfer` über
     `set_instantly_auto_push(campaign_id, only_deliverable=true)`, sonst im Reiter „Versand“): Ist sie an,
     gehen nur Leads mit dem Prüfergebnis „zustellbar“ an Instantly, von Hand wie automatisch. Ungeprüfte Adressen
     bleiben freigegeben in der App, bis eine Prüfung sie als zustellbar bestätigt. Unsichere bleiben liegen, bis der Lead eine
     andere Versandadresse hat oder die Einstellung aus ist; „Adressen prüfen“ überspringt sie 90 Tage lang.
     Der CSV-Export bleibt davon unberührt.
     Auch „zustellbar“ gilt nur 90 Tage. Danach zählt die Adresse wieder als ungeprüft und bleibt bis zu einer neuen Prüfung liegen.
   - Mit Auto-Push fragt niemand nach: Freigaben werden gesammelt und kurz darauf übertragen. Über den MCP nennt
     `approve_lead_variables` dann `instantly.unchecked_addresses` und `instantly.only_deliverable`
     (`outreach-verify`); eine Zahl über 0 dem Nutzer vor weiteren Freigaben sagen.
   - Nach einer Übertragung zeigt die App im Reiter „Versand“, wie viele Leads in Instantly angekommen sind
     und wie viele nicht, je Grund mit dem, was zu tun ist; mit `instantly_status` steht dasselbe in
     `get_instantly_status` unter `instantly.last_push_outcome`. Ein freigegebener Lead, dessen Kontaktstatus noch
     `not_contacted` ist, ist nicht angekommen oder wartet noch.
   Adressen, die erst die Recherche gefunden hat (Leads ohne E-Mail importiert), sind nicht
   verifiziert: vor dem Versand die Verifizierung in Instantly einschalten oder die Adressen
   nachprüfen (`listen-qualitaet`, Schritt 3).
4. Übertragene Leads tragen danach den Kontaktstatus `exported_to_instantly` (prüfbar mit
   `list_leads(campaign_id, contact_status="exported_to_instantly", sort_by="company")`; `search_leads` verlangt einen Suchtext oder Filter).

## Phase 3: Launch

Vor dem tatsächlichen Start die vorherige Startprüfung für den aktuellen Stand bestätigen. Start ist ein eigener Auftrag. Bei Antworten mit `outreach-inbox` zuerst nur eine Übersicht zeigen. Bei einzelnen Beanstandungen im Prüfmodus keine Änderungen auslösen; eine Ablehnung über `reject_lead_variables` und ein Eintrag über `set_lead_email_feedback` bleiben eigene Aufträge.

## Phase 4: Auswertung

Mit `outreach-analytics` und bei `instantly_status` dem dort beschriebenen `get_instantly_analytics` nur vergleichbare Kohorten und tatsächliche Erstkontakte auswerten. Öffnungen sind kein Beleg für Interesse. Bei ernsthaften Zustellproblemen zuerst die Ursache klären.

## Phase 5: Eine Änderung empfehlen

`outreach-optimierung` empfiehlt einen passenden Versuch, ohne ihn selbst zu starten. Für Varianten die Entscheidung der App übernehmen, keine selbst erfundene Mindestgröße und keinen automatischen Gewinner setzen.

Tests sind eine Option für Erfahrene (standardmäßig aus): Varianten von Mail 1 gehören nur in den
Launch-Check, wenn der Nutzer beim Anlegen Tests gewählt hat. Getestet wird immer nur eine Variable,
mit der nötigen Stichprobengröße aus der App, in
der Reihenfolge Offer → Betreff → Opener-Angle → CTA → FUP-Timing. Jede Änderung an einer laufenden
Kampagne (ein Variablen-Prompt wie `intro`, Betreff, Text oder Wartezeit einer Mail, eine Variante
schalten, einen Test beenden, eine Mail anhängen oder löschen) läuft über den Skill
`outreach-kampagne-aendern`: Die anderen Mails und alle Varianten samt ihrem Stand in Instantly
bleiben, und die Vorschau zeigt vorher, was die Änderung auslöst. Text geht nie von selbst nach
Instantly: Dort gilt der alte Text, bis die Mails übertragen sind (mit `instantly_transfer` über
`transfer_mails_to_instantly`, sonst in der App, Reiter Versand, „Änderungen übertragen“); die
Antwort sagt das unter `notes` (`instantly_needs_transfer`). Schalter einer Variante und das Ende
eines Tests gehen dagegen sofort nach Instantly und brauchen ein eigenes Ja (`confirm_instantly`).
Eine Mail entfernen, deren Sequenz schon in Instantly steht, lässt die Zahlen dort an der falschen
Mail hängen: dafür fragt der Server eigens (`confirm_pushed_sequence_change`). Leads und Mails einer
verknüpften Instantly-Kampagne nie über den Tunnel (`prepare_external_write`) schreiben: Ab MCP
4.70.0 lehnt der Server das mit `use_campaign_tool` ab und nennt `push_leads_to_instantly` bzw.
`transfer_mails_to_instantly`. Auf Servern vor 4.27.0 geht eine einzelne Mail nur über den
Vollersatz oder in der App.
Erzeugte Werte bleiben auf jedem Weg stehen; sie stammen aber aus dem alten Prompt, und sie neu zu
generieren kostet erneut, deshalb das vorher ausdrücklich bestätigen lassen. Eine neue
Sequenz-Übertragung ersetzt die Sequenz in Instantly samt dort angelegter Varianten.

## Phase 6: Rückmeldung nach DealSupply

- Mit Instantly-Integration übernimmt der Kontaktstatus-Sync (alle 15 Minuten für Kampagnen mit neuen
  Antworten, Opportunities, Bounces oder Abmeldungen, einmal täglich der volle Abgleich, oder sofort
  über „Jetzt abgleichen") kontaktierte Leads, Antworten (`replied`), Interessierte (`opportunity`) sowie Bounces und
  Abmeldungen (`do_not_contact`) aus dem ganzen Workspace. Mit `instantly_status` stößt
  `sync_instantly(campaign_id)` den Abgleich einer Kampagne sofort an (ein Job: `job_id` für
  `get_job_status`, `already_running`, wenn schon einer läuft); er schreibt nichts nach Instantly.
- **Bei einer Abmeldung zuerst Instantly:** Ist der Lead dort, den Kontakt vom Nutzer in Instantly stoppen oder entfernen
  lassen, unter der Versandadresse, der importierten Adresse und bei zwei Personen je Firma auch der zweiten Person.
  Die Sperre in DealSupply allein hält die laufende Sequenz nicht auf. Das dem Nutzer jedes Mal sagen.
  **Übergeben, aber laut letztem Abgleich noch keine Mail bekommen (ab MCP 4.112.0):** Nach `do_not_contact` nennt `removal_jobs` Jobs, die den Lead aus
  Instantly entfernen sollen. Das Löschen kann auf dem Server ausgeschaltet sein. Deshalb jeden Job mit `get_job_status` prüfen
  und erst dann etwas zusagen: Bei `failed` oder wenn die Meldung eine Zahl verbliebener Leads nennt, können sie weiter Mails bekommen. Namen nennt der Job nicht: Alle Leads dieses Aufrufs dort nachsehen, der Nutzer muss sie in Instantly von
  Hand entfernen. Leere `removal_jobs` heißen nicht, dass in Instantly nichts mehr läuft.
- Ohne Integration oder für Abmeldungen per Antwort, Telefon oder Brief:
  `mark_leads_contacted(lead_ids=[…], status="do_not_contact" | "contacted" | "replied" | "opportunity", source="<woher>")`,
  im Workspace der Kampagne (`workspace=<uuid>` außerhalb des Standards). Leads ohne E-Mail (ab MCP
  4.0.0) nur über `lead_ids`. Ab MCP 4.32.0 nimmt das Werkzeug statt Adressen oder IDs auch die Leads
  eines Filters oder einer Ansicht der Lead-Datenbank (`filter`, `view_id`; `outreach-lists`, „Filter
  und Ansichten“): vorher mit `count_leads` zählen und die Zahl nennen, mehr als 1000 Treffer und ein
  Filter ohne Bedingung werden abgelehnt. Status werden nie
  herabgestuft, `replied`, `opportunity` und `do_not_contact` lassen sich hier nicht zurücknehmen: nur setzen, wenn der Nutzer es sagt. Ein Zurücksetzen auf `not_contacted` nur auf ausdrücklichen
  Wunsch und nie für gesperrte Leads.
  - **Adressen statt IDs:** `emails` findet einen Lead nur über seine importierte Adresse oder die zweite Person, nicht über
    eine abweichende Versandadresse aus der Recherche. Danach immer `unmatched_emails` lesen: Was dort steht, ist **nicht
    gesperrt**, auch wenn der Aufruf `success` meldet. Den Lead mit `search_leads(filter={"v":1,"search":"<Adresse>"})` suchen (ab MCP 4.32.0; `query` findet die Versandadresse nicht) und mit
    `lead_ids` wiederholen.
    Die Liste nennt höchstens 50 Adressen, `unmatched` die ganze Zahl. Ist sie größer als 50, in kleineren Paketen aufrufen.
  - **`source` immer mitgeben** (woher der Kontakt stammt): Ohne Angabe überschreibt der Server die bisherige Herkunft mit
    „mcp“. Leads aus Instantly nicht von Hand auf `contacted` setzen, sondern `sync_instantly` aufrufen. Sonst fällt der
    Schutz weg, der einen nie abgeglichenen Lead vor dem Zurücksetzen bewahrt.
- Neue Ansprache versendeter Leads ohne Reaktion (etwa über eine neue Domain): In DealSupply fragt der
  KI-Lauf beim Start, ob sie neu bearbeitet werden sollen. Per MCP entweder direkt
  `start_lead_run(reset_contacted=true)` (vorher `quote_lead_run(reset_contacted=true)` für den Preis; in beiden die Leads als
  `lead_ids` wählen; ein Filter nur mit `contact_status="all"` findet Leads mit schon geschriebener Mail nicht)
  oder erst `mark_leads_contacted(status="not_contacted", confirm_reset=true)`, dann `start_lead_run`;
  beides nur nach ausdrücklicher Zustimmung des Nutzers. Der Server setzt auf beiden Wegen nur
  kontaktierte Leads ohne Reaktion und mit beendeter Instantly-Sequenz zurück; `mark_leads_contacted`
  meldet den Rest in `reset_blocked`. Neu generierte Mails brauchen eine neue Freigabe und gehen
  nur in eine andere Instantly-Kampagne als die bisherige; liegt der Lead noch in der verknüpften,
  hält DealSupply ihn zurück. **Vor dem Lauf klären,** dass eine andere Instantly-Kampagne verknüpft ist: Recherche und
  Mail werden neu berechnet, und ohne neue Verknüpfung kostet der Lauf, ohne dass die Leads hinausgehen
  (`blocked_same_campaign_count` in `get_instantly_status`, sichtbar erst nach der neuen Freigabe).
  **Nur von Hand als kontaktiert markiert (etwa nach dem Versand per Datei):** Ab MCP 4.127.0 endet beim Zurücksetzen auch ihre alte Freigabe. Auf älteren
  Servern behalten sie sie. Der Lauf kann dort dann Recherche kosten, schreibt ihre Mail aber nicht neu, und die nächste Übertragung schickt
  die alte Mail, bei eingeschalteter Automatik schon nach der nächsten Freigabe. Deshalb vor dem Zurücksetzen die Freigabe mit
  `reset_lead_approval(campaign_id, lead_ids)` zurücknehmen und im Angebot und im Lauf `regenerate_emails=true` mitgeben.
- Hochgeladene, noch nicht angeschriebene Leads in eine andere Kampagne holen (etwa eine Sie-Fassung):
  erst in Instantly löschen, dann `mark_leads_contacted(status="not_contacted", confirm_reset=true)`.
  Ab MCP 4.23.0 (`ping`) setzt der Aufruf sie nicht selbst zurück, sondern startet einen Job und nennt
  ihn in `release_job.job_id`. Der Job prüft bei Instantly, ob der Lead dort fehlt und ob seine
  Kampagne ihm eine Mail geschickt hat; Instantly erlaubt dafür nur 20 Abfragen pro Minute, große
  Mengen dauern Minuten. Mit `get_job_status` abwarten (etwa jede Minute, nicht schneller) und das
  Ergebnis aus `execution.progress_message` dem Nutzer sagen. Die Recherche bleibt, der Lead darf
  wieder in dieselbe Instantly-Kampagne. Gründe stehen dort als Satz, nicht als Code: „liegt noch in Instantly“:
  dort löschen und erneut aufrufen; „meldet Instantly eine Mail“: schon angeschrieben, bleibt gesperrt,
  nicht wiederholen; „konnte Instantly nichts bestätigen“ (anderer Workspace verbunden,
  Schlüssel ohne Leserecht für Mails): dem Nutzer sagen, nicht wiederholen; „gerade nicht prüfen“:
  Instantly hat nicht geantwortet, in ein paar Minuten erneut aufrufen. Ältere Server melden
  `reset_blocked.exported` und setzen nicht zurück.
  Ab MCP 4.36.0 gibt der Job Leads aus älteren Übertragungen nur gemeinsam frei: Führt deren
  Instantly-Kampagne eine Adresse oder hat sie eine angeschrieben, die zu keinem Lead des Kontos gehört
  (etwa von Hand hochgeladen oder seither geändert), bleiben alle diese Leads der Kampagne gesperrt. Das Ergebnis nennt sie in einem
  eigenen Satz und zählt die unbekannten Adressen: dem Nutzer so weitergeben und nicht wiederholen,
  bevor er die fremden Adressen in Instantly geklärt hat. Einzeln lassen sich solche Leads auch in der
  App nicht zurücksetzen.
  Zurückgesetzte Leads haben keine Freigabe mehr. Sie gehen erst nach einer neuen Freigabe wieder hinaus.
- Die nächste Liste entsteht, während die Kampagne läuft (`datenbeschaffung`); der Bestandsabgleich
  dort berücksichtigt den Kontaktstatus.

## Verwandt

- `outreach-copy` — Copy-Regeln, Betreffzeilen, Offer; gilt bei Widersprüchen.
- `outreach-campaign`, `outreach-pipeline`, `outreach-verify` — die DealSupply-Seite bis zur Freigabe.
- `datenbeschaffung` und `listen-qualitaet` — Liste, ICP, Verifizierung, Sperren.
