# Die gemeinsame Tabelle

Fehlt `get_table`, siehe „Ohne gemeinsame Tabelle“ in `grenzen.md`.

**Adresse:** `"list:12"`, `"campaign:7"` (keine Hilfsliste) oder `"all"` (außerhalb des Standards mit `workspace`).

**Auswahl immer ausdrücklich:**

- einzelne: `{"lead_ids": [259, 260], "count": 2}`, höchstens 200
- ein Filter: `{"filter": {…}}`, Felder vorher mit `describe_lead_filters` lesen
- alle: `{"all": true}`, nur wenn der Nutzer alle meint

**„Die markierten“ siehst du nicht.** Der Nutzer drückt über der Tabelle „Markierte für deine KI kopieren“ und fügt den Text ein. Nie raten, nie alle nehmen.

## Lesen

```json
{"tool": "get_table", "arguments": {"table": "list:12"}}
```

- Vor Rücknahme `get_table_changes` prüfen: `cells_in_all` und `leads_in_all` zählen über diese Tabelle hinaus.
- `columns`: Spalten und Füllstand, `rows`: Werte, `fills`: Suchen, `person_changes`: letzte Änderungen des Nutzers.
- `states` und `columns_without_values` prüfen. Private, ungeprüfte und fehlende Werte: `grenzen.md` lesen, nicht als Lücke behandeln.
- `details: true`: Herkunft, Seite und mit `as_found` der Originalwortlaut.

## Lücken füllen: ein Angebot, ein Ja

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"all": true}}}
```

Angebot: kostenlos, 24 Stunden gültig. `present` zuerst: kostenlose Übernahme per `edit_table` und `use_as` anbieten, nach dem Ja übernehmen, neu kalkulieren.

| Suche | Füllt | Bezahlt wird |
|---|---|---|
| Websites prüfen | Shop- und Website-System, Karriereseite, Profile. Leer = „nicht erkannt“ | nichts |
| Telefon | Telefonnummer der Firma | je Nummer, die Google nennt. Von der Website kostenlos, ohne Fund nichts |
| Direkte Nummer | Handy, Durchwahl der Person | je Treffer |
| Ansprechpartner und Position | wer die Firma führt, oder die Rolle aus `contact_role` | je gefundener Person |
| E-Mail des Ansprechpartners | bestätigte Adresse genau dieser Person | je bestätigter Adresse |
| Firmendaten | Mitarbeiterzahl, Branche, LinkedIn-Seite | je Lead mit neuer Angabe |
| Google-Bewertung | Note, Zahl der Bewertungen | je gefundener Bewertung |
| Wirbt gerade | Werbung bei Google und Meta | je Firma, auch ohne Anzeigen |

Preise nie aus dieser Tabelle ableiten. Fehlt dort eine Suche, zuerst `unavailable` lesen. `suggested: false` ist nicht gewählt. `costly`: über 1 Credit pro Lead. `unsure`: Angaben wie die Firmengröße sind unzuverlässig. `unsearched`: Lücken ohne Suche. Nicht automatisch hinzunehmen. Auf Wunsch gezielt neu anbieten, auch bei `with_sorted_out` für Aussortierte oder `without_steps` zum Auslassen einzelner Schritte.

1. `columns`: Adressen aus `get_table` wie `["lead:phone"]`. `searches`: Schlüssel aus dem Angebot.
2. `contact_role` immer setzen, sonst gilt die letzte Rolle. Für die Leitung `management`. Nur ohne Ansprechpartner.
3. Leadzahl, erste Namen, je Suche `pays.text` und insgesamt `max_credits` nennen. `miss_costs`: auch ohne Fund Kosten. `spending`: bisherige Kosten.
4. `options`: weitere Leads, etwa mit Sammeladresse, nur auf Wunsch mit `key` neu anbieten. `mails`: Folgen für fertige Mails.
5. Probe anbieten, wenn `test` da ist: `test_leads` erklären, `test.max_credits` nennen. Keine Pflichtprobe. Ist nichts vorgeschlagen, erst die gewünschten Suchen neu anbieten.
6. **Nach dem Ja starten:**

```json
{"tool": "start_table_fill", "arguments": {"offer_id": "<id aus dem Angebot>", "approved_max_credits": 2.5, "mode": "test"}}
```

- `mode`: `all`, `test` oder `affordable`. `approved_max_credits`: jeweilige `max_credits`, auch 0. Für `first` und `leads` zwingend „Unterbrechungen“ in `verarbeitung.md` lesen.
- **Ein Ja deckt genau einen Start.** Ein früheres gilt nur, solange du es hier noch siehst, höchstens 24 Stunden danach, wenn es Zweck, Leads (Auswahl oder Höchstzahl) und Höchstbetrag nennt und das Angebot in allen dreien darin liegt. Je Schritt mit eigenem Betrag ein Start. Probe und Rest eines Angebots sind ein Start. Neues Ja für Ersatz, mehr Leads, mehr Geld, zweiten Versuch; ebenso ein anderer Lead, auch zum gleichen Preis.
- Nach einem Teil Ergebnis und `rest` zeigen. `rest.id` mit `rest.max_credits` nur starten, wenn das Ja den Rest mit abdeckt.
- Die E-Mail-Suche sucht den Ansprechpartner mit, wo er fehlt. Regeln: `listenqualitaet.md`.
- `offer_changed`, `offer_expired`, `insufficient_credits`: nichts gekauft. Für das neue Angebot gilt dieselbe Prüfung. Bei `campaign_writing` vor Kontakt- und E-Mail-Suche das Schreiben abwarten.
- **Noch einmal suchen kostet wieder,** wenn dafür neu eingekauft wird. Von Hand geleerte Zellen nur auf Wunsch (`lead_ids`, dann `options`).

**Stand:** `control_table_fill` mit `fill_id` ohne `action`. `pause` oder endgültig `end`: vorher Kosten für `on_their_way` nennen. `resume` nur mit neuem Ja und `approved_max_credits` laut `verarbeitung.md`. `amount_changed`: neuer Stand, neues Ja. `filing`: schon bezahlt, nicht erneut kaufen. `outcome: "not_found"` nennt die Leads.

**Ergebnis ehrlich zählen:** `written` steht in der Tabelle. `proposed` wartet auf die Entscheidung des Nutzers. `not_found`: gesucht, nichts gefunden, ruht meist 30 Tage. `unreachable`: Die Quelle war gestört, kostet nichts, gleich wiederholbar.

## Eine Angabe, für die es keine Suche gibt

1. `search_data_tools` in kurzen Aufgabenwörtern fragen, `get_data_tool` lesen.
2. Ein eigenes Angebot. Beispiel nach Ja zur Grenze je Lead:

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"lead_ids": [259, 260], "count": 2}, "source": {"tool_id": "<Kennung aus search_data_tools>", "inputs": {"domain": "{{lead.domain}}"}, "columns": [{"path": "<Weg aus der Antwort>", "name": "Follower"}], "max_credits_per_lead": 1}}}
```

- Platzhalter: `{{lead.domain}}`, volle Adresse `{{lead.website}}`, `{{lead.company}}`, `{{lead.city}}`, `{{lead.email}}`, `{{lead.person_name}}`, `{{lead.instagram}}`, `{{lead.instagram_name}}` (Profilname), `{{lead.linkedin}}`, eigene Spalte `{{lead.attr.<Spalte>}}`.
- `max_credits_per_lead` nur nach Ja zum Betrag setzen. Auch bis 2 Credits gilt vor dem Kauf: Preis nennen, Ja abwarten.
- **`path` nie raten.** Erst nach Preis und Ja `run_data_tool` für einen Lead, vollen Weg aus der Antwort übernehmen. Nur nach Ja zur Spalte fünf testen.
- Alles leer: nicht weiterkaufen, Antwort kostenlos nachlesen, Weg berichtigen.

Geht `source` nicht, bleibt `apply_data_tool` (`datenkatalog.md`).

## Selbst eintragen

```json
{"tool": "add_table_rows", "arguments": {"table": "list:12", "rows": [{"website": "duftgarten.example", "company": "Duftgarten", "city": "Hamburg", "source": "https://duftgarten.example/impressum"}]}}
```

- Kostenlos, bis 200, je Zeile Website, E-Mail oder Google-Place-ID, genau aus der Quelle.
- Treffer einer Websuche per Nummer: `hits: {"batch": "<stapel>", "pick": [1001, 3007]}`, dazu `values` mit dem Firmennamen.
- `blocked`, `removed_by_person` und wartende Leads nennen, nie neu senden (`verarbeitung.md`).
- Eine neue Spalte legt `edit_table` an: `changes: [{"add": {"name": "Zimmer", "format": "number"}}]`.

```json
{"tool": "write_table_cells", "arguments": {"table": "list:12", "cells": [{"lead_id": 259, "column": "Zimmer", "value": 42, "source": "https://hotel.example/ueber-uns"}]}}
```

- `contact:role` in `cells` mit `person` (genauer Name), außer derselbe Aufruf trägt die Person ein. Bei Wechsel nicht überschreiben. Mit `selection` nur leeren. Nur bekannte Felder. Bei `mails_affected` siehe `grenzen.md`.
- Je Wert die Seite in `source` nennen. Ohne Beleg nichts eintragen. **Vor dem Leeren immer fragen.** `value: null` erst nach Ja zu genau diesen Zellen. Zum Ersetzen oder Leeren `cells` mit `expected` aus der aktuellen `rev` verwenden (`get_table` mit `details`). Hat sich der Wert geändert, neu fragen.
- Gesuchtes gleich eintragen: `listenqualitaet.md`.

## Was dem Nutzer gehört

- **Von Hand Eingetragenes bleibt stehen.** Vorschläge („Bitte prüfen“, `left`) nennen. Entscheiden kann nur der Nutzer. Werte aus seiner Datei, die du geladen hast, nur nach Ja ersetzen.
- **`paused_by_person`:** Der Nutzer hat dich angehalten. Hör auf, sag es und such keinen anderen Weg.
- **Rücknahme:** Umfang prüfen und Ja abwarten, bevor du `undo_table_change` mit `change_id` aufrufst. Das kann sofort wirken. Mit `cells` nur die bestätigten Zellen, sonst der ganze Eintrag. Gelöschte Spalten kommen ohne Vorschau als Ganzes zurück. Bei Vorschau `here`, `in_all`, `tables` nennen, erst nach erneutem Ja `confirm: true`. Kosten und Versand bleiben.
- **Aus der Liste nehmen:** `remove_table_rows` nur auf Wunsch. Der Lead bleibt. Bei eigenen Einträgen der Person vorher fragen. Nie stattdessen `delete_leads`. Umbenennen: `edit_table` mit `name`.
- **`delete` und `use_as` nur nach ausdrücklichem Ja zu genau dieser Spalte,** auch bei eigenen: in `edit_table` die feste Adresse aus `get_table` nehmen, nie den Namen. Löschen betrifft alle Tabellen. Erst ohne `confirm`, Folgen erklären, warten. „Räum auf“ genügt nie. Erst nach Ja dieselbe Adresse, Beispiel `{"delete": {"column": "field:43", "confirm": true}}`. Bei Handarbeit nicht löschen; nur auf Wunsch mit `hide` ausblenden. Bei Formatwechsel die Folgen aus `next` nennen.
- **Spaltennamen:** Steht ein neuer Name unter `existed`, gibt es die Spalte schon. Bedeutet sie etwas anderes, eindeutig benennen.

## Export zum Telefonieren und andere Dateien

Zum Anrufen zuerst `get_table` mit `details: true` lesen, besonders bei `dial_in_details`. Nur `dial` derselben Zelle vorschlagen. Bei `no_call` kein Anruf. `call_note` vorab sagen. Dateien: `grenzen.md`.

## Weiter in die Kampagne

`add_leads_to_campaign` mit bestätigten Leads startet nichts. `create_list` nur bei passendem Schema mit `table` und `selection`.

Steht `set_agent_source` in deiner Werkzeugliste, kann ein Agent je Lead den Katalog fragen. Zuweisen ist gratis, Kosten laut Laufangebot (`outreach-pipeline`).
