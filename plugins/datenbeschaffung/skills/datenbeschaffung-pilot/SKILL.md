---
name: datenbeschaffung-pilot
description: >-
  Vergleicht kleine Stichproben für eine Leadliste. Bei „Suchwege testen“, „Was kostet die Probe?“, „Welche Quelle bringt neue Firmen?“ oder „Lohnt sich die große Suche?“. Bündelt konkrete Angebote für den Pilot und bewertet Passung, Ansprechpartner, Überschneidungen und tatsächliche Kosten.
---

# Kleine Probe, dann gemeinsam entscheiden

Bei einem Geschenk vor Phase 0 an `demo-leadliste` abgeben und stoppen. Sonst den bestätigten Plan aus `datenbeschaffung-quellenstrategie` und dem Kundengespräch v1 übernehmen. Ist nur ein Vergleich vorhandener Ergebnisse gewünscht, keine neuen Läufe anstoßen. Fehlt der Plan, zuerst Ziel und Gebiet klären.

## 1. Vor der ersten Probe ein Budget vereinbaren

- Arbeitsbereich, Bestand, Sperren und verfügbare Plätze nach `datenbeschaffung` prüfen. Einen gemeinsamen Ausgangsbestand für alle Wege festhalten. Die Wege nicht nacheinander gegen einen durch die Probe veränderten Bestand bewerten.
- Nur nachweislich kostenlose Vorschauen und Preisabfragen vorziehen. Aktuelle Angebote mit Umfang, Preis, Einheit, Obergrenze, Gültigkeit und etwaigen Schreibfolgen unverändert dem jeweiligen Schritt zuordnen. Eine Suche kann schon vor dem Import kosten: **`search_cost` prüfen**, auch bei der Personensuche. Die aktuelle `find_companies`-Suche ist ohne Übernahme kostenlos. Eine spätere Übernahme oder separate Personensuche hat eigene Konditionen. Kein kostenpflichtiges Experiment, um den Preis herauszufinden. Ohne geklärten Preis und belastbare Begrenzung nicht starten.
- **Personensuche:** `search_cost.paid: false` gilt nur für den letzten Aufruf. Die nächste neue Suche kann trotzdem Credits kosten. Auch `quote_people_import` zählt neu und kann dann kosten, wenn die Treffer in der letzten halben Stunde nicht gelesen wurden. Deshalb vor jeder neuen Zählung `per_call` und `max_per_search` nennen und das Ja abwarten.
- Jede Maps-Kategorie einzeln über `quote_prospect_search` kalkulieren. Angebote für spätere Schritte wie `quote_people_email_search`, `quote_people_import` oder `quote_similar_companies_import` sind keine Suchpreise. Die Abläufe und Pflichtbestätigungen des jeweiligen Fachskills gelten. Nur nötige Schritte einplanen. Ist ein Angebot erst nach der Suche möglich, diesen Schritt ausdrücklich ausnehmen und später separat vorlegen. **Gesperrte Personen in der E-Mail-Suche:** Ab MCP 4.129.0 lässt `quote_people_email_search` Personen weg, die nach der Übernahme gesperrt wurden, und die Suche fragt sie nicht ab. Ältere Server zählen sie mit und fragen sie ab. Eine gefundene Adresse kostet dort Credits, obwohl niemand sie anschreiben darf, und abwählen lassen sie sich nicht. Auf einem älteren Server deshalb vor dem Ja ihre Zahl nennen.
- **Maps-Probe begrenzen:** `budget_credits` setzen. Ohne Budget durchsucht DealSupply das ganze Gebiet und reserviert dafür Credits. Mehr als `credits.max` wird nie abgebucht. Bezahlt wird jeder gefundene Eintrag, auch ein Betrieb, der schon Lead im Workspace ist, ein weiterer Standort derselben Firma und eine Filiale, die `exclude_chains` aussortiert. Je Workspace läuft eine Maps-Suche zur Zeit, die Kategorien also nacheinander. Betriebe, die eine eigene Maps-Suche in den letzten 90 Tagen schon berechnet hat, bringt und berechnet die nächste Suche nicht noch einmal. Bei zwei Kategorien im selben Gebiet fehlen sie deshalb in der zweiten Suche. Das so sagen und nicht als „keine Überschneidung“ werten. `rescan_covered: true` bringt sie erneut, kostet aber auch erneut. Nur auf ausdrücklichen Wunsch.
- **Sperren nach jeder Maps-Probe prüfen:** Die Suche erkennt eine gesperrte Firma je nach Stand des Servers nicht, wenn der gesperrte Lead keine oder eine andere Website trägt. Der Betrieb wird dann ein neuer Lead, der angeschrieben werden kann. Deshalb die Domains aller neuen Leads mit `check_leads_exist` prüfen. Steht bei einer Domain auch ein Lead mit `do_not_contact`, den neuen Lead nennen, nicht an eine Kampagne übergeben und nach einem Ja ebenfalls sperren.
- Pro Weg die Suche und alle für dasselbe Ergebnis notwendigen Zusatzschritte zeigen, auch Anreicherung und Prüfung. Bereits enthaltene Kosten nicht doppelt zählen. Bei variablen Anbieterpreisen aktuelle Tarife, Annahmen und technisch durchsetzbaren Höchstbetrag nennen, keine Schätzung als Festpreis ausgeben. Lässt sich nur ein ganzes Gebiet buchen, den echten Gesamtumfang nennen, nicht 20 geprüfte Zeilen als Preis für 20 gekaufte Treffer ausgeben. Bei Bedarf Gebiet verkleinern oder Weg auslassen.
- Alle jetzt vorliegenden konkreten Angebote in **einer** Frage bündeln. Summen und Deckel je Einheit trennen, etwa Credits, USD und EUR. Nicht umrechnen oder Restbeträge zwischen Wegen verschieben. Kein kostenpflichtiger Mini-Pilot vor dem ausdrücklichen Ja, auch nicht für Centbeträge. Ein Ja gilt nur für die gezeigten Angebote und Schritte. Zwingende Einzelbestätigungen genau am jeweiligen Schritt einholen, nie selbst erteilen. Jedes neue, geänderte oder abgelaufene Angebot, jeder zusätzliche Lauf und die große Suche brauchen ein neues Ja. Ein Restbudget ersetzt es nicht.

Rein rechnerisches Beispiel mit fiktiven Festpreisen, keine Preisliste und keine Zusage, dass eine bestimmte Zusatzprüfung buchbar ist:

> „Ich prüfe in Leipzig je 20 Firmen. Die Firmensuche ist kostenlos. Im Beispiel gibt es für die Zusatzprüfung ihrer Treffer ein eigenes Angebot für 24 Credits, für die beiden Maps-Suchen einzeln 22 und 21 Credits. Zusammen höchstens 67 Credits für diese drei Proben. Bei den beiden Maps-Tests legt DealSupply die gefundenen Betriebe sofort als Leads in je einer Testliste im gewählten Workspace an. Neue Leads belegen Plätze in deinem Plan. Keine weitere Übernahme, keine Adresssuche, keine Kampagnenzuordnung und keine große Suche. Soll ich genau diese drei Proben starten?“

## 2. Gleichwertig prüfen

Die freigegebenen Wege nach ihren Fachanleitungen ausführen. Vor Import, Kampagnenzuordnung und Skalierung stoppen. Würde ein Weg bereits bei der Suche Daten übernehmen, diese Folge vorab ausdrücklich klären oder den Weg auslassen. Bei unklarem Laufstatus erst den Stand prüfen, nicht auf Verdacht erneut bezahlen.

1. Gleiches Zielprofil, Gebiet, Zeitfenster und gleiche Prüftiefe. Vorab dieselbe Auswahlregel festlegen, etwa je 20 verschiedene Firmen aus einer zufälligen Stichprobe. Keine handverlesenen Spitzentreffer. Bei eingeschränkter oder vorsortierter Trefferliste die Verzerrung benennen. Keine Zufallsauswahl behaupten, wenn nur die ersten Treffer zugänglich sind. Liefert ein Weg nur acht Firmen, alle acht prüfen und die kleinere Basis zeigen. Prognose, Rohmenge, eindeutige Firmen und geprüfte Firmen getrennt nennen.
2. Pro Firma Herkunft und Beleg sichern. Doppelte Einträge innerhalb eines Wegs zusammenführen, über Wege hinweg alle Herkunftsangaben behalten. Eigene Domain normalisieren, unklare Fälle anhand von Firma und Ort klären. Eine Plattformdomain ist kein Firmenschlüssel. Mehrere Personen derselben Firma sind mehrere Kontakte, aber nur eine Firma. Personen beim Bestandsabgleich nicht allein über ihre Domain gleichsetzen.
3. Pro Weg zeigen: Wie viele der geprüften Firmen passen nachweislich? Für wie viele passende Firmen ist die Zielperson mit Rolle belegt? Wie viele haben den vereinbarten Kontaktweg? Eine Website ist keine geprüfte Mailadresse. Nicht geprüft ist nicht null. Fehlt einem Weg die gleichwertige zweite Prüfung, nur die gemeinsame Stufe vergleichen und die Lücke nennen.
4. **Neu nutzbar** ist eine passende, nicht gesperrte, gegenüber dem Ausgangsbestand neue Firma, die den vereinbarten Mindestkontakt erfüllt. Bereits bekannte Firmen mit einem neuen Ansprechpartner gesondert ausweisen. Ohne Bestandsabgleich keine gesicherte Neuzahl nennen. Unklare Fälle nicht als Erfolge zählen.
5. **Mehrwert über alle Wege:** Je Weg die neu nutzbaren Firmen zählen, die in keinem der anderen Wege neu nutzbar sind. Dazu alle neu nutzbaren Firmen zusammen einmal zählen. Für die empfohlene Kombination auch den Zuwachs gegenüber der gewählten Basis zeigen. Exklusive Treffer sind nicht dasselbe wie der Zuwachs zum ersten Weg. Keine paarweisen Überschneidungen einfach aufsummieren. Optional lokal mit `scripts/vergleich.py` im Skill-Ordner rechnen. Eingabe und Grenzen stehen in `scripts/README.md`.
6. Tatsächlich abgerechnete Such-, Folge- und Prüfkosten inklusive Fehlversuchen je Weg und insgesamt ausweisen. Geteilte Kosten nur einmal in der Gesamtsumme erfassen. Je Einheit durch die Zahl neuer nutzbarer Firmen teilen, bei der Kombination durch die gemeinsame eindeutige Menge. Bei null Treffern keinen Stückpreis berechnen. Offene Abrechnungen kennzeichnen, nicht durch das Angebot ersetzen. Bei unvollständig geprüften Mengen nur Kosten für nachgewiesene Ergebnisse angeben, nicht auf ungeprüfte Treffer hochrechnen.

## 3. Mit Zahlen empfehlen

Fiktives Ergebnis zur Budgetfrage. Hier zählt eine passende neue Firma mit eigener Website. Eine namentlich bekannte Geschäftsführung ist ein Plus, keine Pflicht. Alle drei Proben lieferten je 20 verschiedene Firmen, alle wurden geprüft. Die Kosten im Beispiel sind abgerechnet.

| Weg | Passend | Davon mit Zielperson | Neu nutzbar | Nur hier | Kosten | Je neu nutzbarer Firma |
|---|---:|---:|---:|---:|---:|---:|
| Firmensuche mit Zusatzprüfung | 17/20 | 9 | 12 | 2 | 24 Credits | 2 Credits |
| Maps: Heizungsbau | 16/20 | 6 | 11 | 1 | 22 Credits | 2 Credits |
| Maps: Sanitär | 12/20 | 4 | 7 | 6 | 21 Credits | 3 Credits |

Zehn nutzbare Firmen stehen in Firmensuche und Heizungsbau. Eine davon steht auch in Sanitär, sonst gibt es keine Überschneidung mit Sanitär. (Das Beispiel lässt zur Vereinfachung weg, dass eine Maps-Suche schon berechnete Betriebe nicht noch einmal bringt.) Zusammen sind es **19 statt 30** neue nutzbare Firmen für 67 Credits, rund 3,53 Credits je Firma.

> „Die Firmensuche war mein bester Start. Heizungsbau bringt dazu nur eine weitere Firma, Sanitär dagegen sechs. Mit Firmensuche und Sanitär hätten wir 18 der 19 Firmen für 45 Credits gefunden. Für die nächste Runde empfehle ich diese beiden Wege. Die Probe ist klein. Ich würde erst das Angebot für das größere Gebiet einholen.“

Keine starre Trefferquote entscheidet über die Quelle. **16 von 20** gehört zum späteren Listencheck in `listen-qualitaet`, nicht zur Wahl des besten Wegs und nie zur Freigabe einer großen Suche. Bei knappen Unterschieden Unsicherheit erklären. Die Kosten der bereits gelaufenen Probe bleiben auch dann bestehen, wenn ein Weg künftig wegfällt.

## 4. Im Chat abschließen

Problem, Alternative und tatsächliches Ergebnis nennen, auch wenn nichts gefunden wurde. Keine stille Meldung. Bei Lücken zuerst mit `datenbeschaffung-quellenstrategie` intern nachbessern, dann bei Bedarf eine externe Ergänzung separat anbieten. Für die große Suche zurück zu `datenbeschaffung`: Gebiet, Umfang, Wege, aktuelle Angebote und eigene Freigabe. Aus dem Pilot folgt weder ein Import noch ein Versandauftrag.
