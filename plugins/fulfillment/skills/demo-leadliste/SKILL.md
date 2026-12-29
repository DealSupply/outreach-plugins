---
name: demo-leadliste
description: Erstellt eine lokale Firmenliste mit begründeter Passung als zugesagtes Muster für den ausgewählten Empfänger. Für „Demo-Leadliste“, „Firmenliste als Türöffner“ oder „Wunschkundenliste für den Lead“. Keine eigene Akquiseliste, keine Kampagnensuche und kein Import.
---

# Demo-Leadliste

Bei echten Antworten zuerst `../fulfillment/SKILL.md` (Abschnitt „Nach einer Antwort“) beachten. Übersicht über `outreach-inbox`, dann Auswahl und tatsächlich gesendete Variante prüfen. Ohne Plugin die Auswahl und den Verlauf anhand der Nutzerangaben klären. Bei Empfänger- oder Postfachwechsel stoppen.

Die Liste zeigt, welche Firmen zu den Zielkunden **des Empfängers** passen. Pro Firma einen belegten Grund nennen. Anzahl, Region und Art der Zusage übernehmen. Ein eingerichtetes System oder ein früherer Suchlauf darf nur behauptet werden, wenn belegt. Eine Liste allein ersetzt kein versprochenes System. Für Proben ausschließlich klar gekennzeichnete fiktive Einträge verwenden.

Wissen: `../fulfillment-referenzen/references/recht-und-grenzen.md` (nur Firmendaten),
`../fulfillment-referenzen/references/qualitaet.md`. Beschaffung: nur über DealSupply und nur auf Wegen,
die keine Leads anlegen (Abschnitt „Beschaffen“).

## Geschenk-Modus

Die Liste ist ein Geschenk an den Lead, kein Bestand des Nutzers. Gegenüber dem normalen Ablauf der
Beschaffung (Skill `outreach-data` im Plugin outreach) gilt:

| Schritt der Beschaffung | Im Geschenk-Modus |
|---|---|
| Zielgruppe in Suchmerkmale übersetzen: Rolle, Art der Firma, Größe, Region, Merkmal, Ausschlüsse | **gilt**, für die Kunden des Leads |
| Weg wählen | **gilt**, aber nur Wege, die keine Leads anlegen |
| An wenigen Zeilen proben | **gilt**, nur Firmendaten (siehe unten) |
| Abgleich mit dem eigenen Bestand | **entfällt** (es sind nicht die Leads des Nutzers) |
| Kosten nennen, **harte Obergrenze**, Freigabe | nur bei separatem Beschaffungsauftrag: höchstens 50 Treffer, ein eigener Datenauftrag mit kleiner Obergrenze, zu der der Nutzer vorher Ja sagt. Keine Obergrenze aus früheren Angaben ableiten. |
| Liste in DealSupply bauen, Spalten ergänzen, Adressen suchen und prüfen, Übergabe | **entfällt**: kein Import in die App des Nutzers, keine Kampagne, keine Adressprüfung |

Die Beschaffung endet bei der bereinigten lokalen Tabelle. **Nie** in die App, eine Kampagne, ein CRM oder eine Versandliste importieren, auch nicht über `import_leads`, `import_people`, `import_prospect_entries`, `import_data_rows`, `apply_data_tool`, `add_leads_to_campaign`, ein anderes Werkzeug, das Zeilen in eine Liste legt, oder eine automatische Übergabe. Wege mit zwingendem Import ausscheiden. Keine Ansprache der gelisteten Firmen.

## Ablauf

### 1. Wunschkunde des Leads bestimmen (5 Min.)

Aus den vorhandenen Websitebelegen des Leads: Wem verkauft er? Referenzen, Branchenseiten, Fallstudien, Leistungen.
Den Zielgruppen-Satz bestätigen lassen:
„[Rolle] in [Branche] mit [Größe] in [Region], erkennbar an [Trigger]. Nicht: [Anti-ICP].“

### 2. Beschaffen (15 Min., kleiner Pilot)

Für die Vorschau nur bereits vorliegende freigegebene Firmendaten prüfen. Fehlende Treffer als Lücke nennen. Nicht zum normalen Einstieg der Beschaffung zurückspringen: die vorstehende Tabelle ist eine Checkliste, keine Übergabe. Keine Datenbankübernahme, keine reguläre Vergleichssuche und keine automatische Ansprache.

Bei gesonderter Beschaffung führt ausschließlich die Hauptsitzung `demo-leadliste` aus. Keine Käufe in Unteraufträgen. **Kein Rücksprung** in den regulären Suchprozess oder Weg-Skills. Wähle einen importfreien Weg:

- Nutze für die lokale Prüfung nur freigegebene Auszüge oder Ergebnisse aus DealSupply. Notiere je Betrieb Website, Merkmal, Fundstelle und Datum. Keine privaten Kontakte.
- Wenn verfügbar `find_companies` mit Land, Zielmerkmal und Größe im Suchsatz sowie kleinem `limit` verwenden, im richtigen Workspace. Nur Firmendaten prüfen und nie übernehmen. Keine Suche mit automatischer Listenanlage (die Kartensuche, die Personenübernahme und die Signal-Suche von „Leads finden“ legen Leads an und scheiden aus).
- Mit Datenkatalog (`search_data_tools` in der Werkzeugliste, sonst fehlt er; ältere Server melden ihn zusätzlich als `data_catalog` in `ping`) und eigenem Beschaffungsauftrag: Ein Abruf über `run_data_tool` liefert Firmenzeilen in den Chat, ohne Leads anzulegen. Auftrag mit kleiner Obergrenze öffnen, das Ja des Nutzers abwarten, Bedienung nach `outreach-data`. `import_data_rows`, `apply_data_tool` und jedes andere Werkzeug, das Zeilen in eine Liste legt, nie verwenden.
- Ohne brauchbaren Zugang nur vorhandene Materialauszüge auswerten. Bei fehlender Abdeckung eine gezielte Änderung der Kategorie und die Restlücke zeigen. Keine automatische Nachprobe.

Nur bei einem eigenen zusätzlichen Beschaffungsauftrag einen **importfreien** Weg aus dem Katalog wählen. Quellen und Konditionen vorab belegen. Kosten einschließlich Nachproben in einem Datenauftrag mit kleiner, bestätigter Obergrenze halten. Credits nur bei einem eigenen, präzise begrenzten und bestätigten Auftrag für einen importfreien Weg. Jeder weitere Versuch benötigt ein neues Ja innerhalb des Deckels. Keine bezahlte Suche, wenn Kosten unklar oder nicht begrenzbar sind. Unterhalb der Zielmenge lieber die belegte Teilmenge mit Lücke nennen. Bei ausschließlich falschen Treffern Filterkorrektur vorschlagen und stoppen. Keine Firmen erfinden oder fehlende Menge als geliefert markieren.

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

1. „So findet ein Lead-System passende Kunden für [Lead]“, Entwurfs-Hinweis von [Absender]
2. Der Wunschkunde (ICP-Satz) und woran das System ihn erkennt
3. Tatsächlich belegte Anzahl, Region und Stand der Daten
4. Bis zu 10 geprüfte Einträge als Vorschau mit „Warum passend“
5. Was als Nächstes möglich wäre (mehr Regionen, laufende Suche), nur nach Angaben des Nutzers

Die vollständige CSV lokal und getrennt von der Vorschauseite halten. Ohne Dateizugriff eine Tabelle im Chat zeigen, nicht als erzeugte CSV bezeichnen. Keine vollständige Liste veröffentlichen oder automatisch anhängen.

### 5. Lokal prüfen und stoppen

`qualitaet.md` nur als Checkliste verwenden. In der getrennten Empfängerversion Spalten, Dubletten, Quellen, tatsächliche Anzahl und mindestens fünf Einträge (bei kürzeren Listen alle) gegen die Belege prüfen. Keine internen Spalten, aktiven Tabellenformeln oder Daten früherer Fälle. Fehlende Prüfungen benennen. Kein Kampagnenimport, kein Upload, kein Speichern am Lead oder im Postfach, kein Versand.
