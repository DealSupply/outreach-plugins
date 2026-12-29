# Die gemeinsame Tabelle

Was du schreibst, sieht der Nutzer sofort. Fehlt `get_table`, nimm „Ohne gemeinsame Tabelle“ in `grenzen.md`.

**Adresse der Tabelle** in jedem Aufruf: `"list:12"`, `"campaign:7"` oder `"all"`. In einer Kampagne brauchst du keine Hilfsliste. Nur `"all"` braucht zusätzlich `workspace`, wenn es nicht der Standard ist. Sonst triffst du falsche Leads.

**Welche Leads gemeint sind,** sagst du immer ausdrücklich:

- einzelne: `{"lead_ids": [259, 260], "count": 2}`, höchstens 200
- ein Filter: `{"filter": {…}}`, Felder vorher mit `describe_lead_filters` lesen
- alle: `{"all": true}`, nur wenn der Nutzer alle meint

**„Die markierten“ siehst du nicht.** Der Nutzer drückt über der Tabelle „Markierte für deine KI kopieren“ und fügt den Text ein. Nie raten, nie alle nehmen.

## Lesen

```json
{"tool": "get_table", "arguments": {"table": "list:12"}}
```

- `columns` zeigt jede Spalte mit Füllstand, `rows` die Werte, `fills` laufende Suchen, `person_changes` die letzten Änderungen des Nutzers.
- `states`, Grund einer leeren Zelle: nichts gefunden, nicht erreichbar, gesperrt. Ohne Grund: nie gesucht.
- `details: true` zeigt Herkunft und Seite eines Werts.

## Lücken füllen: ein Angebot, ein Ja

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"all": true}}}
```

Das Angebot ist kostenlos und gilt 24 Stunden, je Suche eine Zeile.

| Suche | Füllt | Bezahlt wird |
|---|---|---|
| Websites prüfen | Shop-System, Website-System, Karriereseite, Profile | nichts |
| Telefon | Telefonnummer der Firma | je gesuchtem Lead, auch ohne Treffer |
| Direkte Nummer | Handy, Durchwahl der Person | je Treffer |
| Ansprechpartner und Position | wer die Firma führt, oder die Rolle aus `contact_role` | je gefundener Person |
| E-Mail des Ansprechpartners | bestätigte Adresse genau dieser Person | je bestätigter Adresse |
| Firmendaten | Mitarbeiterzahl, Branche, LinkedIn-Seite in einem Abruf | je Lead mit neuer Angabe |
| Google-Bewertung | Note und Zahl der Bewertungen | je gefundener Bewertung |
| Wirbt gerade | Werbung bei Google und Meta | je Firma, auch ohne Anzeigen |

**Es gilt das Angebot, nicht diese Tabelle.** Fehlt dort eine Suche, zuerst `unavailable` lesen: Manche braucht ein eigenes Angebot (`searches`). Steht sie nirgends, hat das Konto sie nicht: Ersatz nennen. Preise nie aus dieser Tabelle ableiten.

1. **Nur bestimmte Spalten:** `columns` mit Adressen aus `get_table`, etwa `["lead:phone"]`. Bestimmte Suchen: `searches` mit Schlüsseln aus einem früheren Angebot.
2. **Rolle immer angeben:** `contact_role`, für Inhaber und Geschäftsführung `management`. Sonst gilt die letzte. Es füllt nur Leads ohne Ansprechpartner.
3. **Dem Nutzer sagen:** Zahl der Leads, die ersten Namen, jede Zeile mit dem Satz aus `pays.text`, die Summe `max_credits`. Nennt das Angebot `spending`, auch was die Liste bisher gekostet hat.
4. **Weitergeben, was das Angebot dazu sagt:** `options` nennt Leads, die der Nutzer dazunehmen kann, etwa mit nur einer allgemeinen Adresse. Nur wenn er will, neu fragen mit `options` und dem `key`. `mails` sagt, was mit fertigen Mails passiert.
5. **Probe anbieten,** wenn `test` da ist: fünf Leads zu `test.max_credits`. Bei `trial_only` geht zuerst nur die Probe.
6. **Nach dem Ja starten:**

```json
{"tool": "start_table_fill", "arguments": {"offer_id": "<id aus dem Angebot>", "approved_max_credits": 2.5, "mode": "test"}}
```

- `mode`: `test` für die Probe, `all` für alles, `affordable`, wenn das Guthaben nur für einen Teil reicht. `approved_max_credits` ist genau der Betrag dieses Angebots, bei Probe oder Teil deren.
- **Ein Ja deckt genau einen Start.** Ein früheres reicht, solange du es hier noch siehst, höchstens 24 Stunden danach, und nur, wenn Zweck, Leads (welche oder höchstens wie viele) und Höchstbetrag genannt waren und das Angebot in allen dreien darin liegt. Nennst du vorab mehrere Schritte mit je eigenem Höchstbetrag, darf jeder einmal starten. Probe und Rest eines Angebots sind ein Start, nachgelegter Ersatz ist ein eigener. Mehr Leads, mehr Geld, zweiter Versuch: neues Ja. Ebenso ein anderer Lead, auch zum gleichen Preis.
- Nach Probe oder Teil steht der Rest als eigenes Angebot unter `rest`. Ergebnis zeigen, dann `rest.id` mit `rest.max_credits` starten, wenn das Ja den Gesamtbetrag deckt.
- Die E-Mail-Suche sucht den Ansprechpartner mit, wo er fehlt. Regeln: `listenqualitaet.md`.
- Lehnt der Start mit `offer_changed`, `offer_expired` oder `insufficient_credits` ab, wurde nichts gekauft. Für das neue Angebot gilt dieselbe Prüfung. Bei `campaign_writing` schreibt eine Kampagne gerade diese Mails: Ansprechpartner und E-Mail erst danach suchen.
- **Noch einmal suchen kostet wieder,** wenn dafür neu eingekauft wird. Von Hand geleerte Zellen nur auf Wunsch (`lead_ids`, dann `options`).

**Stand, Pause, Ende:** `control_table_fill` mit `fill_id`. Ohne `action` liest es nur. `pause` lässt sich fortsetzen, `end` ist endgültig. `on_their_way` kann in beiden Fällen noch kosten, nenne den Betrag vorher. Mit `outcome: "not_found"` bekommst du die Leads hinter einer Zahl.

**Ergebnis ehrlich zählen:** `written` steht in der Tabelle. `proposed` wartet auf die Entscheidung des Nutzers. `not_found`: gesucht, nichts gefunden, ruht meist 30 Tage. `unreachable`: Die Quelle war gestört, kostet nichts, gleich wiederholbar.

## Eine Angabe, für die es keine Suche gibt

1. `search_data_tools` in kurzen Aufgabenwörtern fragen, `get_data_tool` lesen.
2. Als Spalte anbieten, immer allein in einem Angebot:

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"lead_ids": [259, 260], "count": 2}, "source": {"tool_id": "<Kennung aus search_data_tools>", "inputs": {"domain": "{{lead.domain}}"}, "columns": [{"path": "<Weg aus der Antwort>", "name": "Follower"}], "max_credits_per_lead": 1}}}
```

- Platzhalter: `{{lead.domain}}`, für eine volle Adresse `{{lead.website}}`, `{{lead.company}}`, `{{lead.city}}`, `{{lead.email}}`, `{{lead.person_name}}`, `{{lead.instagram}}`, `{{lead.linkedin}}` und jede eigene Spalte mit `{{lead.attr.<Spalte>}}`.
- `max_credits_per_lead` klein halten, ohne Zustimmung höchstens 2.
- **`path` nie raten,** sonst zahlt er für leere Zellen. Erst einen Lead mit `run_data_tool` abrufen (eigener Schritt im Plan) und den vollen Weg aus der Antwort nehmen, etwa `tasks.0.result.0.rank`. In der Tabelle kostet sie nicht noch einmal. Dann fünf testen.
- Alle Zellen leer: nicht weiterkaufen, Antwort kostenlos nachlesen, Weg berichtigen.

Geht `source` nicht, bleibt `apply_data_tool` (`datenkatalog.md`).

## Selbst eintragen

```json
{"tool": "add_table_rows", "arguments": {"table": "list:12", "rows": [{"website": "duftgarten.example", "company": "Duftgarten", "city": "Hamburg", "source": "https://duftgarten.example/impressum"}]}}
```

- Kostenlos, bis 200 Zeilen. Je Zeile Website, E-Mail oder Google-Place-ID, genau aus der Quelle.
- Treffer einer Websuche per Nummer: `hits: {"batch": "<stapel>", "pick": [1001, 3007]}`, dazu `values` mit dem Firmennamen.
- Sag dem Nutzer, was gesperrt ist (`blocked`) und was er selbst herausgenommen hatte (`removed_by_person`).
- Eine neue Spalte legt `edit_table` an: `changes: [{"add": {"name": "Zimmer", "format": "number"}}]`.

```json
{"tool": "write_table_cells", "arguments": {"table": "list:12", "cells": [{"lead_id": 259, "column": "Zimmer", "value": 42, "source": "https://hotel.example/ueber-uns"}]}}
```

- Nenne je Wert in `source` die Seite, auf der er steht. Ohne Seite bleibt die Zelle leer. Falsches leerst du mit `null`.

## Was dem Nutzer gehört

- **Von Hand Eingetragenes bleibt stehen,** deiner wartet als „Bitte prüfen“ daneben. Entscheiden kann nur der Nutzer in der App. Sag ihm, welche (`left`). **Werte aus seiner Datei,** von dir geladen, sind ungeschützt: nur nach Ja ersetzen.
- **`paused_by_person`:** Der Nutzer hat dich angehalten. Hör auf, sag es und such keinen anderen Weg.
- **Eigene Fehler** nimmst du mit `undo_table_change` und der `change_id` zurück. Credits und versendete Mails kommen nicht zurück.
- **Aus der Liste nehmen:** `remove_table_rows`. Der Lead bleibt im Konto, zurück mit `undo_table_change`. `delete_leads` ist kein Ersatz. Hat der Nutzer dort selbst etwas eingetragen, vorher fragen. **Umbenennen:** `edit_table` mit `name`.
- Eine Spalte löschen oder als Telefon oder E-Mail übernehmen geht in zwei Schritten: erst ohne `confirm` die Folgen zeigen, nach dem Ja mit `"confirm": true` in derselben Änderung: `{"delete": {"column": "Notiz alt", "confirm": true}}`.
- **Spaltennamen:** Steht ein neuer Name unter `existed`, gibt es die Spalte schon. Bedeutet sie etwas anderes, eindeutig benennen.

## Export zum Telefonieren und andere Dateien

```json
{"tool": "export_table", "arguments": {"table": "list:12", "selection": {"all": true}, "purpose": "calling"}}
```

- **So heißen sie:** „Export zum Telefonieren“, „Tabelle als Datei“, „Zum Anschreiben“, „Für dein CRM“. „Anrufliste“ meint den ersten.
- Der Export zum Telefonieren enthält Firma, Ansprechpartner, Position, Telefon, Art der Nummer und einen Satz, wie man anruft. Leads ohne Nummer und gesperrte fehlen: Nenne die Zahlen aus `left_out`.
- `get_lead_export(export_id)` lesen, bis `ready`, dann `download_url` aus der Antwort von `export_table` geben. Er gilt 24 Stunden.
- Er kommt als Excel mit führenden Nullen, `writing` und `for_crm` als CSV. Ohne `purpose` kommt die Tabelle, wie sie zu sehen ist. `writing` ist für ein Versandwerkzeug, `for_crm` für ein CRM, beide nicht für eine Kampagne.
- Mailtexte: `outreach-export`.

## Weiter in die Kampagne

`add_leads_to_campaign` mit den bestätigten Leads. Es startet nichts. Ein Teil als neue Liste: `create_list` mit `table` und `selection`.

Steht `set_agent_source` in deiner Werkzeugliste, kann ein Agent der Kampagne eine Quelle des Katalogs selbst je Lead fragen. Das Zuweisen kostet nichts, was die Quelle höchstens kostet, steht im Angebot des Laufs (`outreach-pipeline`).
