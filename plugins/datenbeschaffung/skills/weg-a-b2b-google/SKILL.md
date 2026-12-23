---
name: weg-a-b2b-google
description: Weg A des Datenbeschaffungs-Pakets — B2B-Dienstleister (Agenturen, Kanzleien, Beratungen, IT-Dienstleister, Makler, Planungsbüros) über Google-SERP-Scraping beim Anbieter (manueller Weg über Apify, CSV, Import) plus Impressum-Anreicherung für Kontaktdaten. Wird vom Datenbeschaffungs-Master geladen, nie direkt vom Nutzer ausgelöst.
---

# Weg A — B2B-Dienstleister über Google

Der Weg für Firmen, die man über ihre Website findet, nicht über einen Maps-Eintrag: Agenturen,
Kanzleien, Beratungen, Systemhäuser, Makler-, Architektur- und Ingenieurbüros. SERP liefert
Domains; Kontaktdaten kommen danach optional über `impressum-enrichment` (ab MCP 4.0.0 kann
auch die Recherche der Plattform sie suchen). Der Ablauf ist
manuell: Actor im eigenen Apify-Konto starten, Ergebnis prüfen, als CSV an `listen-qualitaet`, von
dort Import nach DealSupply (Oberfläche oder MCP `import_leads`).

Voraussetzungen vom Master: bestätigter ICP-Satz, Zugriffsweg steht (`../datenbeschaffung-referenzen/references/zugriff.md`),
Vorab-Abgleich gelaufen (`check_leads_exist` bzw. `export_leads(format="index")` + `dedup.py`, falls MCP verbunden). Der Lauf beim Anbieter (Apify o. ä.) geschieht im eigenen Konto des Kunden außerhalb von DealSupply; Kosten fallen dort an, kostenpflichtige Läufe nur nach ausdrücklicher Freigabe genau dieses Umfangs. Ohne DealSupply (Modus vom Master) ersetzt die eigene Sperrliste den Vorab-Abgleich, jede Zeile braucht am Ende eine Adresse, und wo hier steht, dass die Recherche die Adresse sucht, schließen `impressum-enrichment` bzw. `kontaktseiten-fallback` die Lücke (`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

`datenbeschaffung-quellenstrategie` prüft zuerst in DealSupply die beschriebene Leistung über `find_companies`, bei lokalen Anbietern passende einzelne Maps-Kategorien. Google ergänzt nur belegte Lücken wie spezialisierte Leistungsseiten, eine ausdrücklich gewünschte Suche oder die Beschaffung ohne DealSupply-Konto. Geschenk oder persönliche Demo direkt an `demo-leadliste`, nie importieren.

`datenbeschaffung-pilot` erhält je Suchvariante neue passende Firmendomains samt Leistungsbeleg und Fund-URL. Eine Stadt im Seitentitel kann bloß das Einsatzgebiet sein. Weder Sitz noch Branchenzuordnung aus der Suchphrase übernehmen. Bei fehlenden Personen statt fehlenden Firmen die Rollen auf bekannten Domains prüfen, nicht nochmals die Firmen suchen.

## Schritt 1 — Query-Strategie je Branche

Zwei bis drei Varianten je Branche, immer mit Stadt. Die dritte ist optional und wird bei knappem
Budget zuerst gestrichen.

| Branche | Query-Varianten (für `--keywords`) |
|---|---|
| Recruiting / Personalvermittlung | Recruiting Agentur, Personalvermittlung, Headhunter |
| Personalberatung | Personalberatung, Executive Search, Personalberater |
| Zeitarbeit | Zeitarbeitsfirma, Personaldienstleister, Arbeitnehmerüberlassung |
| Marketingagentur | Marketingagentur, Marketing Agentur, Online Marketing Agentur |
| Werbeagentur | Werbeagentur, Kreativagentur, Full-Service Agentur |
| PR-Agentur | PR Agentur, PR-Agentur, Presseagentur |
| Social-Media-Agentur | Social Media Agentur, Social-Media-Agentur, Social Media Marketing |
| SEO-Agentur | SEO Agentur, SEO-Agentur, Suchmaschinenoptimierung |
| Webdesign / Digitalagentur | Webdesign Agentur, Webdesign, Webagentur |
| IT-Dienstleister | IT-Dienstleister, IT Systemhaus, IT-Service |
| Softwareentwicklung | Softwareentwicklung, Software Agentur, App Entwicklung |
| Unternehmensberatung | Unternehmensberatung, Managementberatung, Strategieberatung |
| Steuerberater | Steuerberater, Steuerkanzlei, Steuerberatung |
| Anwaltskanzlei | Anwaltskanzlei, Rechtsanwalt, Wirtschaftskanzlei |
| Finanzberatung | Finanzberater, Finanzberatung, Vermögensberater |
| Versicherungsmakler | Versicherungsmakler, Versicherungsberater, Versicherungsagentur |
| Immobilienmakler | Immobilienmakler, Immobilienbüro, Makler |
| Architekturbüro | Architekturbüro, Architekt, Architektur |
| Ingenieurbüro | Ingenieurbüro, Ingenieurgesellschaft, Planungsbüro |
| E-Commerce-Agentur | E-Commerce Agentur, Online-Shop Agentur, Shopify Agentur |
| Film / Video | Filmproduktion, Videoproduktion, Imagefilm |
| Business-Fotografie | Business Fotograf, Werbefotograf, Corporate Fotografie |
| Eventagentur | Eventagentur, Veranstaltungsagentur, Event Management |
| Druckerei | Druckerei, Digitaldruck, Offsetdruck |
| Übersetzung | Übersetzungsbüro, Übersetzungsagentur, Übersetzer |

Branche nicht in der Tabelle: dasselbe Muster ableiten — Branchenname, deutsches Synonym,
Leistungsvariante. Formulierungsregeln und die `-site:`-Obergrenze stehen in
`../datenbeschaffung-referenzen/references/erfahrungswerte.md`; Queries nicht von Hand bauen:

```
python3 ../datenbeschaffung-referenzen/scripts/build_queries.py --keywords "Recruiting Agentur,Personalvermittlung,Headhunter" \
  --cities "München" --exclude 8
```

## Schritt 2 — Pilot (Pflicht)

Eine Stadt, alle Query-Varianten in EINEM Lauf (eine Query je Zeile im Multi-Query-Feld des
Actors). Actor: **Primär aus `../datenbeschaffung-referenzen/references/apify-actors.md`** (SERP-Kategorie) — dort steht
auch die Schreibweise des Länder-Codes, die sich zwischen Primär und Fallback unterscheidet.
5 Seiten je Query (`erfahrungswerte.md`), ein Land pro Lauf. Kosten vorher nennen
(`../datenbeschaffung-referenzen/references/kosten.md`: SERP-Discovery für eine Nische DACH-weit bleibt unter 1 $),
harter Deckel ≤ 0,50 $ für den Piloten.

```
python3 ../datenbeschaffung-referenzen/scripts/process_serp.py --in serp-pilot.json --out domains-pilot.csv --report
```

Auswertung gegen den ICP: Unter rund 70 % Fit die Queries schärfen (spezifischer statt mehr Seiten). Auch darüber erst den zusätzlichen Ertrag und die Probe mit `datenbeschaffung-pilot` bewerten. Jede Wiederholung neu anbieten. Der `--report` nennt die häufigsten gefilterten
Domains — Portale, die durchgerutscht sind, gehören in `noise-domains.md`, bevor skaliert wird.

Kein Lead ist, was zwar eine eigene Website hat, aber selbst kein Dienstleister ist: Verzeichnis
oder Portal, Jobbörse, Branchenverband oder Kammer (IHK, HWK), reine SaaS-Plattform,
Franchise-Zentrale ohne Standort, News- oder Lexikonartikel über die Branche.

## Schritt 3 — Skalierung

Gleiche Queries, Städteliste aus `../datenbeschaffung-referenzen/references/staedte.md`, ein Land je Lauf (der
Länder-Code gilt pro Lauf, deshalb DE/AT/CH getrennt starten — parallel ist erlaubt).
Alle Stadt-mal-Query-Kombinationen eines Landes gehen in EINEN Lauf; das spart Actor-Overhead,
nicht Geld. Danach alle Datasets zusammenführen und einmal durch `process_serp.py` schicken —
der Dedup auf Root-Domain wirkt dadurch über Städte hinweg.

Vor Pilot und Menge jeweils den aktuellen Seitenpreis prüfen und die genauen Queries, Seiten und Länder samt hartem Gesamtdeckel bestätigen lassen. Pro Land nur den genehmigten Teilbetrag setzen. Läuft ein Lauf länger: Status prüfen, nicht neu starten.

## Schritt 4 — Kontaktdaten holen (optional)

Ab MCP 4.0.0 gibt es zwei Wege, Entscheidung nach `datenumfang.md`, „Die Kontaktlücke“
(SERP-Domains haben keine Kontaktdaten, ab etwa 50 Domains ist der Impressum-Lauf meist billiger):

- **Vorab anreichern:** die Domain-CSV aus Schritt 3 an `impressum-enrichment` geben (dort stehen
  Actor, Betriebsregeln und Kosten). Auf älteren Servern der einzige Weg.
- **Ohne Anreicherung:** die Domain-CSV direkt in `build_csv.py` geben (`--in domains.csv`,
  Schritt 5); die Recherche sucht die Adresse.

Beim Anreichern: Wichtig: **Domain-Liste vorher gegen den Bestand abgleichen** (`check_leads_exist`
mit `domains`, oder `dedup.py` gegen `export_leads(format="index")`) — bekannte Leads dürfen keine
Anreicherung kosten. Nicht-DACH-Domains und Onepager ohne Impressum landen im
`kontaktseiten-fallback`, nicht in einer zweiten Impressum-Runde.
`dedup.py` hier mit `--drop-known-domains-ohne-email` starten. Ohne diese Option markiert das Skript
viele bekannte Firmen nur, und du bezahlst ihre Anreicherung noch einmal.

## Schritt 5 — Roh-CSV bauen

```
python3 ../datenbeschaffung-referenzen/scripts/build_csv.py --in impressum.json \
  --quelle "apify:<serp-actor>+impressum <datum>" --land <de|at|ch> --keep email_status \
  --out leads-<branche>-<region>-<datum>.csv
```

Vorher bei Zeilen mit `email_status` UNDELIVERABLE die Adresse in `impressum.json` leeren. Mit
`--keep email_status` bleibt sichtbar, welche Adressen schon geprüft sind. Ohne die Spalte gehen unzustellbare Adressen
unbemerkt in den Versand, und geprüfte Adressen werden noch einmal bezahlt geprüft.

**Personalisierungs-Hebel** (Kurshandbuch Kap. 4): Der Suchtreffer selbst trägt keinen. Funding,
LinkedIn-Post, Tech-Stack und neue Einstellungen notiert der Nutzer je Lead von Hand oder mit der
KI aus LinkedIn und Website (`../datenbeschaffung-referenzen/references/personalisierung.md`).

## Schritt 6 — Übergabe

An `listen-qualitaet` — immer, ohne Ausnahme: Qualitätsstufe, Verifizierung und Import (Oberfläche
oder `import_leads`, optional mit `create_list`/`list_id`). Diesem Skill gehört kein Qualitäts-Urteil
und keine Übergabe.

## Bekannte Fallen

- **Zu viele `-site:`-Ausschlüsse leeren das Ergebnis.** Über 8–10 je Zeile liefert der Actor
  nichts zurück — die Filterung gehört in `process_serp.py`, nicht in die Query.
- **Leere Trefferseiten weiter hinten sind normal** (Google liefert ab Seite 4–5 oft nichts mehr).
  Kein Fehler, kein Neustart — die Seiten sind bereits bezahlt.
- **Google-Titel ist kein Firmenname.** `build_csv.py` normalisiert, aber SEO-Titel wie
  „Marketingagentur München | Ihre Nr. 1" ergeben keinen brauchbaren `companyClean` — solche
  Zeilen markiert die Qualitätsstufe, hier nicht von Hand nacharbeiten.
- **Die SERP-Stufe kennt keine Firmengröße.** Der Größen-Filter des ICP greift erst über
  die Qualifizierung der Plattform (Website, Impressum) — im Piloten nicht darauf warten.
