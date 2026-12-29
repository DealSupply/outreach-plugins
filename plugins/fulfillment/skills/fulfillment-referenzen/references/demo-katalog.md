# Demo-Katalog: welche Offers sich mit KI liefern lassen

> Referenz zu `fulfillment`. Ein Offer, das der Nutzer nicht liefern kann, wird nicht geschrieben
> (Regel aus `outreach-copy`). Dieser Katalog sagt, was mit KI realistisch geht.

## Maßstab

Fünf bis zehn Minuten eigener Arbeit pro Interessent sind ein Ziel, keine starre Grenze. Wert, Wiederholbarkeit, Produktionszeit und Prüfaufwand getrennt beurteilen. Alle Aufwände und Kosten in der Tabelle sind Beispiele. Vor jeder kostenpflichtigen Produktion das konkrete Angebot prüfen und bestätigen lassen. Liefertermin und tatsächlicher Stand ergeben sich nicht aus dem Katalog.

## Der Katalog

Die Angaben gelten für bereits vorhandene Belege. Eine neue Messung oder zusätzliche Daten sind ein gesonderter Auftrag an die Hauptsitzung über DealSupply, nie Teil der Vorschau.

| Deliverable (so steht es im Offer) | Bau-Skill | Aufwand pro Lead | Kosten | Grenzen |
|---|---|---|---|---|
| Entwurf einer neuen Startseite / Website, auch mit Buchungs- oder Anfrage-Bereich | `demo-webseite` | 15–30 Min. | keine (Netlify-Gratisplan, ca. 20 Veröffentlichungen pro Monat) | Buchung und Formulare sind im Entwurf nur Ansicht, keine echte Funktion |
| Landingpage für ein Angebot oder eine Aktion | `demo-webseite` | 15–25 Min. | keine | wie oben |
| Die Suchbegriffe, bei denen die Firma knapp hinter Seite 1 steht, mit je einem Hebel | `demo-seo` | 10 bis 20 Min. | neue Daten nur nach DealSupply-Angebot | braucht belegte Positionen |
| Neue Title-Tags und Meta-Beschreibungen für die wichtigsten Seiten | `demo-seo` | 10 Min. | keine | ohne Messung kein Suchvolumen |
| Lage in der lokalen Google-Suche (Kartenbereich) für zwei bis drei Suchbegriffe | `demo-seo` | 10 Min. | neue Daten nur nach DealSupply-Angebot | braucht Ortsbezug und Kartenbeleg |
| Sichtbarkeit in KI-Suchmaschinen: was ChatGPT & Co. davon abhält, die Firma zu nennen, plus fertige `llms.txt` | `demo-seo` | 10–15 Min. | keine | keine Messung echter KI-Antworten, nur die Voraussetzungen |
| 3 fertige Werbeanzeigen (Meta oder Google) mit Texten und Bildideen | `demo-anzeigen` | 15–20 Min. | keine; Bildgenerierung optional mit Freigabe | keine Schaltung, kein Werbekonto |
| Fertige Stellenanzeige / Recruiting-Anzeige | `demo-anzeigen` | 15 Min. | keine | Gehaltsangaben nur vom Lead |
| Geprüfte Auswahl passender Firmen mit Begründung, Anzahl nur nach tatsächlichem Ergebnis | `demo-leadliste` | 20 bis 30 Min. | keine; Credits nur bei eigenem Beschaffungsauftrag mit kleiner, bestätigter Obergrenze | nur Firmendaten, keine Privatpersonen |
| Fertige Akquise-Kampagne: Zielgruppe, Offer, Mail-Sequenz, 3 personalisierte Beispiel-Mails | `demo-kampagne` | 25–30 Min. | keine (optional Leadliste) | nichts wird versendet |
| 30-Tage-Content-Plan (Social Media, Blog) | `demo-anzeigen` (Abschnitt Content-Plan) | 15 Min. | keine | Themen nur aus belegten Leistungen |
| Hochformatmotiv oder statisches Anzeigenbild | `demo-creative` | nach Material | lokal oder gesondert beauftragt | Konzept und fertige Bilddatei unterscheiden |
| Individuelle Erklärung mit eigener Aufnahme | `demo-video` | Schnitt und vollständige Wiedergabe | lokal mit vorhandenen Werkzeugen | Keine neue Aufnahme, MP4 ist nicht interaktiv |
| Klickbare Prozessprobe | `demo-webseite` | abhängig von der Logik | lokal | nur synthetische Eingaben, keine echte Integration |

## Nicht als Skill lieferbar (ehrlich sagen)

| Offer | Warum nicht | Was stattdessen |
|---|---|---|
| Neue persönliche Aufnahme ohne Ausgangsmaterial | Der Nutzer nimmt sich selbst auf. | Für eine vorhandene Aufnahme den Schnitt mit `demo-video` vorbereiten. |
| Passende Bewerber oder Lebensläufe (Shortlist) | nur mit eigenem Kandidatenpool des Nutzers (Recruiting), kein KI-Skill; Personendaten | ohne Pool: `demo-anzeigen` (Stellenanzeige oder Recruiting-Kampagne) |
| Eingerichtetes Werbekonto / Tracking | braucht Zugang des Leads | `demo-anzeigen` mit Kampagnen-Struktur |
| Förder-Einschätzung | Fachwissen und Haftung beim Nutzer | nur mit Angaben des Nutzers, nie als Zusage |
| Alles mit „Analyse“, „Audit“, „Potenzial-Check“, „Erstgespräch“, „Beratung“, „Strategiegespräch“ | verboten als Offer | in ein fertiges Ergebnis umformulieren (siehe unten) |

## Vom Prüf-Wort zum fertigen Ergebnis

| Statt … | besser … | Bau-Skill |
|---|---|---|
| kostenlose SEO-Analyse | die 5 Suchbegriffe, bei denen du auf Seite 2 stehst, und was jeweils fehlt | `demo-seo` |
| Website-Check | ein Entwurf, wie die Startseite aussehen könnte | `demo-webseite` |
| Ads-Audit | 3 fertige Anzeigen für dein stärkstes Angebot | `demo-anzeigen` |
| Potenzial-Check Neukunden | eine geprüfte Auswahlliste mit Begründung je Firma | `demo-leadliste` |
| Beratung zur Kaltakquise | eine fertige Mail-Sequenz mit 3 Beispiel-Mails an echte Wunschkunden | `demo-kampagne` |

Die endgültige Formulierung (Karte, Überleitung, Feinheiten-Satz) macht `outreach-copy`.

## Unbekanntes Offer: Machbarkeits-Check

Für ein Offer, das in keiner Zeile steht, vier Fragen beantworten:

1. **Ist es ein fertiges Ding?** Kann man es als Datei, Seite oder Liste übergeben? Wenn nein, ist es
   ein Gespräch, kein Offer.
2. **Reichen vorhandene Belege?** Websiteauszüge, Profil, Bewertungen, Impressum. Neue Nachweise nur separat mit DealSupply nach `lead-kontext.md`.
   Braucht es Zugänge oder interne Zahlen des Leads, ist es kein Türöffner.
3. **Ist die wiederholte Produktion wirtschaftlich?** Text, Struktur, HTML, Tabellen, Bildideen: ja.
   Fotos vor Ort, neuer Kameradreh oder Messungen ohne nötigen Zugang: nein.
4. **Führt es zur Dienstleistung des Nutzers?** Das Deliverable ist ein Stück dessen, was er
   später verkauft, nicht ein beliebiges Geschenk.

Bei vier Ja: machbar, mit dem nächstliegenden Bau-Skill bauen (meist `demo-webseite`
als Hülle für die Darstellung). Sonst dem Nutzer eine Alternative aus dem Katalog vorschlagen.
