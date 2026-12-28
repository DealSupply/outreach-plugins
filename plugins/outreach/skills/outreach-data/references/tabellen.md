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

- `columns`: Spalten und Füllstand, `rows`: Werte, `fills`: Suchen, `person_changes`: letzte Änderungen des Nutzers.
- `states`, Grund einer leeren Zelle: nichts gefunden, nicht erreichbar, gesperrt. Ohne Grund: nie gesucht.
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
2. Als Spalte anbieten, immer allein in einem Angebot:

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"lead_ids": [259, 260], "count": 2}, "source": {"tool_id": "<Kennung aus search_data_tools>", "inputs": {"domain": "{{lead.domain}}"}, "columns": [{"path": "<Weg aus der Antwort>", "name": "Follower"}], "max_credits_per_lead": 1}}}
```

- Platzhalter: `{{lead.domain}}`, volle Adresse `{{lead.website}}`, `{{lead.company}}`, `{{lead.city}}`, `{{lead.email}}`, `{{lead.person_name}}`, `{{lead.instagram}}`, `{{lead.instagram_name}}` (Profilname), `{{lead.linkedin}}`, eigene Spalte `{{lead.attr.<Spalte>}}`.
- `max_credits_per_lead` klein halten, ohne Ja höchstens 2.
- **`path` nie raten,** sonst zahlt er für leere Zellen. Erst einen Lead mit `run_data_tool` abrufen (eigener Schritt im Plan) und den vollen Weg aus der Antwort nehmen, etwa `tasks.0.result.0.rank`. In der Tabelle kostet sie nicht noch einmal. Dann fünf testen.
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

- Nenne je Wert in `source` seine Seite. Gelesenes ohne Seite bleibt leer. Falsches leerst du mit `null`.
- **Gesuchtes gleich eintragen:** „Eintragen und zeigen“ in `listenqualitaet.md`.

## Was dem Nutzer gehört

- **Von Hand Eingetragenes bleibt stehen,** deiner wartet als „Bitte prüfen“ daneben. Entscheiden kann nur der Nutzer in der App. Sag ihm, welche (`left`). **Werte aus seiner Datei,** von dir geladen, sind ungeschützt: nur nach Ja ersetzen.
- **`paused_by_person`:** Der Nutzer hat dich angehalten. Hör auf, sag es und such keinen anderen Weg.
- **Eigene Fehler:** `undo_table_change` mit der `change_id`. Credits und versendete Mails kommen nicht zurück.
- **Aus der Liste nehmen:** `remove_table_rows`. Der Lead bleibt, zurück mit `undo_table_change`. `delete_leads` ist kein Ersatz. Hat der Nutzer dort selbst etwas eingetragen, vorher fragen. **Umbenennen:** `edit_table` mit `name`.
- **`delete` und `use_as` nur nach ausdrücklichem Ja zu genau dieser Spalte,** auch bei eigenen: erst ohne `confirm`, alle Folgen nennen, warten. „Räum auf“ genügt nie, sonst `hide`. Dann `{"delete": {"column": "Notiz alt", "confirm": true}}`.
- **Spaltennamen:** Steht ein neuer Name unter `existed`, gibt es die Spalte schon. Bedeutet sie etwas anderes, eindeutig benennen.

## Export zum Telefonieren und andere Dateien

```json
{"tool": "export_table", "arguments": {"table": "list:12", "selection": {"all": true}, "purpose": "calling"}}
```

- **So heißen sie:** „Export zum Telefonieren“, „Tabelle als Datei“, „Zum Anschreiben“, „Für dein CRM“. „Anrufliste“ meint den ersten.
- Der Export zum Telefonieren enthält Firma, Ansprechpartner, Position, Telefon, Art der Nummer und einen Satz, wie man anruft. Leads ohne Nummer und gesperrte fehlen: Nenne die Zahlen aus `left_out`.
- `get_lead_export(export_id)` lesen, bis `ready`, dann `download_url` aus der Antwort von `export_table` geben. Er gilt 24 Stunden.
- Er kommt als Excel, `writing` und `for_crm` als CSV. Ohne `purpose` kommt die Tabelle, wie sie zu sehen ist. `writing` ist für ein Versandwerkzeug, `for_crm` für ein CRM, beide nicht für eine Kampagne.
- Bei `writing` frühere Empfänger (`in_earlier_file`) nur auf Wunsch per `include_earlier` einschließen. Mailtexte: `outreach-export`.

## Weiter in die Kampagne

`add_leads_to_campaign` mit bestätigten Leads startet nichts. `create_list` nur bei passendem Schema mit `table` und `selection`.

Steht `set_agent_source` in deiner Werkzeugliste, kann ein Agent je Lead den Katalog fragen. Zuweisen ist gratis, Kosten laut Laufangebot (`outreach-pipeline`).
