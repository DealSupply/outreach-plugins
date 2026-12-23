---
name: demo-leadliste
description: Erstellt eine lokale Firmenliste mit begründeter Passung als zugesagtes Muster für den ausgewählten Empfänger. Für „Demo-Leadliste“, „Firmenliste als Türöffner“ oder „Wunschkundenliste für den Lead“. Keine eigene Akquiseliste, keine Kampagnensuche und kein Import.
---

# Demo-Leadliste

Bei echten Antworten zuerst `../fulfillment/SKILL.md` (Abschnitt „Nach einer Antwort“) beachten. Übersicht über `outreach-inbox`, dann Auswahl und tatsächlich gesendete Variante prüfen. Ohne Plugin die Auswahl und den Verlauf anhand der Nutzerangaben klären. Bei Empfänger- oder Postfachwechsel stoppen.

Die Liste zeigt, welche Firmen zu den Zielkunden **des Empfängers** passen. Pro Firma einen belegten Grund nennen. Anzahl, Region und Art der Zusage übernehmen. Ein eingerichtetes System oder ein früherer Suchlauf darf nur behauptet werden, wenn belegt. Eine Liste allein ersetzt kein versprochenes System. Für Proben ausschließlich klar gekennzeichnete fiktive Einträge verwenden.

Wissen: `../fulfillment-referenzen/references/recht-und-grenzen.md` (nur Firmendaten),
`../fulfillment-referenzen/references/qualitaet.md`. Beschaffung: Plugin **datenbeschaffung**
(Fachreferenzen nur bei Verfügbarkeit).

## Geschenk-Modus der Datenbeschaffung

Die Liste ist ein Geschenk an den Lead, kein Bestand des Nutzers. Gegenüber dem normalen Ablauf
von `datenbeschaffung` gilt:

| Schritt in `datenbeschaffung` | Im Geschenk-Modus |
|---|---|
| Phase 1: ICP mit Rolle, Branche, Größe, Region, Trigger, Anti-ICP | **gilt**, für die Kunden des Leads |
| Phase 2: Weg wählen | **gilt** |
| Phase 2b: Datenumfang | **gilt**, nur Firmendaten (siehe unten) |
| Phase 3: Abgleich mit dem eigenen Bestand | **entfällt** (es sind nicht die Leads des Nutzers) |
| Phase 4: Kosten nennen, **harter Deckel**, Freigabe | nur bei separatem Beschaffungsauftrag: höchstens 50 Treffer, externe Gesamtkosten höchstens 2 USD und nur nach ausdrücklicher Zustimmung. Kein Kreditbudget aus USD ableiten. |
| Phase 5: `listen-qualitaet`, Verifizierung, Import | **entfällt**: kein Import in die App des Nutzers, keine Kampagne, keine E-Mail-Verifizierung |

Die Datenbeschaffung endet bei der bereinigten lokalen Tabelle. **Nie** in die App, eine Kampagne, ein CRM oder eine Versandliste importieren, auch nicht über `import_leads`, `import_people`, `import_prospect_entries`, `add_leads_to_campaign` oder eine automatische Übergabe. Wege mit zwingendem Import ausscheiden. Dazu gehört die Google-Maps-Suche in DealSupply: `start_prospect_search` legt die Treffer sofort als Leads im Konto des Nutzers an und bucht Credits. Auch `import_similar_companies` legt Leads an und bucht Credits. Beide hier nicht verwenden. Keine Ansprache der gelisteten Firmen.

## Ablauf

### 1. Wunschkunde des Leads bestimmen (5 Min.)

Aus der Website des Leads: Wem verkauft er? Referenzen, Branchenseiten, Fallstudien, Leistungen.
ICP-Satz nach dem Muster aus `datenbeschaffung` bestätigen lassen:
„[Rolle] in [Branche] mit [Größe] in [Region], erkennbar an [Trigger]. Nicht: [Anti-ICP].“

### 2. Beschaffen (15 Min., kleiner Pilot)

Für die Vorschau nur bereits vorliegende freigegebene Firmendaten prüfen. Fehlende Treffer als Lücke nennen. Nicht zum normalen Einstieg `datenbeschaffung` zurückspringen: die vorstehende Tabelle ist eine Checkliste, keine Übergabe. Keine Datenbankübernahme, keine reguläre Vergleichssuche und keine automatische Ansprache.

Bei gesonderter Beschaffung bleibt `demo-leadliste` selbst für die Ausführung zuständig. **Kein Rücksprung** in den regulären Suchprozess oder Weg-Skills. Wähle einen importfreien Weg:

- Mit freigegebener öffentlicher Websuche kleine Stichproben passender Fachverzeichnisse oder Firmenwebsites von Hand prüfen. Je Betrieb die eigene Website, das belegte Merkmal, die Fundstelle und das Datum in der lokalen Arbeitstabelle dokumentieren. Keine privaten Kontakte. Nur kostenlose Abfragen ohne Upload von Kundenmaterial.
- Wenn verfügbar `find_companies` mit Land, Zielmerkmal und Größe im Suchsatz sowie kleinem `limit` verwenden, im richtigen Workspace. Nur Firmendaten prüfen und nie übernehmen. `find_companies` bucht keine Credits und legt keine Leads an. Rechnet der Workspace nach BYOK ab (`billing_mode: byok`), lehnt das Werkzeug mit `byok_account` ab. Ein Credit-Konto mit eigenem KI-Schlüssel ist nicht betroffen. Es liefert Name, Domain und die Zahl bekannter Adressen, aber weder Ort noch Telefon. Beides auf der Website der Firma nachlesen und dort auch die Passung prüfen. Ohne `limit` kommen 50 Firmen. Mit einem Suchsatz nicht weiterblättern, sondern den Satz enger fassen. Keine Suche mit automatischer Listenanlage. Für einen externen, explizit beauftragten Anbieter nur bei nachweislich importfreier Rückgabe und durchsetzbarem Kostendeckel die Datenbeschaffungsreferenz für den jeweiligen Anbieter benutzen, nicht den normalen Einstieg starten.
- Ohne brauchbaren Zugang nur vorhandene Materialauszüge auswerten. Bei fehlender Abdeckung eine gezielte Änderung der Kategorie und die Restlücke zeigen. Keine automatische Nachprobe.

Nur bei einem eigenen zusätzlichen Beschaffungsauftrag einen **importfreien** Weg aus dem Katalog wählen. Quellen und Konditionen vorab belegen. Externe Kosten einschließlich Nachproben zusammen auf 2 USD begrenzen. Interne Credits nur bei einem eigenen, präzise begrenzten und bestätigten Angebot für einen importfreien Weg. Jeder weitere Versuch benötigt ein neues Ja innerhalb des Deckels. Keine bezahlte Suche, wenn Kosten unklar oder nicht begrenzbar sind. Unterhalb der Zielmenge lieber die belegte Teilmenge mit Lücke nennen. Bei ausschließlich falschen Treffern Filterkorrektur vorschlagen und stoppen. Keine Firmen erfinden oder fehlende Menge als geliefert markieren.

### 3. Bereinigen und begründen (10 Min.)

- Nur Firmendaten: Firma, Website, Ort, allgemeine Kontaktadresse (info@, kontakt@) bzw. Telefon aus
  dem Impressum, Google-Bewertung falls vorhanden. **Keine Namen von Privatpersonen, keine
  persönlichen Adressen, keine Mobilnummern.**
- Je Firma eine Spalte „Warum passend“ mit einem belegten Merkmal (z. B. „Website von 2016, keine
  Online-Buchung“, „wächst: 3 offene Stellen“). Positiv und sachlich formulieren.
- Dubletten und unpassende Firmen entfernen. Lieber 30 gute als 50 gemischte.
- Den Lead selbst und seine bekannten Kunden (Referenzseite) aus der Liste nehmen.

### 4. Darstellen

Eine Seite (HTML, schlicht, Grundlage `../fulfillment-referenzen/references/webseiten-bauplan.md`):

1. „Passende Firmen für [Lead]“, Entwurfs-Hinweis von [Absender]
2. Der Wunschkunde (ICP-Satz) und woran man ihn erkennt
3. Tatsächlich belegte Anzahl, Region und Stand der Daten
4. Bis zu 10 geprüfte Einträge als Vorschau mit „Warum passend“
5. Was als Nächstes möglich wäre (mehr Regionen, laufende Suche), nur nach Angaben des Nutzers

Die vollständige CSV lokal und getrennt von der Vorschauseite halten. Ohne Dateizugriff eine Tabelle im Chat zeigen, nicht als erzeugte CSV bezeichnen. Keine vollständige Liste veröffentlichen oder automatisch anhängen.

### 5. Lokal prüfen und stoppen

`qualitaet.md` nur als Checkliste verwenden. In der getrennten Empfängerversion Spalten, Dubletten, Quellen, tatsächliche Anzahl und mindestens fünf Einträge (bei kürzeren Listen alle) gegen die Belege prüfen. Keine internen Spalten, aktiven Tabellenformeln oder Daten früherer Fälle. Fehlende Prüfungen benennen. Kein Kampagnenimport, kein Upload, kein Speichern am Lead oder im Postfach, kein Versand.
