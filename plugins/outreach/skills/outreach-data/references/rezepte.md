# Rezepte je Zielgruppe

Beratung aus Messungen vom Dezember 2026, keine Vorschrift. Je Zielgruppe wurden mindestens zwei Wege an wenigen Zeilen verglichen, mit dem besseren eine Liste von rund 25 bis 50 Firmen gebaut, eine Spalte ergänzt und für einige Firmen der Ansprechpartner mit geprüfter Adresse gesucht.

So liest du die Zahlen:

- **Passend** ist das Urteil nach Name, Kategorie, Website und Impressum an genau dieser Probe. Eine andere Region oder ein anderes Merkmal kann anders ausfallen. Die eigene Probe schlägt jedes Rezept.
- **Credits je 100 Leads** meint Liste plus eine Spalte, ohne Ansprechpartner, zum Preisstand der Messung. Das ist ein Richtwert zur Einordnung. Verbindlich sind das Angebot und die Preisangabe des Werkzeugs von heute.
- **Ansprechpartner mit geprüfter Adresse** kam in allen Messungen dazu: rund 0,4 bis 0,9 Credits je Person, in Einzelfällen bis rund 2.
- Den Stand von heute (Wege, Preise, Lücken) liefert `get_data_catalog_guide`. Widerspricht er einem Rezept, gilt er.

## Lokale Betriebe: Kartensuche zuerst

Für Zielgruppen, die man über Branche und Ort findet. Die Kartensuche von „Leads finden“ gewann hier fast immer. `find_companies` brachte für lokale Betriebe wenige oder keine Treffer.

| Zielgruppe der Messung | Bester Weg | Passend | Credits je 100 Leads | Was auffiel |
|---|---|---|---:|---|
| Elektroinstallateure, Stadt mit Umkreis | Kartensuche mit zwei verwandten Branchen | 34 von 50 belegt, 13 unklar | 23 | Unklar sind Namen wie „Haustechnik“ oder „Gebäudetechnik“ ohne Beleg. Die Personensuche über die Domain lieferte falsche Rollen, das Impressum die Inhaber |
| Kfz-Gutachter, Stadt | Kartensuche; empfohlen: Kartensuche des Katalogs mit freiem Suchbegriff | 22 von 28 | 25 | Es gibt keine eigene Branche. Die Oberbranche „Gutachter“ zieht Immobilien- und andere Gutachter mit. Der freie Suchbegriff traf in der Probe 8 von 8 |
| Hotels, Region, mit Zimmerzahl | Kartensuche mit drei Hotel-Branchen | 37 von 40 | 22 | Die Zimmerzahl war nicht belegbar. Alle Treffer kamen aus einem Ort, weil das Budget nach Postleitzahlen aufgebraucht wird. Inhaberführung nur aus dem Impressum |
| Fitnessstudios ohne Ketten, Stadt | Kartensuche mit Kettenfilter | 23 von 31 | 28 | Franchise-Standorte mit eigener Seite blieben trotz Filter in der Liste. Handprüfung nötig |
| Kosmetikstudios, Stadt | Kartensuche | 26 von 35 | 24 | Bei 5 von 35 stand ein Buchungsportal als Website. Die E-Mail-Suche aus Name und Domain fand bei Einzelstudios nichts; die Adresse aus dem Impressum ließ sich prüfen |
| Physio-Praxen ab fünf Mitarbeitern, Stadt | Kartensuche | 24 von 31 | 25 | „Ab fünf Mitarbeitern“ war nicht belegbar: Das Firmenprofil füllte 6 von 31 Zeilen, alle im Band 1 bis 10. Die Zahl der Bewertungen füllte 30 von 31 und taugt als Näherung |
| Speditionen und Umzug, Stadt | Kartensuche mit drei Branchen | 40 von 40 | 25 | Die Größe als Spalte trennt Ein-Personen-Firmen von mittelgroßen. Geschäftsführung über die Personensuche mit Titelliste bei 4 von 5 |
| Hausverwaltungen, Stadt | Kartensuche | 27 von 30 | 24 | Die Mitarbeiter-Spalte füllte nur 12 von 30. Das Impressum nannte die Geschäftsführung bei 3 von 3 |
| Architektur- und Ingenieurbüros, 10 bis 100 Mitarbeiter, Stadt | Kartensuche mit drei Branchen, danach Größe als Spalte | 34 von 40 | 21 | Sicher im Größenband waren nur 3. Fremde Berufe (Energieberatung) liefen mit |
| Steuerberater und Treuhänder, Stadt | Kartensuche | 26 von 30 | 15 | Keine Branche „Treuhänder“. Niederlassungen großer Gesellschaften und Lohnsteuerhilfevereine liefen mit |
| Veranstalter, Stadt | Kartensuche plus `find_companies` | 28 von 37 | 19 | Eventagenturen fand die Kartensuche gut. Veranstalter von Fachmessen haben keine Branche, die Google-Suche lieferte dazu nichts Brauchbares (0 von 30) |
| Fahrradläden, zwei Städte | Kartensuche des Katalogs je Stadt | 38 von 51 | 14 | Die Kartensuche von „Leads finden“ erreichte mit einem Budget die zweite Stadt nicht. Die Kartensuche des Katalogs brachte Note, Adresse und Telefon mit, aber keinen Kettenfilter |

Was daraus folgt:

- **Kartensuche von „Leads finden“** für die Liste: durchsucht ganze Gebiete, kennt schon durchsuchte Gebiete, filtert Ketten und bringt auf Wunsch Rezensionstexte mit.
- **Kartensuche des Katalogs** liefert bis zu 100 Betriebe je Suchbegriff in einem Abruf, ohne Blättern. Sie ist die bessere Wahl bei einem freien Suchbegriff ohne passende Branche, bei wenigen Orten und als Spalte je Lead (Note, Zahl der Bewertungen). Sie filtert keine Ketten und merkt sich keine Gebiete. Filter nach Land und Sprache wendet nicht jede Quelle an: Zeilen prüfen.
- **Bewährte Spalte:** Google-Note und Zahl der Bewertungen. Stabil gefüllt, auch für Kleinbetriebe, und ein ehrlicher Aufhänger.
- **Ansprechpartner:** Impressum lesen, Inhaber oder Geschäftsführung nehmen, Adresse aus dem Impressum prüfen oder für diese eine Person suchen.

## Firmen nach Merkmalen: Firmensuche zuerst

Für Zielgruppen, die über Land, Größe und Leistung bestimmt sind, oft bundesweit.

| Zielgruppe der Messung | Bester Weg | Passend | Credits je 100 Leads | Was auffiel |
|---|---|---|---:|---|
| Online-Marketing-Agenturen, 10 bis 50 Mitarbeiter, bundesweit | Firmensuche des Katalogs mit Land, Größe und Stichwörtern | 23 von 25 | 20 | Genauer als `find_companies` allein, das Verlage und Händler mitbrachte. Die Größe kam erst mit dem Firmenprofil als Spalte (25 von 25). Geschäftsführung mit geprüfter Adresse bei 5 von 5 |
| IT-Dienstleister und Systemhäuser, Bundesland, 20 bis 200 Mitarbeiter | `find_companies` mit Land, Größe und Leistungswörtern im Satz | 23 von 25 | 18 | Sicher im Größenband waren 9. Die Kartensuche lieferte nur Einzelberater. Ein Filter nach Bundesland im Katalog brachte Unpassendes. Eine von fünf gefundenen Adressen war ungültig |
| Maschinenbauer, Bundesland, 50 bis 500 Mitarbeiter, mit Vertriebsleitung | `find_companies` mit konkreten Produktwörtern, danach Größe als Spalte | 13 von 33 im Größenband | 31 | Die Größe der Suche stimmte nur bei 13 von 33 mit dem Firmenprofil überein. Die Kartensuche über das Bundesland lieferte nur einen Ausschnitt. Eine echte Vertriebsleitung fand sich bei 1 von 6 Firmen |
| Softwarefirmen, Land und Größe | `find_companies`; Firmensuche des Katalogs mit Folgeseiten | bei 200 Zeilen Land und Größe eingehalten | rund 10 für die Zeilen | Filter nach Stadt taugen kaum. Eine Region lässt sich nicht vollständig erheben. In einer Probe von 40 Firmen fanden sich 20 Personen und 13 gültige Adressen |

Was daraus folgt:

- **Der Satz entscheidet.** Land, Größe und zwei, drei konkrete Leistungs- oder Produktwörter. Ein Branchenwort allein holt Firmen, die es nur im Namen tragen.
- **Größe prüfen, nicht glauben.** Erst suchen, dann das Firmenprofil als Spalte, dann nach dem Band aussortieren. Plane ein, dass ein großer Teil aus dem Band fällt, und such entsprechend breiter.
- **Zwei Spalten aus einem Abruf** (Größe und Ort) kosten nicht mehr als eine.
- **Die Rolle ehrlich benennen.** Bei kleinen Mittelständlern gibt es die gesuchte Leitung oft nicht als eigene Person. Dann die Geschäftsführung aus dem Impressum als Alternative anbieten und im Bericht so nennen. Die verlangte Rolle nie still ersetzen.

## Personen zuerst: Berater, Coaches, Selbstständige

| Zielgruppe der Messung | Bester Weg | Passend | Credits je 100 Leads | Was auffiel |
|---|---|---|---:|---|
| Business-Coaches und Berater, Region | Personensuche von „Leads finden“ mit Branche, Stichwörtern, Größe 1 bis 10 und mehreren Orten | 22 von 25 | 21 | Liefert Name, Rolle, Firma, Domain und Ort. 2 von 25 hatten einen Terminlink oder Kurzlink als Website. Die Adresssuche trug bei Einzelpersonen seltener (2 von 5 gültig) |
| Selbstständige Berater und Trainer | Personensuche; ergänzend Google-Suche und Impressum | 7 von 8 | | Die Suche über LinkedIn-Profile im Katalog trug kaum (1 von 14 Zeilen passend) |

`find_companies` lieferte für diese Zielgruppe große Beratungsgesellschaften statt Einzelpersonen.

## Onlineshops und Marken

| Zielgruppe der Messung | Bester Weg | Passend | Credits je 100 Leads | Was auffiel |
|---|---|---|---:|---|
| Onlineshops einer Nische mit eigener Marke | Google-Suche des Katalogs mit kurzen Marken- und Zertifikatsbegriffen, danach Firmenbeschreibung als Spalte | 19 von 25 | 14 | `find_companies` brachte 0 von 55. Die Kartensuche passt nicht. Die Beschreibung als Spalte trennt Hersteller von Händlern, Studios und Marktplätzen |
| Marken auf einem Marktplatz mit der Firma dahinter | Produktsuche des Marktplatzes, Marke aus dem Titel, Firma über Firmenprofil und Impressum | rund ein Drittel der Marken | 98 | Der Treffer nennt weder Verkäufer noch Firma. Teuer und nur eingeschränkt brauchbar. Vor der Menge sagen |

Shops nach Shop-System gibt es nicht als Weg, siehe `grenzen.md`.

## Anlass: wirbt gerade, stellt gerade ein

Zuerst die Signal-Suche von „Leads finden“, wenn das Konto sie hat. Sonst oder ergänzend der Katalog.

| Zielgruppe der Messung | Bester Weg | Passend | Credits je 100 Leads | Was auffiel |
|---|---|---|---:|---|
| Firmen, die zu einem Thema bei Meta werben | Werbebibliothek über den Katalog, drei bis vier Suchformulierungen, Domain aus der Zielseite der Anzeige | knapp die Hälfte der Werber | 26 | Aussortiert: Portale, Vergleichsseiten, Recruiting, Seiten ohne eigene Website. Eine Quelle mit Feldauswahl war halb so teuer wie der Sammelweg und lieferte je Firma eine Zeile statt sehr langer Antworten |
| Softwarefirmen mit offener Vertriebsstelle | Stellensuche über den Katalog mit mehreren Titelvarianten, danach Firmenprofil je Firma | gut die Hälfte der deutschen Firmen | 36 | Aussortiert: Personalberatungen, Händler, Konzerne mit Sitz im Ausland. Die Suche mit vollem Stellentext je Zeile war ein Vielfaches teurer als eine Quelle, die nur Titel und Firma liefert |

Der Anlass ist der Aufhänger der Mail, kein Beweis für Bedarf. Ein ähnlicher Firmenname reicht nicht als Zuordnung: Die Zielseite der Anzeige oder die Firmenseite der Stelle belegt die Firma. Kennt ein Stellenindex eine Firma nicht, heißt das „unbekannt“, nicht „sucht niemanden“.

## Netzwerke: Coaches und Creator

| Zielgruppe der Messung | Bester Weg | Passend | Credits je 100 Leads | Was auffiel |
|---|---|---|---:|---|
| Coaches mit Instagram, ohne Größenvorgabe | Profilsuche des Katalogs (Follower, Bio und Bio-Link in einem Abruf), dann Impressum der verlinkten Website | 8 von 8 | rund 13 für die Zeilen | Viele Bio-Links führen zu Kalendern oder Linksammlungen. Follower und Bio lassen sich von außen nicht prüfen |
| Ernährungs-Coaches mit 5.000 bis 100.000 Followern | Profilsuche, jeden Kandidaten über das Profil prüfen, Website aus Bio-Link oder Google | rund ein Viertel der geprüften Profile | 100 | Die meisten Konten lagen unter der Grenze. Zahlen aus Verzeichnissen waren oft falsch oder veraltet. Unwirtschaftlich: vor der Menge sagen und das Band weiter fassen oder die Menge senken |
| Coaches über Hashtags | Beiträge zum Hashtag, dann Profil, dann Website | 7 aus 10 geprüften Profilen | | Umständlich: wenige Beiträge je Seite, der Bio-Link kommt erst mit einem weiteren Abruf. Erst nehmen, wenn die Profilsuche nicht reicht |

## Was über alle Zielgruppen gilt

- Die Liste mit einer Spalte lag meist zwischen 14 und 36 Credits je 100 Leads. Zwei Zielgruppen lagen bei rund 100, weil dort die meisten Kandidaten aussortiert werden.
- Rund die Hälfte der Kosten entfiel auf die Suche und Prüfung von Adressen. Deshalb nur für die eine zuständige Person je Firma.
- Von 40 Impressen waren 33 lesbar, 25 nannten die Vertretung. Eine Seite zu lesen kostet einen Bruchteil einer Adresssuche.
- Fast alle Fehlkäufe kamen aus Einzelquellen und aus zu früh gestarteten Mengen: eine teure Abfrage der Website-Technik ohne Ergebnis, Personen fremder Firmen, eine strukturierte Auslese für ein Vielfaches des Seitenlesens. Sammelweg vor Einzelquelle, Probe vor Menge.
