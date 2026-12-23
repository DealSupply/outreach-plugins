# Ablösung des Plugins „datenbeschaffung“

Entwurf vom 19.12.2026 (DS-630). Nach der Umstellung läuft die geführte Datenbeschaffung nur noch über DealSupply: über die Wege von „Leads finden“ und den Datenkatalog, geführt vom Skill `outreach-data` im Plugin `outreach`. Ein eigenes Konto bei einem Datenanbieter braucht dafür niemand mehr. Die 23 Skills des Plugins `datenbeschaffung` (zuletzt 0.7.1) entfallen. Unter dem alten Namen bleibt nur ein Wegweiser (0.8.0) mit einem Skill, damit bestehende Installationen einen Hinweis statt eines Ladefehlers bekommen.

Diese Datei hält fest, was aus jedem alten Weg geworden ist, wo es keine Ablösung gibt und was außerhalb dieses Repos nachzuziehen ist.

## Alter Weg, neuer Weg

„Beleg“ nennt die Messung vom Dezember 2026: Je Zielgruppe wurden Wege an wenigen Zeilen verglichen und mit dem besseren eine Liste gebaut. Die unabhängige Prüfung bewertet je acht Zeilen, nicht die Zustellbarkeit. Die Zahlen stehen in `plugins/outreach/skills/outreach-data/references/rezepte.md`.

| Alter Skill | Was er tat | Weg in DealSupply | Stand | Beleg |
|---|---|---|---|---|
| `datenbeschaffung` | Einstieg: Zielgruppe, Weg, Qualität | `outreach-data` (Schritte 0 bis 8) | abgelöst | 21 Wegeproben mit Konto. Ohne Konto entfällt der eigenständige Ablauf |
| `datenbeschaffung-quellenstrategie` | planen, wo die Zielgruppe zu finden ist | `outreach-data`, Schritte 1 und 2 | abgelöst | wie oben |
| `datenbeschaffung-pilot` | kleine Stichproben mehrerer Wege vergleichen | `outreach-data`, Schritt 3; der lokale Rechner liegt jetzt unter `outreach-data/scripts/` | abgelöst | Rechner mit Tests übernommen |
| `datenbeschaffung-setup` | Konten bei Datenanbietern prüfen | entfällt, es ist nichts einzurichten; `outreach-setup` sagt, welche Wege das Konto hat | abgelöst | Einrichtung und Werkzeugprüfung im Skill `outreach-setup` |
| `datenbeschaffung-update` | Plugin aktualisieren | `outreach-update` | abgelöst | Aktualisierung über den gemeinsamen Marketplace |
| `datenbeschaffung-referenzen` | geteilte Referenzen und Skripte | `outreach-data/references/` (Listenqualität, Suchbegriffe, Grenzen, Rezepte) | eingeschränkt | Suchbegriffe und Faustregeln bleiben, lokale Bereinigungs- und Sperrskripte entfallen |
| `weg-c-local-maps` | lokale Betriebe über Karten | Kartensuche in „Leads finden“ (`outreach-leads-finden`) | abgelöst | 11 Zielgruppen |
| `weg-a-b2b-google` | B2B-Dienstleister über die Google-Suche | `find_companies`, Firmensuche des Katalogs, Kartensuche | abgelöst | Gegenprüfung: Agenturen 5 von 8, IT 8 von 8, Büros 5 von 8 klar passend. Größe nicht durchgehend belegt |
| `weg-a-apollo` | Entscheider aus einer Personendatenbank | Personensuche in „Leads finden“ (`outreach-personensuche`), Personensuche des Katalogs | abgelöst | Vergleich mit dem direkten Weg und Wegetest |
| `impressum-enrichment` | Adresse und Vertretung aus dem Impressum | Seite lesen über den Katalog; die Recherche der Kampagne sucht die Kontaktadresse | abgelöst | 33 von 40 Impressen lesbar, 25 nennen die Vertretung |
| `kontaktseiten-fallback` | Kontaktseiten als zweite Runde | Seite lesen über den Katalog | eingeschränkt | Seitenlesen verfügbar, Kontaktseiten als zweite Runde nicht separat gemessen |
| `enrichment-waterfall` | persönliche Adresse über mehrere Anbieter | Suche „E-Mail des Ansprechpartners“ in der Tabelle, wenn das Angebot sie nennt; E-Mail-Suche der Personensuche; E-Mail-Power-up der Kampagne | abgelöst | Vergleich mit dem direkten Weg |
| `listen-qualitaet` | Dubletten, Sperren, Prüfung, Stichprobe, Übergabe | `outreach-data`, Schritt 8 und `references/listenqualitaet.md`; Abgleich und Sperren macht der Server, die Adressprüfung der Katalog oder die Kampagne | eingeschränkt | Import und Bestandsprüfung im Workspace, kein lokaler Sperrlistenbau oder Versandexport ohne Konto |
| `weg-b-ecom-google` | Onlineshops über die Google-Suche | Google-Suche des Katalogs, Shop-Seite lesen | abgelöst, bleibt ein Umweg | Gegenprüfung: 5 von 8 klar passend, 1 teilweise, 2 nicht prüfbar |
| `weg-d-coaches-google` | Coaches über die Google-Suche | Personensuche in „Leads finden“, Google-Suche des Katalogs, Impressum | abgelöst | Gegenprüfung: 4 von 8 klar passende Business-Coaches, 3 teilweise, 1 nicht prüfbar |
| `weg-d-instagram-google` | Coaches über Instagram-Profile | Profilsuche des Katalogs, dann Impressum der verlinkten Website | abgelöst | Gegenprüfung mit Followerband: 7 von 8 klar passend, Followerzahl nicht unabhängig belegt |
| `weg-d-instagram-hashtag` | Coaches über Hashtags | Hashtag-Beiträge, Profil, Website über den Katalog | eingeschränkt, umständlich | 7 Coaches aus 10 geprüften Profilen |
| `weg-d-coaches-linkedin` | Berater über die Suche nach Profilen | Personensuche in „Leads finden“; die Profilsuche des Katalogs trug kaum | eingeschränkt | Liste kam über Google und Impressum, 7 von 8 passend |
| `weg-f-saas` | Softwarefirmen einer Region, möglichst vollständig | `find_companies`, Firmensuche und Stellensuche des Katalogs | eingeschränkt: gute Stichprobe, keine Vollständigkeit | 200 Zeilen mit eingehaltenem Land und Größenband |
| `outscraper-bulk` | sehr große Kartenmengen in einem Zug | Kartensuche in „Leads finden“ Gebiet für Gebiet; die freie Kartensuche des Katalogs ist nicht offen | eingeschränkt | Menge je Lauf nicht mit dem alten Weg verglichen |
| `weg-e-plattform` | Händler auf Marktplätzen | Amazon über die Produktsuche des Katalogs (eingeschränkt), Etsy und eBay nur über Produkt- und Betreiberprüfung, jeweils nur, wenn der Katalog für das Konto eine Quelle nennt | Ausnahme | Gegenprüfung: 6 von 8 klar passende Marken, kein Nachweis des Verkäufers allein durch die Marke |
| `weg-b-storeleads` | Shops nach Shop-System aus einer Shop-Datenbank | Begrenzte Kandidatensuche für Shopify und WooCommerce über DealSupply, kein gleichwertiger Ersatz für eine vollständige Shop-Datenbank | Ausnahme | Vier Direktproben vom 19.12.2026 mit je 5 eindeutigen Domains und passender Technik. Kein Nachweis aktiver Shops, keine bezahlte Abnahme über die App. |
| `datenbeschaffung-individuell` | Sonderquellen und eigene Dateien des Kunden | Quellen im Katalog über `outreach-data`; eine eigene Datei bleibt ein Import (`outreach-import`) | Ausnahme | nicht gemessen |

**In Zahlen:** 13 abgelöst, 7 eingeschränkt, 3 Ausnahmen.

## Ausnahmen

| Ausnahme | Begründung | Was der Skill anbietet |
|---|---|---|
| Alle Shops eines Systems | Keine Vollständigkeit belegt. Technik allein belegt weder Shopbetrieb, Betreiber noch Umsatz. Für Shopware fehlt eine Probe. | Für Shopify und WooCommerce über DealSupply: DataForSEO mit Länderfilter DE, PredictLeads ohne Länderbeleg (deutlich teurer). Preise nennt `get_data_tool`. Vor jedem Kauf Preis und Freigabe prüfen. Eingaben und Grenzen in `outreach-data/references/rezepte.md`. |
| Verkäufer auf eBay | Keine vollständige Verkäuferliste belegt | Kandidaten über Produkte ermitteln, eigene Website und Betreiber prüfen |
| Verkäufer auf Etsy | Nur über einen Umweg: Die Produktsuche nennt Shops, die Verkaufszahl muss je Shop-Seite geprüft werden | kleine Auswahl einzeln prüfen, Kosten je Zeile vorher nennen |
| Konten mit eigenem KI-Schlüssel | Nur `billing_mode: byok` hat keine Credits. `own_ai_key: true` bei `billing_mode: credits` behält Credits für Daten. „Leads finden“ und der Datenkatalog rechnen in Credits ab und lehnen ab | eigene Datei importieren; die Recherche der Kampagne sucht die Kontaktadresse auf der Website |
| Fremde CSV-Dateien | Eine Liste aus eigener Quelle beschafft der Skill nicht, sie bleibt ein Import | `outreach-import`, vorher bereinigen nach `references/listenqualitaet.md` |

Der Skill sagt eine Lücke, bevor Geld fließt (`plugins/outreach/skills/outreach-data/references/grenzen.md`).

## Was mit dem Plugin entfällt

- **Der Weg ohne DealSupply-Konto.** Das alte Plugin führte auch ohne Konto zu einer geprüften Datei für das Versandwerkzeug: Suche über ein eigenes Konto bei einem Datenanbieter, Impressum auslesen, Sperrliste aus dem eigenen CRM, Prüfung der Adressen, Datei mit passenden Spalten. Neue Daten über die Credit-Wege setzen ein Konto mit Credits voraus. Beratung, lokale Dateivorbereitung und der Import in ein berechtigtes Konto bleiben davon getrennt. Wer keines hat, bekommt von den Plugins keine geführte Beschaffung mehr.
- **Die lokalen Skripte:** Rohdaten in ein einheitliches Format bringen, Abgleich gegen den Bestand, Sperrliste aus CRM-Exporten samt Sperrdatei für das Versandwerkzeug, Datei für das Versandwerkzeug, Filter für Suchtreffer, Bau von Suchbegriffen, Sitzprüfung im Impressum, Zusammenführen mehrerer Quellen. Der Server gleicht beim Import bekannte Identitäten ab und berücksichtigt Kontaktsperren. Die Erreichbarkeit und die Zuordnung einer Website zum richtigen Betrieb müssen separat geprüft werden. Eine Sperrliste aus einem CRM-Export, in dem Firmen stehen, die nie ein Lead in DealSupply waren, gibt es nicht mehr als Skript: Der Nutzer nennt diese Firmen, und der Skill nimmt sie aus der Liste.
- **Anleitungen je fremdem Werkzeug:** feste Kennungen, Eingaben, Preise und Fallen einzelner Anbieter.
- **Vollerhebung von Softwarefirmen** aus öffentlichen Verzeichnissen mit Sitzprüfung.

Erhalten bleibt, unabhängig von fremden Werkzeugen: die Faustregeln zur Listenqualität, zum Bereinigen einer Datei, zu Suchbegriffen, Branchen und typischen Fehltreffern (`outreach-data/references/`), und der Rechner für den Probenvergleich (`outreach-data/scripts/`).

## Nachzuziehen außerhalb dieses Repos

**Ablösung gesperrt, solange ein Konto das bisherige Paket braucht.** Der Übergang mit `outreach` 0.23.1 enthält beide Pakete. Die getrennt vorbereitete Ablösung mit `outreach` 0.24.2 und `fulfillment` 0.2.4 ist kein Auftrag zum Umschalten. Die App-Auswahl über `skills_package.mode` (`off`, `staff`, `on`) je Person ersetzt keine Entscheidung über den Workspace. Auch `on` löst den bisherigen Paketbedarf reiner BYOK-Konten nicht. `billing_mode: credits` mit `own_ai_key: true` ist ein Credit-Konto. Vor Entfernung den Zugang je Workspace, den Kursweg ohne Konto und einen getesteten Rückweg mit einem festen, beide Pakete enthaltenden Stand über `SKILLS_REPO_REF` klären. Nach Entfernung stellt ein Schalter allein das alte Paket nicht wieder her. Kein Tarifwechsel aus der Installation ableiten.

| Bereich | Was sich ändern muss |
|---|---|
| Paketdownload | Den bestehenden Download auf `outreach` umstellen. Prüfen, dass die ZIP-Datei `outreach-data` mit den benötigten Nachbarskills enthält und kein altes Paket aus dem Cache kommt. |
| Einrichtung unter „MCP & Skills“ | Installationsbefehl, Download und Zähler auf das neue Paket abstimmen. Die Anleitung für das alte Plugin entfernen. |
| Skill-Katalog | `outreach-data` unter `outreach` aufnehmen. Das alte Plugin samt Referenzpaket aus der Übersicht entfernen. Beschreibungen und Einrichtungstexte auf Deutsch und Englisch aktualisieren. |
| Videokurs | In den Kapiteln zur Einrichtung und zu „Leads finden mit KI“ die gezeigten Schritte, Schaubilder und Texte aktualisieren. Für Teilnehmer ohne DealSupply-Konto ausdrücklich erklären, welcher Weg entfällt. |
| Hilfe und Beispiele | Die Anleitung zur Datenbeschaffung und die Beispiele zur Herkunft einer Liste an den neuen Ablauf anpassen. |

## Für Nutzer mit installiertem altem Plugin

Nachgestellt am 23.12.2026 mit Claude Code 2.1.357, leerem Testkonto und einer lokalen Kopie des Marketplace, Stand für Stand aktualisiert:

| Was nach der Ablösung im Marketplace steht | Was jemand mit installiertem altem Plugin erlebt, sobald sein Marketplace aktualisiert ist |
|---|---|
| kein Eintrag `datenbeschaffung` mehr | Claude lädt auch die installierte Kopie nicht mehr: „failed to load, Plugin datenbeschaffung not found in marketplace outreach-plugins“. Alle alten Skills sind sofort weg, ohne Hinweis auf den neuen Weg |
| Wegweiser `datenbeschaffung` 0.8.0 | Ohne Plugin-Update bleibt der alte Stand nutzbar. Mit Update bleibt ein Skill `datenbeschaffung`, der zu `outreach-data` führt und die Schritte dorthin nennt |

Deshalb bleibt der Eintrag bestehen. Ihn später zu löschen ist ein eigener Schritt: erst, wenn kaum noch jemand das alte Plugin installiert hat. Claude Code aktualisiert fremde Marketplaces nicht von selbst, der Wechsel erreicht Bestandskunden also erst mit ihrem nächsten Update. Codex, ChatGPT Desktop und die Claude App sind nicht nachgestellt.

`outreach-setup` und `outreach-update` nennen das alte Plugin und schlagen vor, es zu entfernen (`/plugin uninstall datenbeschaffung@outreach-plugins` bzw. in der App unter Customize, Plugins). Entfernt wird nur nach Bestätigung.

## Was sich für einen Abo-Lauf und für Demos ändert

Im KI-Abo darf die Hauptsitzung für bestehende Kampagnenleads öffentliche Seiten nach Auftrag und Recherche-Stufe lesen. Keine neue Listenbeschaffung im Web. Für zusätzliche bezahlte Daten sind DealSupply, ein bestätigter Kostenrahmen und die passende Freigabe nötig. Unteraufträge kaufen nichts. Siehe `outreach-data/references/verarbeitung.md`.

- Ein Lead mit belegten Leistungen und einem aktuellen Bericht kann ohne weiteren Datenkauf geprüft werden. Fehlt dagegen bei einer neuen Domain der Seiteninhalt, kann selbst die Qualifizierung offenbleiben. Ein Importhinweis allein belegt keinen Ausschluss. Ohne Beleg keine leere Recherche, kein erfundener Nichtfund und keine darauf aufbauende Mail.
- Die Hauptsitzung kann einen unterstützten Server-Lauf für die offenen Leads empfehlen. Dafür sind ein eigener Auftrag, überprüfte Auswahl, Angebot und Ja nötig. Der Abo-Lauf ist kein gleichwertiger Ersatz für die automatische Webrecherche oder feste Schritte des Servers. Vorbereitungszeit und Kosten für Daten können steigen. Bisherige Aufträge mit dezentralen Power-up-Budgets nicht fortsetzen. Offene IDs, Stufen und Verbrauch prüfen und nur mit der aktuellen Vorlage weiterarbeiten.
- Für Demos entfallen eigene Live-Abfragen, auch bei SEO-Messungen. Vorliegende Exporte und belegte Auszüge sind weiter verwendbar. Ohne passendes DealSupply-Werkzeug bleibt etwa eine exakte Position für einen bestimmten Ort oder die Prüfung des Originalquelltexts offen. Das Teilen eines bereits fertigen Berichts, lokale Dateien, UI-Links und bestätigte Exporte sind andere Aufgaben und bleiben getrennt.
- Für Kurs und Support: keine kostenlose Vollrecherche im Abo versprechen. Den Unterschied anhand je eines Leads mit und ohne Belege zeigen. Die Regeln steuern die Anleitungen und die Übergabe im Plugin, nicht die technischen Zugriffsrechte eines Clients. Ältere installierte Kopien aktualisieren und neue Sitzung beginnen.
