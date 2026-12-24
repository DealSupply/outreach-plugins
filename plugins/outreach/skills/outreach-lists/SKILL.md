---
name: outreach-lists
description: Use when user says "outreach:lists", "Listen anzeigen", "Liste anlegen", "Liste löschen", "was habe ich schon gescrapt", "Bestand prüfen", "Bestand exportieren", "Bestandsindex", "Liste in Kampagne", "bulk taggen", "wie viele Leads habe ich in …", "Leads filtern", "Ansicht speichern", "gespeicherte Ansichten", or wants to manage lead lists, lead filters and saved views in the Outreach app via MCP.
---

# Outreach Lists — Listen verwalten über den MCP

> **Live-Ansicht (Claude Code mit Plugin `outreach`):** Ergebnisse von `list_leads`, `import_leads`/`get_job_status` und Lead-Runs erscheinen dort als Karte bzw. im Band über dem Prompt. Dann die Liste **nicht noch einmal als Tabelle** wiederholen – nur kurz zusammenfassen, was der Nutzer wissen oder entscheiden muss. In anderen Umgebungen (Claude-Chat, ChatGPT, Codex) wie gewohnt als kurze Liste ausgeben.

> **Workspace:** Es gilt die Workspace-Regel aus dem Skill `outreach`: Workspace kennen, `workspace` nur bei Aufrufen ohne Objekt-ID mitgeben, vor jedem Schreiben oder Lauf den Workspace nennen.
>
> **Fehler und Wünsche:** Es gilt die Melde-Regel aus dem Skill `outreach`: Nach einem Fehler, den du nicht selbst lösen kannst, fragen, ob du ihn an DealSupply melden sollst, und erst nach einem Ja `report_feedback` mit `attach_last_failure=true` aufrufen. Einen Wunsch, den DealSupply nicht kann, als Wunsch melden anbieten.

Verwaltet Lead-Listen: die benannten Gruppierungen zwischen Beschaffung und Kampagne. Eine Liste entsteht aus einem eigenen Import (`outreach-import`), aus einer Suche über Leads finden (`outreach-leads-finden`) oder aus einer Übernahme der Personensuche (`outreach-personensuche`); neue Leads sucht dieser Skill nicht selbst.
Leads bleiben dabei immer normale Leads im Bestand ihres Workspaces — eine Liste ist eine Klammer mit
Herkunft, kein zweiter Datentopf. Bestand, Listen und Abgleich gelten je Workspace: Ein Index oder eine
Prüfung aus einem anderen Workspace zählt nicht, und Liste und Kampagne müssen im selben liegen.

Ab MCP 4.32.0 filtert und zählt der Skill den Bestand mit dem Filter der App und verwaltet gespeicherte
Ansichten (Abschnitt „Filter und Ansichten“).

Scope: `leads:read` fürs Lesen/Exportieren/Zählen, `leads:write` für Anlegen/Löschen/Verlinken und für Ansichten.

Für die Auswahl Zielgruppe und Ausschlüsse aus „Kundengespräch v1“ und „Offer-Briefing v1“ verwenden. Bei „nur neue Firmen“ auch für Zeilen mit E-Mail die Firmendomains prüfen: `company_known` schließt die Firma für dieses Ziel aus, bei „weitere Kontakte“ aber nicht. Datensätze ohne belastbare Firmenzuordnung oder mit gekapptem Abgleich separat als ungeklärt nennen. `total` zählt Leads, nicht eindeutige Firmen. Eine Pilotliste kann auch bekannte, neu verknüpfte Leads enthalten. Für eine bestätigte Teilmenge genau die geprüften `lead_ids` verwenden, nicht die ganze `list_id`.

## Die Werkzeuge und wann welches

| Aufgabe | Tool | Hinweise |
|---|---|---|
| „Was habe ich schon (gescrapt)?" | `list_lists` | Zähler je Liste: total, in Kampagnen, kontaktiert (`leads_contacted` zählt jeden Status außer `not_contacted`, also auch gesperrte und an Instantly übergebene); Herkunft (`source`) zeigt, was der Nutzer dort hinterlegt hat (z. B. Tool/Actor/Query/Datum/Kosten) |
| Liste durchsehen | `get_list(list_id, limit, offset)` | Neutraler Browse (`limit` 1–200, Standard 25) mit Kampagnen-Mitgliedschaften — OHNE die Pipeline-Filterlogik von `list_leads` |
| Liste anlegen | `create_list(name, description, source)` | `source` IMMER füllen (frei, z. B. {tool, actor, query, runAt, costUsd}) — sie ersetzt jedes manuelle Scrape-Log |
| Leads hineinbekommen | `import_leads(leads, list_id, attribute_mappings)` | Dedupliziert selbst: Bestands-Leads werden nur verlinkt; läuft async (`job_id`, per `get_job_status` abwarten), das Job-Result nennt `linked_to_list` + `do_not_contact_hits` |
| Bestand prüfen (Bulk) | `check_leads_exist(emails, domains)` | Bis 1.000 kombiniert je Call; E-Mail-Match inkl. Zweitadressen; Domain-Treffer nach ganzen Labels mit `match_kind`: `website_identity` = für eine Zeile ohne E-Mail derselbe Lead, `company_known` = „Firma bekannt" (Warnung, kein Ausschluss); ohne `match_kind` (älterer Server) derselbe Lead nur bei gleichem Host der `website`; Zeilen ohne E-Mail nur über `domains` prüfbar; Treffer gekappt (`summary.truncated`): alle Eingaben teilen sich einen Deckel von 10 mal Anzahl der Eingaben je Trefferliste, und bei `truncated` zählt die Zusammenfassung zu wenig (meist eine zu breite Domain wie „e.de“: Eingabe enger fassen); ab MCP 4.11.0 trifft eine E-Mail auch Person 2 einer Firma (`matched_via: second_person`), nicht aber eine Versandadresse, die erst die Recherche gefunden hat, und nicht die Adresse einer weiteren Person, die nur im Kontaktprofil steht: dafür die Firmendomain mitprüfen. Ab MCP 4.126.0 trifft sie bei gesperrten Leads auch diese Adressen (`matched_via: blocked`), bei allen anderen weiter nicht; ab MCP 4.16.0 nennt ein Domain-Treffer `person_key`, wenn der Lead eine Person aus der Personensuche ist: ein solcher Treffer ist immer `company_known`, nie derselbe Lead, weitere Personen der Firma sind eigene Leads |
| Bestand exportieren (Leads einer Kampagne als Datei: `outreach-export`) | `export_leads(format, list_id, contact_status, limit, offset, filter, view_id)` | `json`/`csv` für Menschen und Tools (Seiten bis 10.000 Zeilen, `limit`/`offset`; `email` kann null sein); **`index`** ist der kompakte Abgleichsindex ({e, d, s} je Lead, `e` leer bei Leads ohne E-Mail, dann nur über `d` bekannt; dazu `se` mit den weiteren Adressen, wo es welche gibt: beim Abgleich mitprüfen) für den Vorab-Dedup vor externen Scrape-Läufen. Nicht darin stehen Person 2 und Versandadressen, die erst die Recherche gefunden hat: vor dem Import trotzdem `check_leads_exist` mit Adressen und Domains. Ab MCP 4.16.0 tragen `json` und `csv` je Lead `googlePlaceId` und `googleCid`. Ab MCP 4.32.0 engen `filter` und `view_id` (Ort `global`) den Export zusätzlich ein |
| Liste → Kampagne | `add_leads_to_campaign(campaign_id, list_id \| lead_ids \| filter/view_id)` | Überspringt `do_not_contact` IMMER und meldet es; neue Leads starten als „processing", KI-Läufe startet erst `start_lead_run`. War ein Lead schon einmal in dieser Kampagne, gelten sein altes Urteil und seine Mails wieder. Eine Freigabe, die noch nicht übertragen ist, geht ab MCP 4.127.0 zurück in die Prüfung und muss neu erteilt werden. Auf älteren Servern gilt sie sofort wieder: Der Lead kann ohne neue Prüfung nach Instantly gehen, bei automatischer Übertragung von selbst, und die Antwort sagt das nicht. Dort vorher fragen. HARTES LIMIT 1000: Bei Listen > 1000 Leads wirft `list_id` `limit_reached`, dann IDs via `get_list` (limit max. 200, offset) paginiert holen oder per `export_leads(list_id=…, limit/offset)` und in Chunks bis 1000 über `lead_ids` verlinken. Ab MCP 4.32.0 auch die Leads eines Filters oder einer Ansicht der Lead-Datenbank (`filter`, `view_id`, genau eines von `list_id`, `lead_ids` oder Filter): mehr als 1000 Treffer lehnt der Server mit `limit_reached` ab, er schneidet nie ab |
| Batch taggen | `bulk_set_lead_attributes(lead_ids \| filter/view_id, attributes, create_missing)` | Gleiche Attributwerte auf bis zu 1.000 Leads in EINEM Call, überschreibt vorhandene Werte sofort, ohne Vorschau und ohne Zurück: Gibt es schon Werte, vorher fragen. Steht das Attribut als Platzhalter in einer Mail, ändert sich die Mail jedes noch nicht übertragenen Leads, auch bei freigegebenen und ohne neue Prüfung; für je-Lead-verschiedene Werte `write_lead_details`. Ab MCP 4.32.0 statt `lead_ids` auch `filter`/`view_id` (dann `workspace` nach der Workspace-Regel, der Filter hat keine Objekt-ID) |
| Global suchen/filtern | `search_leads(query, attribute_key/attribute_value, in_campaign, filter, view_id)` | Strukturfilter erlauben leere Text-Query; `in_campaign="none"` = noch unverplantes Rohmaterial. Ab MCP 4.32.0 engen `filter` und `view_id` zusätzlich ein, `query` darf dann leer sein |
| Wonach lässt sich filtern? | `describe_lead_filters(place, campaign_id)` | Ab MCP 4.32.0, nur lesend: Kategorien, Felder, Operatoren und feste Werte des Filters der App, dazu die Ansichten des Orts. Vor jedem Filter-Ausdruck lesen, Feldnamen nie raten |
| Wie viele Leads trifft ein Filter? Welche Städte, Kategorien, Tags gibt es? | `count_leads(place, campaign_id, filter, view_id, facets, value_search)` | Ab MCP 4.32.0, nur lesend: zählt, ohne Leads zu laden. Mit `facets` (bis 20 Auswahlfelder) die Zahl je Wert, wie die Filterspalte der App |
| Ansichten ansehen | `list_lead_views(place, campaign_id, with_counts)` | Ab MCP 4.32.0, nur lesend: Systemansichten und gespeicherte Ansichten mit Filter und Sortierung, mit `with_counts=true` samt Zahl |
| Filter als Ansicht speichern oder ersetzen | `save_lead_view(name, filter, place, campaign_id, visibility, sort_by, sort_direction, view_id)` | Ab MCP 4.32.0, schreibt: nur auf Wunsch des Nutzers, siehe „Filter und Ansichten“ |
| Ansicht löschen | `delete_lead_view(view_id)` | Ab MCP 4.32.0: nur nach Bestätigung; die Leads bleiben |
| Liste löschen | `delete_list(list_id, delete_leads, confirm_delete)` | s. Löschregeln |

## Filter und Ansichten (ab MCP 4.32.0)

Version nach der Versions-Regel im Skill `outreach`: Stehen die fünf Werkzeuge in der Tool-Liste, kennt
der Server sie; ob ein altes Werkzeug `filter` und `view_id` annimmt, sagt die Version aus `ping` (einmal
je Gespräch).

Die fünf Werkzeuge `describe_lead_filters`, `count_leads`, `list_lead_views`, `save_lead_view` und
`delete_lead_view` arbeiten mit demselben Filter wie die Filterspalte der App: Ein Ausdruck wählt
genau die Leads, die die App mit diesem Filter zeigt. Das ist der richtige Weg, sobald eine Frage
oder Auswahl mehr braucht als Suchtext, ein Attribut und `in_campaign`, und immer, wenn nur eine
Zahl gefragt ist („wie viele …?“): zählen statt Seiten laden.

**Orte (`place`):** `global` ist die Lead-Datenbank des Workspaces (Standard), `campaign` der
Leads-Reiter einer Kampagne, `review` der Review einer Kampagne; die beiden letzten brauchen
`campaign_id`. Ein Filter gilt für seinen Ort: `search_leads`, `export_leads`,
`add_leads_to_campaign`, `mark_leads_contacted` und `bulk_set_lead_attributes` nehmen Filter und
Ansichten des Orts `global`, `list_leads`, `quote_lead_run` und `start_lead_run` die des Orts
`campaign` (`outreach-pipeline`). Am Ort `global` haben die Aufrufe keine Objekt-ID: `workspace`
nach der Workspace-Regel mitgeben. **Welcher Ort:** Fragt der Nutzer nach dem Bestand („wie viele
Leads habe ich in Wien?“), ist es `global`. Nennt er eine Kampagne („wie viele in Kampagne 80?“),
ist es `place="campaign"` mit `campaign_id`: Nur dort gibt es die Felder der Kampagne (Urteil,
Stand der Mail, offene Arbeit), und die Zahl zählt nur Leads dieser Kampagne. Geht es um die
Reiter des Reviews, `place="review"`. Der Katalog unterscheidet sich je Ort: `describe_lead_filters`
immer mit demselben `place` und derselben `campaign_id` lesen wie die Zählung danach.

**Ablauf:**

1. `describe_lead_filters(place, campaign_id)` lesen: Felder (etwa `location.city`, `list.id`,
   `lead.score`, `lead.created_at`, `contact.status`), die Operatoren je Feld und die festen Werte.
   Feldnamen, Operatoren und Werte kommen aus dieser Antwort, nie aus dem Gedächtnis.
2. Ausdruck bauen: `{"v":1,"where":[…],"search":"Text"}`. Eine Bedingung ist
   `{"field","op","values"}` für `in` und `not_in`, `{"field","op","value"}` für `eq`, `contains`,
   `starts_with`, `gte`, `lte`, `before`, `after`, `last_days` und ab MCP 4.61.0 `older_than_months` (1 bis 120), dazu `"to"` bei `between`, und nur
   `{"field","op"}` für `is_set` und `is_empty`. Alle Bedingungen in `where` gelten zusammen;
   `{"any":[…]}` gilt, wenn eine davon gilt. Der Wert `"__none__"` heißt „nicht gesetzt“. Mehrere
   positive Bedingungen auf Kampagnenfeldern gelten für dieselbe Kampagne; `not_in` auf ihnen
   schließt einen Lead aus, sobald irgendeine Kampagne im Bereich passt. `is_empty` trifft dagegen
   schon, wenn das Feld in einer Kampagne im Bereich leer ist: am Ort `global` deshalb mit
   `campaign.id` auf genau eine Kampagne eingrenzen.
3. Werte dynamischer Felder (im Katalog `dynamic: true`: Städte, Kategorien, Tags, Attribute) stehen
   nicht im Katalog, sondern an den Leads: `count_leads(…, facets=["location.city"])` listet sie mit
   Zahlen. Die Zahl je Wert zählt die Leads, die mit diesem Wert unter allen ANDEREN Bedingungen
   passen würden, genau wie die Spalte der App.
   - **Der Wert für den Filter ist der `key` der Facette, nicht das `label`.** Bei Städten ist der
     `key` klein geschrieben (`"baar"`), das `label` ist die Schreibweise für den Nutzer („Baar“).
     In `values` gehört immer der `key`; dem Nutzer zeigst du das `label`.
   - **Höchstens 50 Werte je dynamischem Feld.** Die Liste endet still nach den 50 Werten mit den
     meisten Leads (absteigend nach Zahl), die Antwort kennzeichnet das nicht. Kommen genau 50
     Werte, ist die Liste fast sicher unvollständig: nie als „alle Städte“ ausgeben und nie die
     Zahlen zu einer Gesamtzahl addieren (die Gesamtzahl ist `total`). Dem Nutzer sagen, dass es die
     50 häufigsten sind. Für „gibt es den Wert X?“ und für seltene Werte mit `value_search`
     nachfassen: Es sucht über die 50 hinaus nach Werten, die den Text enthalten (auch dort
     höchstens 50 Treffer). Felder mit festen Werten sind nicht begrenzt.
   - **Will der Nutzer wirklich alle Werte** („gib mir alle Städte“), geht das in Schritten:
     1. Die 50 häufigsten holen (`facets`) und ihre `key` merken.
     2. Den Rest messen: `count_leads` mit demselben Filter plus
        `{"field":"location.city","op":"not_in","values":[<die 50 keys>]}`. `total` ist dann die
        Zahl der Leads außerhalb der gesammelten Werte. Das blättert nicht: Die Facette desselben
        Felds zeigt weiter dieselben 50, weil sie unter allen ANDEREN Bedingungen zählt, die
        Bedingung auf dem eigenen Feld also übergeht. `not_in` liefert nur die Restzahl.
     3. Ist der Rest über 0, mit `value_search` und Teiltexten nachfassen (ohne die
        `not_in`-Bedingung), etwa Anfangsbuchstaben oder häufige Silben; kommen bei einem Teiltext
        wieder 50 Werte, ihn verlängern. Neue Werte zur Sammlung nehmen. Leads ohne Wert findet
        `value_search` nie: sie mit `"op":"in","values":["__none__"]` eigens zählen.
     4. **Abbruch:** Schritt 2 mit allen gesammelten `key` (und `"__none__"`; höchstens 500 Werte je
        Bedingung, mehr auf zwei Bedingungen verteilen) wiederholen, bis
        `total` 0 ist. Bei Feldern mit einem Wert je Lead (Stadt) heißt das zugleich: Die Summe der
        Zahlen aller gesammelten Werte plus die Leads ohne Wert ist das `total` des Filters. Bei
        Feldern mit mehreren Werten je Lead (Tags) gilt nur die Restzahl 0, die Summe liegt dort
        über `total`.
     Das kostet viele Aufrufe. **Grenze:** Ist der Rest nach Schritt 2 größer als 200 Leads oder
     ist er nach zehn Aufrufen mit `value_search` nicht bei 0, nicht weitersuchen, sondern dem
     Nutzer sagen, wie viele Werte und Leads erfasst sind und wie viele Leads fehlen, und den
     Export anbieten (`export_leads(format="csv", filter=…)` für den Bestand, `outreach-export`
     für eine Kampagne): Dort steht der Ort in einer Spalte, die vollständige Liste entsteht dann
     aus der Datei. Die unvollständige Liste nie als vollständig ausgeben.
   - **Gleichstand bei „die meisten“:** Liegen zwei Werte vorn gleichauf, beide mit ihrer Zahl
     nennen und den Nutzer wählen lassen, nicht selbst einen nehmen. Dazu sagen, was gezählt ist:
     `count_leads` zählt alle Leads des Orts, die der Filter trifft, nicht nur die mit offener
     Arbeit. Ist „die meisten, für die noch etwas zu tun ist“ gemeint, die Bedingung `run.open_work`
     (Ort `campaign`) in den Filter nehmen und neu zählen; im Zweifel nachfragen.
   - **`"__none__"` bei dynamischen Feldern:** Der Katalog führt den Wert dort nicht als Option, er
     gilt trotzdem: `{"field":"location.city","op":"in","values":["__none__"]}` trifft die Leads
     ohne Ort. `total: 0` heißt dann, jeder Lead hat einen Ort, nicht, dass der Wert ungültig wäre.
   - **„Leads ohne E-Mail“ sind je nach Frage ein anderes Feld:**

     | Der Nutzer meint … | Bedingung |
     |---|---|
     | ohne E-Mail importiert (die Adresse des Leads selbst ist leer, auch wenn die Recherche später eine gefunden hat) | `lead.email` mit `is_empty` |
     | hat gerade keine Adresse, an die eine Mail gehen könnte (weder importiert noch gefunden) | `contact.sending_address` mit `is_empty` (mit `is_set`: hat eine) |
     | die Suche läuft noch bzw. steht noch aus (keine Adresse, Recherche nicht abgeschlossen) | `contact.email_state` `in` `["searching"]` |
     | nicht gefunden (keine Adresse, Recherche abgeschlossen; diese Leads bekommen nie eine Mail) | `contact.email_state` `in` `["not_found"]` |
     | nicht anschreibbar, mit Grund | `contact.send_block` `in` `["no_address"]` (keine Adresse), `["foreign_address"]` (die Adresse ist als fremd gesperrt, derselbe Grund wie `foreign_address` im Lauf), `["invalid_address"]` (das Postfach existiert laut Prüfung nicht), ab MCP 4.129.0 `["blocked_address"]` (die Adresse gehört zu einem anderen, gesperrten Lead), ab MCP 4.142.0 `["person_changed"]` (die Mail wartet nach einem neuen Ansprechpartner, `outreach-verify`); `["__none__"]` heißt: von der Adresse her darf eine Mail raus |
     | gesperrt, darf nie angeschrieben werden (Abmeldung, Bounce, Sperre) | `contact.status` `in` `["do_not_contact"]`. Das ist ein eigener Grund und steht nicht in `contact.send_block`: Für „alle, die ich nicht anschreiben kann“ beide Bedingungen in einem `{"any":[…]}` verbinden und bei `contact.status` auch `exported_to_instantly`, `contacted`, `replied` und `opportunity` nennen: Schon Angeschriebene bekommen ebenfalls keine neue Mail |

     `contact.email_state` `present` ist dasselbe wie `contact.sending_address` `is_set`. Ob ein
     Feld am gewählten Ort vorkommt und welche Werte es dort hat, sagt `describe_lead_filters`.
4. **Zählen, bevor etwas geschieht:** `count_leads(place, campaign_id, filter, view_id)` gibt
   `total` und den angewandten Ausdruck zurück. Die Zahl dem Nutzer nennen, bevor ein Filter in ein
   Werkzeug geht, das schreibt, exportiert oder einen Lauf anbietet.
   Dabei den zurückgegebenen `filter` ansehen: Ein falscher Schlüssel (etwa `conditions` statt `where`) wird ohne Fehler
   übergangen, und Zählung, Suche und Export treffen dann alle Leads.
5. Den Ausdruck als `filter` an das Werkzeug geben, oder eine Ansicht als `view_id`; beides
   zusammen heißt, der Filter engt die Ansicht weiter ein. Trägt die Ansicht eine Suche und der
   Filter eine andere, lehnt der Server ab (`validation_failed`): `filter.search` weglassen oder
   ohne `view_id` aufrufen.

**Ansichten:** `list_lead_views` nennt je Ansicht `id`, `name`, `system`, `workQueue`, Filter und
Sortierung; dieselbe Liste steht unter `views` in `describe_lead_filters`. Systemansichten haben
einen Schlüssel als `id`: am Ort `global` `all`, `not_contacted`, `research_failed`,
`interest_shown`, in manchen Konten auch `recontactable` (erneut anschreibbar, nur hier); am Ort `campaign` neben den ersten vier `mail_queue` (wartet auf die Mail), `awaiting_approval`
und `qualified_unresearched`; am Ort `review` die Reiter `review_open`, `review_approved`,
`review_exported`, `review_rejected`. Welche davon die App als Arbeitsvorrat führt, sagt
`workQueue: true` (`research_failed`, `awaiting_approval`, `interest_shown`,
`qualified_unresearched`); `all`, `not_contacted` und `mail_queue` sind Ansichten, kein
Arbeitsvorrat. Die Liste nicht aus dem Gedächtnis nennen, sondern aus der Antwort. Gespeicherte
Ansichten haben eine Nummer als Zeichenkette (eine Zahl geht auch). `createdBy` nennt, wer sie gespeichert hat; es ist `null`, wenn
diese Person ihr Konto gelöscht hat, die Ansicht bleibt dann beim Workspace. Mit `with_counts=true`
trägt jede Ansicht `count`; eine Ansicht, die ein gelöschtes Feld oder eine gelöschte Liste nennt,
meldet stattdessen `count_error`, die übrigen zählen trotzdem. Am Ort `review` ist eine
Systemansicht ein Reiter wie in der App: Die Zahlen je Wert zählen dann innerhalb des Reiters.

**Speichern und Löschen (schreibt, `leads:write`):** Eine Ansicht nur speichern, wenn der Nutzer
das will, etwa weil er dieselbe Auswahl in der App oder in späteren Gesprächen wieder braucht; für
eine einmalige Frage reicht der Ausdruck. Vorher mit `count_leads` zählen und dem Nutzer Zahl, Name,
Ort und Sichtbarkeit nennen, dann auf sein Ja warten, wie vor jedem Schreiben; hat er Name und
Sichtbarkeit selbst so genannt und die Zahl stimmt mit seiner Erwartung überein, gilt sein Auftrag
als Ja. Trifft der Filter 0 Leads, das vor dem Speichern sagen und fragen, ob er die leere Ansicht
trotzdem will: Der Server legt sie ohne Hinweis an. Die Antwort trägt nur `id`, `name` und
`workspace`, keinen Filter und keine Zahl: nach dem Speichern mit
`list_lead_views(place, campaign_id, with_counts=true)` bestätigen, dass die Ansicht mit dem
erwarteten Filter und der erwarteten Zahl dasteht, und dem Nutzer die `id` nennen. Sichtbarkeit: `visibility` `personal` (Standard, nur der Nutzer) oder `workspace` (alle im
Workspace sehen sie; nur auf ausdrücklichen Wunsch). `sort_by` und `sort_direction` sind optional;
eine Kampagnen-Ansicht wird in jeder Kampagne angeboten. Mit `view_id` ersetzt `save_lead_view`
eine gespeicherte Ansicht statt eine neue anzulegen, und zwar ganz: Ohne `filter` zeigt sie danach alle
Leads, ohne `visibility` wird eine geteilte persönlich. Vorher lesen, zeigen, was ersetzt wird, und alle
Werte mitgeben. Ändern und löschen darf nur, wer sie angelegt hat, eine geteilte auch ein Admin des
Workspaces (`forbidden`).
`delete_lead_view(view_id)` nur nach Bestätigung; die Leads bleiben unberührt, die Ansicht ist weg,
auch für alle anderen, wenn sie für den Workspace galt.

**Schreiben mit Filter:** `add_leads_to_campaign`, `mark_leads_contacted` und
`bulk_set_lead_attributes` nehmen `filter`/`view_id` statt `lead_ids` (nie beides). Der Server
schneidet dabei nie ab: Mehr als 1000 Treffer lehnt er mit `limit_reached` ab, einen Filter ohne
Bedingung mit `validation_failed`, null Treffer mit `no_leads_matched`. Bei mehr als 1000 den
Filter enger fassen (etwa nach `list.id` oder `lead.created_at`) und in mehreren Aufrufen arbeiten.
`mark_leads_contacted` schreibt sofort, ohne Vorschau. `source` immer mitgeben, sonst überschreibt der Server die
Herkunft mit „mcp“. `status="not_contacted"` macht Leads wieder anschreibbar und braucht ein eigenes Ja
und `confirm_reset=true`. Kein Status stoppt eine laufende Sequenz in Instantly (`outreach-launch`, Phase 6). Nennt
die Antwort `removal_jobs` (ab MCP 4.112.0), jeden Job mit `get_job_status` prüfen: Scheitert er oder
nennt `execution.progress_message` eine Zahl gebliebener Leads, können sie weiter Mails bekommen. Namen nennt der Job nicht: alle Leads des Aufrufs in Instantly nachsehen und dort von Hand entfernen.

**Wann der alte Weg bleibt:** Eine ganze Liste in eine Kampagne schieben geht weiter mit `list_id`.
Ein Lead nach Name, Adresse oder Domain finden: `search_leads` mit `query`; eine Adresse,
die erst die Recherche gefunden hat, nur mit `filter={"v":1,"search":"<Adresse>"}`. Dubletten vor einem
Import prüfen: `check_leads_exist`. Der Abgleichsindex vor einem Scrape: `export_leads(format="index")`.

**Fehler:** `validation_failed: <Grund> at filter.<Pfad>` (bei einer Ansicht `at view_id.<Pfad>`)
nennt die Stelle im Ausdruck: mit `describe_lead_filters` korrigieren. `not_found`: unbekannte,
gelöschte oder fremde Ansicht, oder eine Systemansicht, wo eine gespeicherte verlangt ist.
`campaign_not_found`: unbekannte oder fremde Kampagne. `forbidden`: die Ansicht gehört jemand
anderem.

**Ältere Server:** Fehlt `describe_lead_filters` in der Tool-Liste (`ping` unter 4.32.0), gibt es
weder Filter-Ausdruck noch Ansichten, und die Werkzeuge kennen `filter` und `view_id` nicht: nie
mitschicken, ein älterer Server würde sie ohne Fehler übergehen und ohne Filter arbeiten. Dort
gelten die Wege aus der Tabelle oben: `search_leads` mit seinen eigenen Filtern, für Kampagnen
`list_leads` im Listen-Modus, zählen über `total` der Antwort.

## Löschregeln (dem Nutzer VOR dem Löschen erklären)

- Ohne `delete_leads`: nur die Klammer verschwindet, jeder Lead bleibt.
- Mit `delete_leads=true`: Ab MCP 4.122.0 erst ohne `confirm_delete` aufrufen, das ist eine Vorschau (`leads`, `deletable`,
  `kept`) und löscht nichts, außer die Liste ist leer, dann ist sie sofort weg. Die Zahlen zeigen und erst nach einem
  ausdrücklichen Ja mit `confirm_delete=true` wiederholen. Ältere Server antworten dort mit `confirmation_required` und
  haben keine Vorschau: `total` und Zähler aus `get_list` zeigen, dann fragen. Gelöscht werden NUR Leads, die nie
  kontaktiert oder exportiert wurden, in keiner Kampagne und in keiner anderen Liste sind und keinen
  laufenden Job und keine offene E-Mail-Suche haben. Alles andere wird entkoppelt. Der Report nennt
  beide Zahlen. Auch Leads, die schon vor dem Import im Bestand waren,
  gehen mit, wenn nichts davon sie schützt: das vorher sagen. Das ist das Undo für Test-Importe und gibt die Plätze
  im Lead-Limit des Accounts sofort frei (`get_credit_balance.account.free_slots`); schon gebuchte
  Credits für gelöschte Leads werden nicht erstattet.
- Einzelne Leads löschen geht mit `delete_leads(lead_ids)` (bis 1.000), wenn `ping.features` `lead_delete`
  nennt (ab MCP 4.74.0): erst ohne `confirm_delete` aufrufen, die Vorschau zeigen, nach ausdrücklichem Ja mit
  `confirm_delete=true`. Anders als `delete_list` nimmt es auch angeschriebene Leads und Leads in Kampagnen
  mit, samt Recherche und Kontaktstatus: Wieder importiert gelten sie als neu und können erneut
  angeschrieben werden. Wer nie mehr Post bekommen soll, wird gesperrt statt gelöscht (`do_not_contact`
  bleibt beim Löschen stehen). In Instantly bleiben die Leads und bekommen dort weiter Mails.
  Deshalb Leads, die schon in Instantly sind, zuerst dort entfernen lassen und erst dann hier löschen: Antworten und
  Abmeldungen gelöschter Leads kommen in DealSupply nicht mehr an.
- Löschen ist endgültig — immer erst `get_list` zeigen, dann die ausdrückliche Bestätigung des
  Nutzers einholen, dann löschen.
- Fehler `lead_mutation_busy` (bei `delete_list` ab MCP 4.16.0, bei `add_leads_to_campaign` schon
  früher): Eine andere Änderung an den Leads läuft gerade (z. B. ein Import). Es wurde nichts gelöscht
  bzw. verlinkt; einmal kurz warten und denselben Aufruf wiederholen.

## Typische Abläufe

**„Zeig mir meine Listen"** → `list_lists` (ohne `limit` nur 25 Listen, höchstens 100; bei `remaining` über 0 mit `offset` weiterlesen) → kompakte Tabelle (Name, total/in Kampagnen/kontaktiert,
Herkunft, Datum).

**„Sind die schon im Bestand?" (vor einem Import)** → E-Mails sammeln, für Zeilen ohne E-Mail die
Domains → `check_leads_exist` → Zusammenfassung: X neu, Y bekannt (E-Mail-Treffer und
für Zeilen ohne E-Mail die Domain-Treffer mit `match_kind: website_identity`, der Import verlinkt sie nur; bei
`matched_via` `secondary` oder `second_person` kann er je nach Stand des Servers ohne dieselbe Website in der Zeile trotzdem einen neuen Lead anlegen), Z do_not_contact (namentlich, und diese Zeilen vor dem
Import herausnehmen: Vor MCP 4.126.0 kann der Import bei einem Treffer über eine weitere Adresse oder Person 2 sonst einen
neuen, anschreibbaren Lead anlegen, danach hält er die Zeile auf und zählt sie in `blocked`), W „Firma bekannt“ (Warnung). Vor einem Import auch für Zeilen mit E-Mail die
Firmendomain prüfen: Eine Adresse, die bei einer gesperrten Firma nur im Kontaktprofil steht, findet auf manchen Servern nur die Domain.

**„Gib mir den Abgleichsindex"** → `export_leads(format="index")` → bei `remaining` über 0 mit höherem `offset` weiterholen (höchstens 10.000 Leads je Aufruf) → als Datei speichern —
damit gleicht der Nutzer die extern gescrapten Ergebnisse lokal ab, bevor Anreicherung oder Verifizierung Geld kostet.

**„Wie viele Leads aus Wien sind noch in keiner Kampagne?“** (ab MCP 4.32.0, Bestand) →
`describe_lead_filters(place="global")` → Ausdruck bauen (Stadt als `key`, also `"wien"`) →
`count_leads(place="global", filter=…)` → die Zahl nennen. Erst wenn
der Nutzer die Leads sehen oder nutzen will, `search_leads(filter=…)`, `export_leads(filter=…)` oder
`add_leads_to_campaign(campaign_id, filter=…)` mit demselben Ausdruck.

**„Welche Städte habe ich im Bestand?“** (ab MCP 4.32.0) →
`count_leads(place="global", facets=["location.city"])` → die Werte (`label`) mit Zahlen als kurze
Liste. Kommen 50 Werte, sind es nur die 50 häufigsten: das sagen und für einen bestimmten Ort mit
`value_search` nachfassen.

**„Wie viele Leads der Kampagne 80 sind aus Wien und warten auf die Freigabe?“** (ab MCP 4.32.0,
Kampagne) → `describe_lead_filters(place="campaign", campaign_id=80)` →
`count_leads(place="campaign", campaign_id=80, view_id="awaiting_approval", filter={"v":1,"where":[{"field":"location.city","op":"in","values":["wien"]}]})`
→ die Zahl nennen. Ohne `place="campaign"` zählte der Aufruf den ganzen Bestand.

**„Aus welcher Stadt hat Kampagne 80 die meisten Leads?“** →
`count_leads(place="campaign", campaign_id=80, facets=["location.city"])` → der erste Wert; bei
Gleichstand beide nennen. Gezählt sind alle Leads der Kampagne, nicht nur die mit offener Arbeit.

**„Schieb Liste X in Kampagne Y"** → erst `get_list` (Zahlen + kontaktiert-Anteil zeigen) →
Bestätigung → `add_leads_to_campaign(campaign_id, list_id)` → Report (added / already / dnc-skipped).
Bei > 1000 Leads in der Liste: IDs paginiert holen (`get_list` mit limit max. 200 oder `export_leads(format="json", list_id=…, limit=1000, offset hochzählen)`), je 1000 als
`lead_ids`-Chunk verlinken, Reports aufsummieren — `list_id` direkt würde `limit_reached` werfen.
Bei Teilfehlern erledigte Pakete und offene IDs trennen, unklare Mitgliedschaften mit `get_list` prüfen. Die Verknüpfung endet mit dem Report. Nur bei eigenem Laufauftrag zu `outreach-pipeline` wechseln, vor `start_lead_run` den Stand mit `list_lead_runs(active_only=true)` prüfen. `quote_lead_run` vorlegen und vor dem Start die Zustimmung zum konkreten Angebot abwarten.

## Grenzen (ehrlich benennen)

Kein Listen-Merge. Eine Liste umbenennen oder ihre Herkunft ändern geht nur in der App. Eine Liste ist eine
feste Klammer; eine Auswahl nach Regeln, die sich mit dem Bestand ändert, ist ab MCP 4.32.0 eine
gespeicherte Ansicht (`save_lead_view`), auf älteren Servern gibt es sie nicht. Wer eine feste
Liste aus einer Auswahl braucht: neu zusammenstellen (`search_leads` + `import_leads` mit `list_id`
verlinkt Bestands-Leads ohne Duplikate). Das gilt nur für Leads mit E-Mail und für Firmen mit eigener
Website. Leads aus der Personensuche ohne E-Mail (`personKey` gesetzt) nie so übernehmen: Es entstünden
neue Firmen-Leads, die Plätze belegen. Für sie eine Ansicht speichern. Betriebe ohne E-Mail und Website nur
mit ihrer Place ID (`place_id`).
