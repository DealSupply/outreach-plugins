---
name: datenbeschaffung-quellenstrategie
description: >-
  Plant für die Datenbeschaffung, wo eine konkrete Zielgruppe zu finden ist und welche Suchwege sich ergänzen. Bei „Welche Quelle passt?“, „Wo finden wir mehr passende Firmen?“ oder Lücken nach einer Stichprobe. Zuerst DealSupply prüfen, noch keine Suche starten.
---

# Wo finden wir die richtigen Firmen?

Bei einem Geschenk oder einer persönlichen Demo vor jeder Kontoprüfung an `demo-leadliste` übergeben und hier stoppen. Bei einem regulären Auftrag den Stand aus `datenbeschaffung` und dem Kundengespräch v1 übernehmen. Fehlen Modus oder Arbeitsbereich, zuerst dort Phase 0 klären. Wer nur Beratung möchte, erhält einen Plan, keine Ausführung.

## Gemeinsam das Ziel festlegen

Mit dem Angebot beginnen: Welcher Betrieb hätte gerade welchen Grund, sich dafür zu interessieren? Bekannte Angaben aufgreifen. Nur fragen, was die Auswahl wirklich ändert. Ein konkretes Gegenbeispiel klärt oft mehr als eine weitere Branche.

> „Du suchst Betriebe, die selbst Wärmepumpen einbauen. Reine Händler lasse ich weg. Ich würde in Leipzig anfangen und prüfen, ob wir auch die Geschäftsführung finden. Reicht dir für den ersten Schritt die Firma mit Website oder brauchst du schon eine erreichbare Person?“

Festhalten: Gebiet und Ortsbezug (Firmensitz oder Tätigkeitsgebiet), Zielmenge, Rolle, Mussmerkmale, Ausschlüsse, sichtbarer Beleg und Mindestanforderung an den Kontakt. Testgebiet und späteres Gesamtgebiet unterscheiden. Eine genannte Person, eine Firmenwebsite und eine geprüfte persönliche Adresse sind drei verschiedene Ergebnisse.

## Passende Wege in DealSupply prüfen

Die verfügbaren Funktionen im gewählten Arbeitsbereich und ihre aktuellen Bedingungen prüfen. Keine Verfügbarkeit aus einem Produktnamen ableiten. Nur sinnvolle Wege vorschlagen und in einem Satz erklären, was jeder zusätzlich finden könnte. Eine Auswahl oder Preisabfrage ist noch kein Auftrag zur Suche.

| Woran erkennt man den Wunschkunden? | Ansatz für die Probe |
|---|---|
| Funktion einer Person, etwa Leitung Einkauf | `outreach-personensuche`: Rollen und gebräuchliche Titelvarianten, Branche, Größe und Standort eingrenzen. Personenort und Firmensitz nicht gleichsetzen. |
| Angebot, Produkt, Branche oder andere Firmenmerkmale | `find_companies` mit konkreter Beschreibung oder passenden Filtern. Land und Größe in den Suchsatz oder strukturierte Filter ohne Satz. Bei Satzsuche nicht scheinbar deterministisch weiterblättern. Für bis zu 50 bestätigte Domains je Block über `lists.domains.include` die richtige Rolle in der Personensuche suchen. Eine fehlende persönliche Adresse nicht mit fehlender Firma gleichsetzen. Als eigenen Folgeschritt kalkulieren. |
| Lokaler Betrieb | `outreach-leads-finden`: Gebiet und verfügbare Maps-Kategorien abgleichen. Jede passende Kategorie als eigene Suche mit eigenem Angebot, Ergebnis und Herkunft führen. Kein Sammellauf, auch wenn mehrere Kategorien ähnlich klingen. |
| Gute Beispielfirmen mit einem belegbaren gemeinsamen Merkmal | `outreach-aehnliche-firmen`: passende Ausgangsfirmen wählen, Ähnlichkeit an den vereinbarten Merkmalen nachprüfen. Ausgangsfirmen nicht als neue Treffer zählen. |
| Aktueller Anlass, etwa eine konkrete offene Stelle | Nur bei tatsächlich verfügbaren Signalwerkzeugen `outreach-leads-finden`, Abschnitt Signal-Suchen, verwenden. Wenn Signale verfügbar sind, den passenden Anlass, Zeitraum und Firmenbezug festlegen. Quelle und Datum prüfen. Ein Signal allein belegt weder die Rolle noch die Passung. |

Auch bei Shops, Plattformhändlern, Coaches, Softwarefirmen oder Zielen außerhalb von DACH erst die konkrete Abdeckung prüfen. Ist der Händler über die Firmensuche auffindbar, fehlt vielleicht nur der Nachweis, dass er auf einer bestimmten Plattform verkauft. Nicht die ganze Liste ein zweites Mal einkaufen.

**Gesperrte Firmen vor der Personensuche herausnehmen:** Die Domains zuerst mit `check_leads_exist` im gewählten Workspace prüfen. Domains mit einem Treffer `contact_status: do_not_contact` nicht in `lists.domains.include` geben. Die Personensuche erkennt je nach Stand des Servers nur dieselbe Person wieder, nicht die gesperrte Firma. Andere Personen dieser Firma würden neue Leads, die angeschrieben werden können. Auch das Feld `contacted` in der Trefferliste zeigt eine Sperre nicht an.

## Wenn Tätigkeiten statt Branchen zählen

Bei Coaches zuerst das Geschäft unterscheiden. Firmenkunden und konkrete Entscheider über Firmen- und Personensuche, lokale Anbieter zusätzlich über passende Maps-Kategorien testen. Für die verbleibende Lücke bei Geschäftskunden `weg-d-coaches-linkedin` für Rollen oder `weg-d-coaches-google` für Anbieter mit eigener Website. Bei Personenmarken mit eigenem buchbarem Angebot deren Website prüfen, für indexierte Profile `weg-d-instagram-google` und für aktive Beiträge `weg-d-instagram-hashtag` vergleichen. Ein Profil allein ist kein erreichbarer Mailkontakt. Bei internationalen Suchen über `search_people_filter_values` erst prüfen, ob der Ort bekannt ist. Alternativen außerhalb der unterstützten Regionen stehen in `../datenbeschaffung-referenzen/references/ausserhalb-dach.md`.

## Einen Plan vorlegen

Für jeden Weg Suchmerkmal, Gebiet, Stichprobengröße, erwarteten Zusatznutzen und mögliche Lücke notieren. Gleicher Maßstab für alle, etwa je 20 verschiedene Firmen im selben Gebiet. Bei abweichender Reichweite oder fehlendem Filter die Einschränkung vorab nennen. Nicht allein wegen einer großen Trefferprognose einen Weg auswählen.

> „Für dein Ziel von 100 Betrieben schlage ich drei kleine Proben in Leipzig vor: die Firmensuche nach Wärmepumpenmontage und zwei getrennte Maps-Kategorien für Heizungsbau und Sanitär. Ich prüfe je 20 Firmen nach denselben Kriterien. So sehen wir auch, ob die zweite Kategorie wirklich neue Betriebe bringt. Passt dieses Testgebiet für dich?“

Nur tatsächlich verfügbare Kategorien verwenden. Den abgestimmten Plan an `datenbeschaffung-pilot` geben. Dort die konkreten Angebote für **ein gemeinsames Testbudget** zusammenstellen, vor jedem kostenpflichtigen Schritt auch `search_cost` prüfen. Ein Ja zum Gebiet oder zur Idee ist kein Ja zu Kosten.

## Wenn die Probe eine Lücke zeigt

1. **Ursache im Chat nennen.** Zu wenig Firmen, falsche Betriebe, fehlende Ansprechpartner und viele bereits bekannte Treffer brauchen unterschiedliche Lösungen. Ein fehlender Zugang ist kein schlechtes Suchergebnis.
2. **Zuerst intern verbessern.** Bei Streuverlusten Beschreibung und Ausschlüsse präzisieren. Bei geringer Menge Titelvarianten, eine weitere passende Kategorie oder andere Ausgangsfirmen vorschlagen. Bei fehlenden Personen die passenden Firmendomains gezielt prüfen. Gebiet oder Zielgruppe nicht still erweitern. Änderungen als eigene Probe mit neuem Angebot zurück an `datenbeschaffung-pilot` geben.
3. **Nur die verbleibende Lücke extern ergänzen.** Ist intern kein geeigneter Weg verfügbar, ist keine sinnlose Probe nötig. Fehlt DealSupply ganz oder ist ausdrücklich eine eigene Quelle gewünscht, die Alternative und Mehrkosten erklären. In `datenbeschaffung` ab Phase 2 den vorhandenen Weg-Skill wählen. Für einen echten Sonderfall ohne passenden Weg `datenbeschaffung-individuell` nutzen. Erst nach dem neuen Angebot und ausdrücklichem Ja testen. Gegen alle bisherigen Wege vergleichen.
4. **Ergebnis zurückmelden.** Zum Beispiel: „Die zweite Kategorie hat fast nur dieselben Firmen geliefert. Über die Rollen der bereits gefundenen Firmen haben wir vier weitere Geschäftsführer gefunden, aber keine neuen Betriebe. Für dein Ziel fehlt noch Reichweite. Ich würde als Nächstes das Fachverzeichnis prüfen.“ Keine stille Meldung an Dritte.
