---
name: weg-c-local-maps
description: Weg C des Datenbeschaffungs-Pakets — lokale Betriebe (Handwerk, Praxen, Gastro, Dienstleister mit Google-Maps-Eintrag) über Google-Maps-Scraping beim Anbieter (manueller Weg über Apify, CSV, Import) mit eingebauter Kontaktanreicherung. Wird vom Datenbeschaffungs-Master geladen, nie direkt vom Nutzer ausgelöst.
---

# Weg C — Local Business über Google Maps

**Externe Ergänzung, nicht der Standard.** Bei Geschenk oder persönlicher Demo direkt zu `demo-leadliste`, kein Import. `datenbeschaffung-quellenstrategie` prüft zuerst in DealSupply über `outreach-leads-finden` das Zielgebiet und die tatsächlich angebotenen Maps-Kategorien. Nur bei belegter Lücke, ausdrücklichem Wunsch oder ohne DealSupply-Konto hier fortfahren. Die DealSupply-Recherche kann Google-Bewertungen bereits einbeziehen. Allein dafür keinen zweiten Abruf kaufen.

Messung mit Apify (19.08.2026, SHK Köln): 440 Places in 10 Minuten, **77 % mit E-Mail direkt aus dem Scrape**. Das sind Standorte, nicht 440 neue Firmen. `datenbeschaffung-pilot` prüft vor der Menge den Mehrwert je Kategorie: zusätzliche passende Betriebe, Kontaktquote und verwertbare Rezensionen. Roh-CSV an `listen-qualitaet` zurückgeben.

Voraussetzungen vom Master: bestätigter ICP-Satz, Zugriffsweg steht (`../datenbeschaffung-referenzen/references/zugriff.md`),
Vorab-Abgleich gelaufen (`check_leads_exist` bzw. `export_leads(format="index")` + `dedup.py`, falls MCP verbunden). Der Lauf beim Anbieter (Apify o. ä.) geschieht im eigenen Konto des Kunden außerhalb von DealSupply; Kosten fallen dort an, kostenpflichtige Läufe nur nach ausdrücklicher Freigabe genau dieses Umfangs. Ohne DealSupply (Modus vom Master) ersetzt die eigene Sperrliste den Vorab-Abgleich, jede Zeile braucht am Ende eine Adresse, und wo hier steht, dass die Recherche die Adresse sucht, schließen `impressum-enrichment` bzw. `kontaktseiten-fallback` die Lücke (`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

## Schritt 1 — Kategorien statt Freitext

**Eine Kategorie je Suche, Angebot und Ergebnisdatei.** Die Tabelle liefert Suchideen, keine verbindlichen Kategorien oder IDs. In DealSupply `search_prospect_categories` und `search_prospect_areas` verwenden. Beim externen Anbieter die tatsächliche Kategorie separat prüfen. Englische Begriffe und deutsche Branchenwörter getrennt testen, `categoryFilterWords` ist die strengere Variante (`erfahrungswerte.md`). Suchbegriff in der Herkunft und zurückgeliefertes `categoryName` als `kategorie` führen.

| Zielgruppe | Alternative Suchbegriffe (einzeln für `searchStringsArray`) |
|---|---|
| SHK / Sanitär / Heizung | `plumber`, `heating contractor`, `hvac contractor` |
| Elektro | `electrician`, `electrical installation service` |
| Dachdecker | `Dachdecker` (deutsch: 57 % Treffer statt 12 % mit `roofing contractor`) oder `roofing contractor` mit `categoryFilterWords` |
| Bau allgemein | `general contractor` |
| Agenturen | `marketing agency`, `advertising agency`, `website designer` (~90 % passend) |
| Maschinenbau / Industrie | `Maschinenbau` mit Bundesland als Ort (~85 % passend, 95 % mit E-Mail) |
| Zahnärzte / Praxen | `dentist`, `dental clinic` (Vorsicht: `doctor` ist zu breit) |
| Gastro | `restaurant` gezielt mit Küche/Stadtteil eingrenzen — sonst Massen-Beifang |
| Kfz | `auto repair shop`, `car dealer` |

Unbekannte Zielgruppe: die Kategorie eines bekannten Ziel-Betriebs auf Google Maps nachschlagen
(dort steht sie unter dem Namen) — nicht raten. Jede Kategorie ist ein eigener Suchbegriff und
kostet entsprechend; die Liste nicht mit Synonymen aufblähen.

## Schritt 2 — Pilot (Pflicht)

Actor: **Primär aus `../datenbeschaffung-referenzen/references/apify-actors.md`** (Maps-Kategorie). Vor Pilot, Wiederholung und Skalierung den aktuellen Tarif für Places, Filter, Kontaktfelder und Rezensionen prüfen. Nur ausdrücklich bestätigte Extras einschalten. Anzahl, Gebiet, Kategorie und harten Teildeckel je Suche innerhalb des genehmigten Gesamtbudgets festlegen. Übersteigt der Mindestdeckel den erlaubten Betrag, nicht starten. Beispiel mit Kontaktsuche, ohne Rezensionen:

```json
{
  "searchStringsArray": ["<ein-geprüfter-suchbegriff>"],
  "locationQuery": "<Pilotstadt>, <Land>",
  "maxCrawledPlacesPerSearch": 30,
  "language": "de",
  "website": "withWebsite",
  "skipClosedPlaces": true,
  "scrapeContacts": true,
  "maxReviews": 0
}
```

Was die Felder bringen:

- `scrapeContacts`: E-Mail, Telefon und Social-Links von der Website, dazu das Impressum mit
  Inhaber bzw. Geschäftsführer. Den Inhaber übernimmt `build_csv.py`; einen eigenen
  Entscheider-Lauf braucht es nicht.
- `maxReviews: 0`: Rezensionen kosten extra und sind deshalb aus. Mit DealSupply liest die Recherche im
  Server-Lauf die Google-Bewertungen selbst, im Preis enthalten; die `place_id` reicht dafür. Bewertung
  und Anzahl kommen auch ohne diese Option.
- **Rezensionstexte nur** für den Abo-Lauf, ohne DealSupply oder wenn die Google-Bewertungen in der Kampagne
  aus sind: Aufpreis nennen und erst nach dem Ja `"maxReviews": 10, "reviewsSort": "newest",
  "reviewsOrigin": "google", "reviewsStartDate": "18 months", "scrapeReviewsPersonalData": false` setzen.
  Etwa ein Drittel der Rezensionen hat keinen Text, zehn ergeben meist die fünf Texte, die der Import nutzt.
  Bezahlt werden auch Rezensionen ohne Text und der Aufschlag für die Ortsdetails. Namen und Profile der
  Verfasser dürfen nicht in die Liste.
- Nicht einschalten: die Zusätze für Business-Leads (Entscheider), E-Mail-Verifizierung, Social-
  Profile, Bilder. Begründung und Preise in `datenumfang.md`.

Kosten (Testläufe 11.10.2026, Stufe GOLD): ohne Rezensionen 0,0036 $ je Place, mit Rezensionen
0,0054 bis 0,0067 $ (mit 18-Monats-Grenze am unteren Ende). Im kostenlosen Apify-Plan etwa das Doppelte (rund 0,013 $ je Place). Ein
Pilot mit 30 Places kostet also 0,11 bis 0,39 $. Deckel 0,50 $ (Mindestdeckel dieses Actors, kleinere lehnt Apify ab);
die Menge begrenzt `maxCrawledPlacesPerSearch`. Kosten vorher nennen (`kosten.md`).

Rezensionen nur bei konkretem Zusatznutzen und bestätigtem Aufpreis aufnehmen. Sonst fehlende Texte ausweisen. Für den Pilot `categoryName` und die tatsächlich angebotene Leistung prüfen. Unter rund 70 % Fit die Kategorie nachschärfen, darüber zunächst Überschneidungen und zusätzliche Firmen beurteilen. Nicht jede englische Kategorie trifft: `roofing contractor` lieferte
in Freiburg 12 % Dachdecker und sonst Bau, Boden und Garten; das deutsche Suchwort `Dachdecker`
57 %, mit `categoryFilterWords: ["roofing contractor"]` 86 % (Filter kostet je Place extra und
liefert weniger Treffer). Bei schwachem Fit zuerst das deutsche Suchwort probieren
(`erfahrungswerte.md`, Testreihe vom 11.10.2026). Beifang-Kategorien (Baumärkte, Handel, Ketten) notieren: sie werden
in Schritt 4 herausgefiltert und wandern in den Anti-ICP.

Hinweis zum `website`-Filter: `withWebsite` ist für Cold Mail fast immer richtig (ohne Website kein
Personalisierungs-Anker). Ausnahme nur, wenn der ICP gerade Betriebe OHNE Website sucht
(z. B. Webdesign-Angebote) — dann `allPlaces` und die Lücke ist das Verkaufsargument.
Mit DealSupply dafür zuerst `only_without_website` in `outreach-leads-finden` nehmen (ab MCP 4.76.0). Bei `allPlaces`
sortiert `build_csv.py --uebergabe kontakt` Betriebe ohne Website und ohne Adresse wieder aus, bezahlt sind sie trotzdem.

## Schritt 3 — Skalierung

Gleicher Input, `maxCrawledPlacesPerSearch` hoch (250–500 je Kategorie), `locationQuery` kann
direkt Bundesland oder Land sein (der Actor teilt intern — keine Stadt-Schleife nötig, siehe
`staedte.md`). Pro Lauf ein Land, eine Kategorie und nur der bestätigte Teildeckel.
Laufzeit: mehrere Minuten je 100 Places — alle 2–4 Minuten pollen.

## Schritt 4 — Roh-CSV bauen

```
python3 ../datenbeschaffung-referenzen/scripts/build_csv.py --in maps.json \
  --quelle "apify:<actor-id> <datum>" --land <de|at|ch> --keep emails \
  --out leads-<nische>-<region>-<datum>.csv
```

**Alle gefundenen Adressen gegen die Sperren prüfen.** In `email` steht nur die gewählte Adresse, in `emails` stehen
alle. Gehört eine davon zu einem gesperrten Kontakt, fällt die ganze Zeile weg. `sperrliste.py` und
`dedup.py` prüfen `emails` mit, deshalb nach diesem Schritt noch einmal laufen lassen. Danach die Spalte `emails` löschen, bevor die Übergabe-CSV entsteht. Sonst holt
`build_csv.py` daraus auch verworfene Adressen zurück.

Danach ICP-Fremde Kategorien aussortieren (die notierten Beifang-Kategorien) — mechanisch nach
`kategorie`-Spalte, nicht Lead für Lead.

Das Skript schreibt neben den Kernspalten `rating`, `reviews_count`, `place_id`, `reviews_tags`,
`google_rezensionstexte` sowie `inhaber`/`inhaber_rolle` und berichtet, wie viele Leads Bewertung,
Rezensionstext und Inhaber haben. Fehlt der Rezensionstext bei mehr als der Hälfte, war
`maxReviews` aus oder die Zielgruppe hat kaum Rezensionen: im Bericht nennen, nicht nachkaufen.
Bei mehreren Adressen wählt es die persönliche vor info@ und nie bewerbung@ o. Ä., solange es eine
andere gibt; fehlt die Adresse im Scrape, nimmt es die aus dem Impressum.

## Schritt 5 — Die Kontaktlücke (die Leads ohne E-Mail)

Ab MCP 4.0.0 dürfen Leads mit eigener Website ohne Adresse importiert werden; die Recherche
sucht die Adresse dann selbst (Impressum, Kontaktseite). Nach Maps ist die Lücke aber meist echt:
Im Test fanden Impressum- und Kontakt-Actors für 28 Domains ohne Adresse nur 1 bis 5
(`erfahrungswerte.md`). Dem Nutzer die Zahl nennen und fragen: importieren (kostet Qualifizierung
und Recherche je Lead, der Lead scheidet ohne Fund aus) oder abspalten. Einen zusätzlichen
`impressum-enrichment`-Lauf nur bei großem Volumen anbieten, nur für die Adresse und mit dem
günstigsten passenden Actor (Entscheidungstabelle: `datenumfang.md`, „Die Kontaktlücke“).
Ist in der Kampagne das E-Mail-Power-up an, kostet jede gefundene Adresse zusätzlich 1 Credit, Prüfungen und Suchen
ohne Treffer kosten die Anbietergebühr in Credits. Den Preis vorher aus `quote_lead_run` nennen.
Leads mit `keine-website` oder nur einem Profil-Link (Facebook, Instagram, Portal) haben keine
Website für die Recherche und fallen ohne Adresse bei der Übergabe heraus. Mit `place_id` nimmt der Server sie ab
MCP 4.76.0 an (`datenumfang.md`, „Die Kontaktlücke“). Auf älteren Servern braucht der
Import eine Adresse je Lead (info@ reicht). Keine Entscheider-, Register- oder
Mobilnummern-Daten dazukaufen: Den Ansprechpartner und seine persönliche Adresse sucht mit
DealSupply die Recherche der Plattform (ohne DealSupply: Inhaber aus dem Impressum,
`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

**Personalisierungs-Hebel** (Kurshandbuch Kap. 6): die eigene Google-Bewertung und eine Rezension
zitieren, der regionale Bezug (Stadtteil) und die Aktualität („seit 2022 zertifiziert“). Die
ersten beiden kommen als Spalten mit (`rating`, `google_rezensionstexte`, `city`), die Aktualität
steht auf der Website (`../datenbeschaffung-referenzen/references/personalisierung.md`).

## Schritt 6 — Übergabe

An `listen-qualitaet` — immer, ohne Ausnahme: Qualitätsstufe, Verifizierung und Import (Oberfläche
oder `import_leads`, optional mit `create_list`/`list_id`). Diesem Skill gehört kein Qualitäts-Urteil
und keine Übergabe.

## Bekannte Fallen

- Über alle Kategorien und Läufe zuerst Standorte über `place_id` abgleichen, dann Firmen über Domain und Betreiber. Herkunft aller Treffer erhalten. `dedup.py` gegen den Bestandsindex ersetzt diesen Vergleich nicht.
- Ballungsräume doppeln Betriebe mit mehreren Standorten: gleiche E-Mail = ein Lead, ohne E-Mail
  gleiche Website = ein Lead (macht build_csv.py automatisch, der Import ebenso; 440 Places →
  ~308 eindeutige E-Mail-Leads ist normal).
- Große Flächen (Bundesland, Land) lassen sich beim Anbieter in einem Lauf angeben, werden aber teuer
  und lang: erst Pilot, dann in Abschnitten (z. B. je Bundesland) fahren, jeweils mit eigenem
  Deckel und Freigabe.
- Jeder zusätzliche Filter kostet je Place extra — nur nutzen, was der ICP wirklich braucht.
- Rezensionen älter als 18 Monate sind für die Plattform kein aktueller Einstieg; `newest` holt
  deshalb die neuesten zuerst. Betriebe mit wenigen Rezensionen bringen wenig Text, das ist normal.
- Der E-Mail-Anteil schwankt stark je Branche und Stadt (Köln SHK 77 %, Stuttgart Elektro 47 % im
  Test vom 11.10.2026). Im Pilot messen und die Kosten der Lücke danach planen.
