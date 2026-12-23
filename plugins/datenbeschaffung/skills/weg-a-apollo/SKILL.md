---
name: weg-a-apollo
description: Ergänzt nach der Quellenstrategie bei Bedarf B2B-Personen aus Apollo. Prüft aktuelle Rolle, Firma und Status der geschäftlichen E-Mail im Export. Nur über den Datenbeschaffungs-Einstieg, keine automatische Anreicherung.
---

# Weg A (Apollo) — B2B-Entscheider mit Kontaktdaten ab Werk

Für B2B-Dienstleister, Agenturen, Kanzleien, Systemhäuser, SaaS, Industrie. Der Unterschied zu
`weg-a-b2b-google`: Hier wird nicht erst die Domain gefunden und dann das Impressum gescrapt —
Name, Position, E-Mail samt Prüfstatus, Firmennummer, Website und LinkedIn können im selben Export stehen. Fehlende Werte als Lücke ausweisen.

**Vor Apollo:** Bei Geschenk oder persönlicher Demo zu `demo-leadliste`, kein Kontoabruf oder Import. Sonst über `datenbeschaffung-quellenstrategie` in DealSupply Firmenmerkmale mit `find_companies` prüfen, Rollen gezielt über `outreach-personensuche` auf den Firmendomains suchen. Apollo nur für eine belegte Lücke etwa bei Technologie und Seniorität, auf ausdrücklichen Wunsch oder ohne DealSupply-Konto. Ein bestehender Zugang allein ist kein Auftrag.

`datenbeschaffung-pilot` vergleicht vor der Menge dieselben Rollen, tatsächlichen Branchenfilter und Firmensitze. Personenstandort separat halten. Zusätzliche passende Entscheider und neue Firmen getrennt ausweisen. Ein Profil belegt keine verifizierte E-Mail. Nur eine Adresse je Firma für diesen Test, keine Mobilnummern.

**Für Industrie zuerst Maps prüfen:** `Maschinenbau` in Baden-Württemberg lieferte auf Google Maps
85 % passende Firmen, 95 % davon mit Adresse, für 0,0036 $ je Firma (Test 11.10.2026).

**Ohne Apollo-Zugang: Datenbanken über Apify** (`apify-actors.md`, Abschnitt B2B-Datenbanken).
Gleiche Filter wie Apollo, Abrechnung je Lead, beim getesteten Anbieter mindestens 100 Leads plus Startgebühr. Auch eine kleinere Probe kostet dort also den Preis für 100 Leads. Zwei harte Regeln: Actors mit Vollzugriff auf das
Konto nie freigeben; Adressen mit Hinweis `geratene-adresse` nur nach Verifizierung übernehmen
(im Test waren 23 von 51 unzustellbar). Branchen-Filter im Pilot prüfen: „Mechanical or Industrial
Engineering“ lieferte Bauingenieure.

Voraussetzungen vom Master: bestätigter ICP-Satz + Anti-ICP, passender Apollo- oder Apify-Zugang, Vorab-Abgleich gelaufen (`check_leads_exist` bzw. `export_leads(format="index")` + `dedup.py`, falls MCP verbunden). Der Lauf beim Anbieter (Apify o. ä.) geschieht im eigenen Konto des Kunden außerhalb von DealSupply; Kosten fallen dort an, kostenpflichtige Läufe nur nach ausdrücklicher Freigabe genau dieses Umfangs. Ohne DealSupply (Modus vom Master) ersetzt die eigene Sperrliste den Vorab-Abgleich, jede Zeile braucht am Ende eine Adresse, und wo hier steht, dass die Recherche die Adresse sucht, schließen `impressum-enrichment` bzw. `kontaktseiten-fallback` die Lücke (`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

## Schritt 0 — Zugriffsweg

Ist der **Apollo-MCP-Connector** verbunden, wird Apollo nicht über die eigene Oberfläche bedient:
Filter, Suche, Anreicherung und Export laufen über den Connector. Ohne Connector dieselben Filter
in der Apollo-UI setzen und dort als CSV exportieren — die weiteren Schritte sind identisch.

## Schritt 1: Credit-Ökonomie vor der ersten Suche

Alle folgenden Preise und Gratisangaben sind historische Kursbeispiele. Aktuellen Tarif für Suche, Export und Anreicherung getrennt prüfen. Vor jeder kostenpflichtigen Stufe genaue Filter, Menge und harten Credit- oder Gelddeckel ausdrücklich bestätigen lassen und technisch begrenzen (`../datenbeschaffung-referenzen/references/zugriff.md`). Kein ungedeckelter Wechsel von Apollo zu Apify.

| Vorgang | Kosten |
|---|---|
| Personen-/Firmensuche, Filter beliebig oft ändern, Ergebnisse ansehen | **kostenlos, unbegrenzt** |
| Export ohne Kontaktdaten (zum Gegenprüfen der Liste) | **kostenlos** |
| E-Mail-Enrichment je Treffer (Firmennummer meist mit dabei) | **1 Credit** |
| Mobilnummer je Treffer | **8 Credits** |

Credits werden nur bei erfolgreichem Fund abgezogen — keine E-Mail, kein Credit.

Pläne (Stand der Kurs-Lektion, vor dem Kauf prüfen): Free 75 Credits zum Antesten, Basic ca. 65 $
monatlich bzw. 49 $ bei Jahreszahlung mit **2.500 Credits pro Monat**. Diese 2.500 sind das
Monatskontingent und damit die Obergrenze angereicherter Leads — nicht „unbegrenzt". Nicht
verbrauchte Credits nicht als Rücklage für den Folgemonat einplanen.

**Mobilnummern hier grundsätzlich nicht ziehen**: 8 Credits sind 8 E-Mails. Wenn Mobilnummern
gebraucht werden, entscheidet das `enrichment-waterfall` — und nur für die Spitze der Liste.

## Schritt 2 — ICP in Filter übersetzen

Nach den Dimensionen aus `../datenbeschaffung-referenzen/references/icp.md`: Rolle (Geschäftsführer, Inhaber, CEO),
Branche des KUNDEN, Größe (Mindest-Mitarbeiterzahl setzen), Region, Trigger. Anti-ICP wird zum
Ausschluss — der wirksamste Hebel sind **Branchen-/SIC-Code-Ausschlüsse** (belegtes Beispiel:
reine SaaS- und Softwarefirmen aus einer Systemhaus-Suche werfen, ohne die Branchenbreite zu
verlieren). Zusätzlich immer: **ein Kontakt pro Firma**.

Technologie- und Ads-Filter (nutzt Facebook Ads, hat Tool X installiert) erst zuschalten, wenn die
Grundmenge steht — und danach die Trefferzahl prüfen. Belegt: ein Facebook-Ads-Filter drückte eine
Regionssuche auf null und deutschlandweit auf 34 Treffer; solche Filter fliegen dann wieder raus.

## Schritt 3 — Test-Treppe (Pflicht-Ablauf)

Nie sofort 1.000 Leads anreichern. Jede Stufe endet mit einem Urteil des Nutzers:

| Stufe | Menge | Credits | Prüfung |
|---|---|---|---|
| 1 | 10–25 | 0 | ICP-Check von Hand: Firmen googeln. **Ziel ≥ 8 von 10 passen.** Darunter: Filter schärfen, wiederholen |
| 2 | dieselben 10 | ≤ 10 | Rollen, Firmenzuordnung und Adressstatus im Export prüfen. Keine Testmail, kein Anruf. |
| 3 | 100 | 0, dann ≤ 100 | Nach Pilotentscheidung zuerst die Passung im Export prüfen, dann gezielt anreichern |
| 4 | 500 bis 1.000 | entsprechend | Erst nach bestandener Stufe 3 und eigenem Angebot |

Nur tatsächlich kostenlose Vorschauen zum Filtern nutzen. Ein Ja zur Vorschau deckt keine Anreicherung ab.

## Schritt 4 — Roh-CSV bauen

Der Export liefert Vorname, Nachname, Position, Firma, E-Mail samt Status, Firmentelefon, Website,
LinkedIn-URL, Standort und Mitarbeiterzahl. Daraus das eine Format aus `csv-spalten.md` bauen:
Datensätze als JSON mit den generischen Schlüsseln (`email`, `firstName`, `lastName`, `company`,
`website`, `phone`, `city`) ablegen, dann

```
python3 ../datenbeschaffung-referenzen/scripts/build_csv.py --in apollo.json \
  --quelle "apollo <datum>" --keep email_status --out leads-<nische>-<region>-<datum>.csv
```

LinkedIn-URL, Position und Mitarbeiterzahl als Zusatzspalten (`linkedin_url`, `position`,
`mitarbeiter`) mitführen — sie wandern als Custom-Attribute mit und tragen die Personalisierung.

Den Adressstatus aus Apollo im JSON als `email_status` ablegen. Ohne `--keep email_status` lässt das
Skript ihn weg, und schon geprüfte Adressen würden noch einmal bezahlt geprüft.

**Personalisierungs-Hebel** (Kurshandbuch Kap. 4): Funding-Runde, letzter LinkedIn-Post der Person,
Tech-Stack, neue Einstellungen. Der Export bringt Rolle, LinkedIn-Profil und Mitarbeiterzahl mit;
den Rest notiert der Nutzer je Lead von Hand oder mit der KI aus LinkedIn und Website (`../datenbeschaffung-referenzen/references/personalisierung.md`).
Neue Einstellungen gehören in den Filter, in die Mail nur bei einem Recruiting-Angebot (`icp.md`).

## Schritt 5 — Übergabe

An `listen-qualitaet` — immer. Dabei erwähnen, dass Apollo einen E-Mail-Status mitliefert: Adressen
mit Status „verified" müssen dort nicht erneut kostenpflichtig verifiziert werden.

## Bekannte Fallen

- **Dieselbe Firma mehrfach** in der Ergebnisliste: kostet doppelt Credits und schickt zwei Mails
  ins selbe Haus — ein Kontakt pro Firma erzwingen, bevor angereichert wird.
- **Zu kleine Betriebe** rutschen durch (Zwei-Personen-Firmen) — Mindestgröße nachziehen, solange
  es noch nichts kostet.
- **Anreichern vor dem ICP-Check**: Filterarbeit ist gratis, das Enrichment nicht. Alles Ausprobieren
  gehört vor den ersten Credit.
- **Impressum-Lauf on top**: für Leads mit persönlicher Adresse überflüssig. `impressum-enrichment`
  nur für die Lücke oder wenn Firmendaten (Adresse, HRB, USt-Id) gebraucht werden.
