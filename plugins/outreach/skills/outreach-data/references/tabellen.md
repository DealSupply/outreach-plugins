# Die gemeinsame Tabelle

Listen, Kampagnen und „Alle Leads“ sind dieselbe Tabelle. Was du schreibst, sieht der Nutzer sofort. Fehlt `get_table` in deiner Werkzeugliste, nimm „Ohne gemeinsame Tabelle“ in `grenzen.md`.

**Adresse der Tabelle** in jedem Aufruf: `"list:12"`, `"campaign:7"` oder `"all"`. In einer Kampagne arbeitest du direkt mit `campaign:7`, eine Hilfsliste ist nicht nötig. Nur `"all"` braucht zusätzlich `workspace`, wenn es nicht der Standard ist. Sonst triffst du die falschen Leads.

**Welche Leads gemeint sind,** sagst du immer ausdrücklich:

- einzelne: `{"lead_ids": [259, 260], "count": 2}`, höchstens 200
- ein Filter: `{"filter": {…}}`, Felder vorher mit `describe_lead_filters` lesen
- alle: `{"all": true}`, nur wenn der Nutzer alle meint

**„Die markierten“ siehst du nicht.** Bitte den Nutzer, über der Tabelle „Markierte für deine KI kopieren“ zu drücken und den Text einzufügen. Nie raten, nie alle nehmen.

## Lesen

```json
{"tool": "get_table", "arguments": {"table": "list:12"}}
```

- `columns` zeigt jede Spalte mit Füllstand, `rows` die Werte, `fills` laufende Suchen, `person_changes` die letzten Änderungen des Nutzers.
- `states` nennt den Grund einer leeren Zelle: nichts gefunden, nicht erreichbar, gesperrt. Ohne Grund: nie gesucht.
- `details: true` zeigt, von wem und von welcher Seite ein Wert stammt.
- Vorhandene Spalten benutzen.

## Lücken füllen: ein Angebot, ein Ja

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"all": true}}}
```

Das Angebot ist kostenlos und gilt 24 Stunden. Es hat eine Zeile je Suche mit Leads, Bezahlregel und Höchstbetrag.

| Suche | Füllt | Bezahlt wird |
|---|---|---|
| Websites prüfen | Shop-System, Website-System, Karriereseite, Profile | nichts |
| Telefon | Telefonnummer der Firma | je gesuchtem Lead, auch ohne Treffer |
| Ansprechpartner und Position | wer die Firma führt, oder die Rolle aus `contact_role` | je gefundener Person |
| E-Mail des Ansprechpartners | bestätigte Adresse genau dieser Person | je gefundener Adresse |
| Firmendaten | Mitarbeiterzahl, Branche, LinkedIn-Seite in einem Abruf | je Lead mit neuer Angabe |
| Google-Bewertung | Note und Zahl der Bewertungen | je gefundener Bewertung |
| Wirbt gerade | Werbung bei Google und Meta | je Firma, auch ohne Anzeigen |

**Es gilt das Angebot, nicht diese Tabelle.** Fehlt dort eine Suche, hat das Konto sie nicht: den Ersatz nennen (Impressum, Personensuche, Recherche der Kampagne). Preise nie aus dieser Tabelle ableiten.

1. **Nur bestimmte Spalten:** `columns` mit Adressen aus `get_table`, etwa `["lead:phone"]`. Bestimmte Suchen: `searches` mit Schlüsseln aus einem früheren Angebot.
2. **Bestimmte Rolle:** Kennt `quote_table_fill` das Feld `contact_role`, nimm den passenden Wert daraus. Es füllt nur Leads ohne Ansprechpartner.
3. **Dem Nutzer sagen:** Zahl der Leads, die ersten Namen, jede Zeile mit dem Satz aus `pays.text`, die Summe `max_credits`. Nennt das Angebot `spending`, auch was die Liste bisher gekostet hat.
4. **Weitergeben, was das Angebot dazu sagt:** `options` nennt Leads, die der Nutzer dazunehmen kann, etwa mit nur einer allgemeinen Adresse. Nur wenn er will, neu fragen mit `options` und dem `key`. `mails` sagt, was mit fertigen Mails passiert.
5. **Probe anbieten,** wenn `test` da ist: fünf Leads zu `test.max_credits`. Bei `trial_only` geht zuerst nur die Probe.
6. **Nach dem Ja starten:**

```json
{"tool": "start_table_fill", "arguments": {"offer_id": "<id aus dem Angebot>", "approved_max_credits": 2.5, "mode": "test"}}
```

- `mode`: `test` für die Probe, `all` für alles, `affordable`, wenn das Guthaben nur für einen Teil reicht. `approved_max_credits` ist genau der Betrag dieses Angebots, bei Probe oder Teil deren.
- **Ein Ja reicht,** wenn du vorher Zweck, Leads (welche oder höchstens wie viele) und Höchstbetrag genannt hast und das Angebot in allen dreien darin liegt. Mehrere Suchen nur, wenn jede genannt war, zusammen nie über dem Betrag. Mehr Leads, mehr Geld, andere Suche: neues Ja.
- Nach Probe oder Teil steht der Rest als eigenes Angebot unter `rest`. Ergebnis zeigen, dann `rest.id` mit `rest.max_credits` starten, sobald ein Ja den ganzen Betrag deckt.
- Die E-Mail-Suche sucht den Ansprechpartner mit, wo er fehlt. Das Angebot nennt beide Zeilen.
- Lehnt der Start mit `offer_changed`, `offer_expired` oder `insufficient_credits` ab, wurde nichts gekauft. Für das neue Angebot gilt dieselbe Prüfung. Bei `campaign_writing` schreibt eine Kampagne gerade diese Mails: Ansprechpartner und E-Mail erst danach suchen, alles andere geht sofort.
- **Noch einmal suchen kostet wieder,** wenn dafür neu eingekauft wird. Bezahlte Antworten des Datenkatalogs kommen eine Zeit lang kostenlos zurück. Von Hand geleerte Zellen sucht das Angebot nur auf Wunsch (`lead_ids`, dann `options`).

**Stand, Pause, Ende:** `control_table_fill` mit `fill_id`. Ohne `action` liest es nur. `pause` lässt sich fortsetzen, `end` ist endgültig. `on_their_way` kann in beiden Fällen noch kosten, nenne den Betrag vorher. Mit `outcome: "not_found"` bekommst du die Leads hinter einer Zahl.

**Ergebnis ehrlich zählen:** `written` steht in der Tabelle. `proposed` wartet auf die Entscheidung des Nutzers. `not_found` heißt gesucht, nichts gefunden, das ruht meist 30 Tage. `unreachable` heißt, die Quelle war gestört, das kostet nichts und lässt sich gleich wiederholen.

## Eine Angabe, für die es keine Suche gibt

Etwa Follower oder verlinkende Websites.

1. `search_data_tools` in kurzen Aufgabenwörtern fragen, `get_data_tool` lesen: Eingabe, Preis, Feld der Antwort.
2. Als Spalte anbieten, immer allein in einem Angebot:

```json
{"tool": "quote_table_fill", "arguments": {"table": "list:12", "selection": {"lead_ids": [259, 260], "count": 2}, "source": {"tool_id": "<Kennung aus search_data_tools>", "inputs": {"domain": "{{lead.domain}}"}, "columns": [{"path": "followers", "name": "Follower"}], "max_credits_per_lead": 1}}}
```

- Platzhalter: `{{lead.domain}}`, `{{lead.company}}`, `{{lead.city}}`, `{{lead.email}}`, `{{lead.person_name}}`, `{{lead.instagram}}`, `{{lead.linkedin}}` und jede eigene Spalte mit `{{lead.attr.<Spalte>}}`, etwa eine Profiladresse.
- `max_credits_per_lead` klein halten, ohne Zustimmung höchstens 2. Ein Sammelweg fragt sonst auch teure Quellen.
- Immer erst fünf testen: Das Feld (`path`) kann anders heißen.

Geht `source` nicht, bleibt `apply_data_tool` (`datenkatalog.md`).

## Selbst eintragen

```json
{"tool": "import_leads", "arguments": {"list_id": 12, "leads": [{"website": "duftgarten.example", "company": "Duftgarten", "city": "Hamburg"}]}}
```

- Kostenlos. Jede Zeile braucht eine eigene Website, eine E-Mail oder die Google-Place-ID. Vorher `check_leads_exist` mit den Domains.
- Danach `get_job_status` lesen, bis er fertig ist. Er nennt abgewiesene und gesperrte Zeilen und was der Nutzer herausgenommen hat (`removed_by_person`).
- Website und Name genau so übernehmen, wie sie in der Antwort der Quelle stehen.
- Eine neue Spalte legt `edit_table` an: `changes: [{"add": {"name": "Zimmer", "format": "number"}}]`.

```json
{"tool": "write_table_cells", "arguments": {"table": "list:12", "cells": [{"lead_id": 259, "column": "Zimmer", "value": 42, "source": "https://hotel.example/ueber-uns"}]}}
```

- Nenne bei jedem Wert in `source` die Seite, auf der er steht. Steht er nirgends, bleibt die Zelle leer. Falsches leerst du mit `null`.

## Was dem Nutzer gehört

- **Von Hand Eingetragenes bleibt stehen,** auch wenn du etwas anderes gefunden hast. Dein Wert wartet dann als „Bitte prüfen“ daneben. Entscheiden kann nur der Nutzer in der App. Sag ihm, welche Zellen warten (`left`).
- **`paused_by_person`:** Der Nutzer hat deine Änderungen angehalten. Hör auf, sag es ihm und such keinen anderen Weg.
- **Eigene Fehler** nimmst du mit `undo_table_change` und der `change_id` zurück. Credits und versendete Mails kommen nicht zurück.
- **Unpassende Firmen** nimmt nur der Nutzer in der App aus der Liste. Trag das Urteil in eine Spalte „Passt“ ein, Datei und Kampagne bekommen nur die passenden (`lead_ids`, über 200 ein Filter auf die Spalte). `delete_leads` ist kein Ersatz.
- Spalte ausblenden: `edit_table` mit `hide`.
- Eine Spalte löschen oder als Telefon oder E-Mail übernehmen geht in zwei Schritten: erst ohne `confirm` die Folgen zeigen, nach dem Ja mit `"confirm": true` in derselben Änderung: `{"delete": {"column": "Notiz alt", "confirm": true}}`.
- **Spaltennamen:** Steht ein neuer Name unter `existed`, gibt es die Spalte schon. Bedeutet sie etwas anderes („Stand“), einen eindeutigen Namen nehmen.

## Export zum Telefonieren und andere Dateien

```json
{"tool": "export_table", "arguments": {"table": "list:12", "selection": {"all": true}, "purpose": "calling"}}
```

- **Namen für den Nutzer:** „Export zum Telefonieren“, „Tabelle als Datei“, „Zum Anschreiben“, „Für dein CRM“. „Anrufliste“ meint den ersten.
- Der Export zum Telefonieren enthält Firma, Ansprechpartner, Position, Telefon, Art der Nummer und einen Satz, wie man anruft. Leads ohne Nummer und gesperrte fehlen: Nenne die Zahlen aus `left_out`.
- `get_lead_export(export_id)` lesen, bis `ready`, dann `download_url` aus der Antwort von `export_table` geben. Er gilt 24 Stunden.
- Er kommt als Excel mit führenden Nullen, `writing` und `for_crm` als CSV. Ohne `purpose` kommt die Tabelle, wie sie zu sehen ist. `writing` ist für ein Versandwerkzeug, `for_crm` für ein CRM, beide nicht für eine Kampagne.
- Eine Zentrale ist keine Durchwahl. Es gilt die Spalte „Art der Nummer“.
- Mailtexte und Versanddateien: `outreach-export`.

## Weiter in die Kampagne

`add_leads_to_campaign` mit den bestätigten Leads. Alle Spalten sind dort schon da. Es startet weder Verarbeitung noch Versand.

Steht `set_agent_source` in deiner Werkzeugliste, kann ein Agent der Kampagne eine Quelle des Katalogs selbst je Lead fragen. Das Zuweisen kostet nichts, was die Quelle höchstens kostet, steht im Angebot des Laufs (`outreach-pipeline`).
