---
name: datenbeschaffung-individuell
description: >-
  Prüft eine besondere Quelle für eine Leadliste, etwa ein Fachverzeichnis, eine Ausstellerliste, ein Partnerregister oder einen eigenen Export. Für Fälle, in denen kein vorhandener Weg die konkrete Lücke schließt. Über datenbeschaffung-quellenstrategie aufrufen, keine automatische Beschaffung.
---

# Die passende Sonderquelle prüfen

**Geschenk-Modus oder persönliche Demo:** vor Kontoabfrage, Beschaffung oder Upload an `demo-leadliste` übergeben und stoppen. Nie importieren. Bei einer Beratungsfrage nur den Vorschlag liefern.

## 1. Benennen, was fehlt

Aus `datenbeschaffung` und dem Kundengespräch v1 Zielprofil, Ausschlüsse, Region, Zeitraum, Mindestkontakt und gewünschte Übergabe übernehmen. Mit `datenbeschaffung-quellenstrategie` zuerst prüfen, was DealSupply über Firmenmerkmale, Rollen, einzelne echte Maps-Kategorien, ähnliche Firmen oder Signale abdeckt. Bei passendem `weg-*` dorthin zurückgeben. Eine fehlende Verbindung ist kein Beleg für fehlende Treffer.

Nur weitergehen, wenn die verbleibende Lücke belegt ist, der Nutzer die eigene Quelle ausdrücklich wünscht oder kein DealSupply-Konto hat. Ein fehlendes Merkmal bei bekannten Firmen erfordert keine neue Firmenliste. Erkläre im Chat den erwarteten Zusatznutzen und die Grenze der Quelle.

> „Wir haben bereits Anlagenbauer in deiner Region. Uns fehlt der Nachweis, wer als Servicepartner für diese Maschinen gelistet ist. Ich würde zuerst die Partnerliste mit unseren Treffern vergleichen. Sie belegt die Partnerschaft, nicht den aktuellen Bedarf.“

## 2. Quelle und Datentyp bestimmen

Einen vorhandenen Export oder eine erlaubte öffentliche Vorschau zuerst prüfen. Nur tatsächlich angezeigte Kategorien, Filter und Felder übernehmen. Vor einer kostenpflichtigen Vorschau gilt bereits Schritt 3. Keine Zugänge anfordern, geschützten Inhalte umgehen oder Listen an unbekannte Dienste hochladen.

| Quelle | Was eine Zeile wirklich ist | Wie daraus eine Firma wird |
|---|---|---|
| Messeverzeichnis | Aussteller bei einer bestimmten Veranstaltung | Ausgabe, Stand und Ausstellerseite sichern. Mehrere Stände desselben Betreibers zusammenführen. Mitaussteller getrennt prüfen. |
| Partnerregister | Zulassung für Produkt, Tätigkeit oder Standort | Konkrete Partnerstufe, Gültigkeit und Ort belegen. Verkaufsstelle und Servicebetrieb nicht gleichsetzen. |
| Stellenportal | Anzeige mit Datum und ggf. Arbeitsort | Arbeitgeber prüfen. Vermittler, ausgeschriebene Rolle und Firmenkontakt auseinanderhalten. Mehrere Stellen sind mehrere Signale, nicht mehrere Firmen. |
| Eigener Export | Je nach Schema Firma, Niederlassung oder Person | Identitätsschlüssel und Feldbedeutung klären. Bestehende Kontaktstatus und Sperren erhalten, leere Felder nicht erraten. |

Pro Zeile Quelle, Fund-URL oder Exportreferenz, Abrufdatum, tatsächliche Kategorie, Beleg, Datentyp und Zuordnung zum Betreiber sichern. Suchwort und vermutete Kategorie nicht als Quellenwert speichern. Verzeichnis- oder Profilseiten sind keine eigene Website. Bei unklarer Zuordnung den Datensatz separat zur Prüfung behalten.

## 3. Kleine Probe, kein Vollabruf

- `datenbeschaffung-pilot` erhält den Vorschlag mit gleichem Gebiet, Zeitraum, Ausgangsbestand und Prüfkriterien wie die anderen Wege. Vorab Bestand und Sperren prüfen, ohne DealSupply die eigene Sperrliste nutzen. Ist nur ein vorhandener Export zu prüfen, keine Folgesuche starten.
- Bei einem neuen Anbieter vorab Umfang, Felder, Aktualität, Zugriff und Abrechnung belegen. Für Apify gelten `../datenbeschaffung-referenzen/references/apify-actors.md` und `../datenbeschaffung-referenzen/references/zugriff.md`. Keine geratenen Actor-IDs, kein Vollzugriff. Ist kein geeigneter Weg verfügbar, eine kleine manuell bereitgestellte Auswahl vorschlagen.
- Das genaue Angebot je Schritt für das gemeinsame Testbudget vorlegen: Quelle, Filter, maximal bezahlte Einheiten, aktuelle Preise, Mindestentgelt, Extras, Wiederholungen und harter Teildeckel. Währungen und Credits getrennt halten. Ohne ausdrückliches Ja zu genau diesem Umfang und technisch durchsetzbaren Deckel kein bezahlter Schritt, auch keine Zählung oder Mini-Probe. Bei neuen Apify-Actors höchstens 0,50 USD für den Mini-Pilot. Ist das Minimum höher, stoppen. Keine Abos oder Folgekäufe.
- Nur den bestätigten Ausschnitt prüfen. An `datenbeschaffung-pilot` Rohzeilen, eindeutige Firmen, passende Firmen, erreichte Mindestkontakte, neue nutzbare Firmen, Überschneidungen, Belege im Bestand, offene Fälle und tatsächliche Kosten zurückgeben. Ohne Vergleichsbestand keine gesicherte Neuzahl. Keine Menge allein aus der Trefferzahl ableiten.

## 4. Ergebnis und Übergabe

Im Chat zeigen, was die Quelle zusätzlich liefert und was offen bleibt. Hat die Probe nur bekannte Firmen oder keine belastbaren Zuordnungen ergeben, dort stoppen und eine Alternative nennen. Für eine größere Suche zurück an `datenbeschaffung`, mit eigenem Angebot und neuem Ja.

Erst für die vereinbarte Endlieferung die geprüften Firmen oder Personen im Format `../datenbeschaffung-referenzen/references/csv-spalten.md` an `listen-qualitaet` geben. Zusatzfelder samt Zuordnung und Beleg mitliefern, reine Merkmale separat für bestehende Firmen ausweisen. Kein eigener Import, keine Änderung am Bestand, keine Kampagnenzuordnung und kein Versand. Ohne DealSupply bleibt es bei der geprüften Datei und Sperrliste.
