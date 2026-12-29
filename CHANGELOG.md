# Changelog

## In Vorbereitung: outreach 0.24.3 · DS-1322 (Leads nur wie gezeigt löschen)

- Ab MCP 4.250.0 bestätigen beide Anleitungen das endgültige Löschen von Leads nur mit der Kennung der gezeigten Vorschau. Bei jeder neuen Vorschau ist ein neues Ja erforderlich. Das Löschen einer Liste bleibt davon getrennt.

## In Vorbereitung: DS-1053 (Wiederholungen und Tabellen ab 4.248.0)

- **outreach:** Abgelehnte Mails und erfolglose Suchen nur auf Wunsch erneut anbieten. Zum Anrufen zählt nur die freigegebene Nummer, nicht die Nummer in der Kampagnendatei. Spalten über die feste Adresse löschen, Positionen der richtigen Person zuordnen und private Werte nicht als Lücken behandeln.

## In Vorbereitung: DS-630 (Listen im Chat, Angebote und Freigaben)

- **outreach:** Die Firmensuche zeigt nach Möglichkeit erst eine kostenlose Vorschau. Vor dem Holen stehen Ziel, Menge, ungeprüfte Filter und Paketpreis fest. Eine Wiederholung mit derselben Kennung bestellt nicht noch einmal.
- Bei Kampagnenläufen und Tabellensuchen gilt der bestätigte Höchstbetrag. Wer einen pausierten Lauf fortsetzt, bestätigt den Rest neu. Eigene Mailtexte bleiben ohne gesonderte Zustimmung erhalten.
- Die Anleitungen unterscheiden Treffer, bezahlte Prüfungen und reservierte Credits. Preise und verfügbare Werkzeuge richten sich nach dem Konto und dem aktuellen Angebot.

## In Vorbereitung: DS-1270 (Ähnliche Firmen: ein Ja gilt nur im selben Workspace)

- **outreach:** `outreach-aehnliche-firmen` schickt nach dem Ja zum Preis auch den `quote_hash` aus `confirm_price` mit und behandelt `quote_changed` bei der Suche. Zusammen mit dem Server ab MCP 4.247.0 veröffentlichen. Ältere Server nennen keinen `quote_hash`, dort bleibt es beim bisherigen Ablauf.

## In Vorbereitung: DS-1262 (Firmen aus der Vorschau holen)

- **outreach:** Ab MCP 4.246.0 sieht `outreach-data` Firmen in Deutschland, Österreich und der Schweiz erst kostenlos an und holt sie nach einem Ja im Chat. Berechnet wird nur, was ankommt. Erst veröffentlichen, wenn der Server mit 4.246.0 läuft.

## In Vorbereitung: DS-1094 (eigene Spalte mit dem Namen einer festen)

- **outreach:** Heißt ein neues Attribut wie eine feste Spalte der Leads-Tabelle, legt der Server es daneben an, etwa als „Instagram (eigene Spalte)“. Schlüssel und Platzhalter immer aus der Antwort nehmen. Erst veröffentlichen, wenn der Server es kann; ältere Server verhalten sich wie bisher, der Hinweis schadet dort nicht. Versionen beim Veröffentlichen anheben.

## 2026-12-20 · outreach 0.22.1, fulfillment 0.2.2 · DS-557 (freiwillige Vorlagen nach dem Kampagnenabschluss)

- Einen persönlichen Skill für die Leistung erst einmalig anbieten, wenn die Kampagne in DealSupply vollständig eingerichtet, geprüft und bereit zur Freigabe ist. Ein lokaler Plan genügt nicht. Die Freigabe selbst und der Versand müssen noch nicht erfolgt sein.
- Ein Video ist eine getrennte Option, kein Pflichtschritt. Vorhandene Lösungen und ein Nein respektieren. Fragen jederzeit beantworten. Weder eine fehlende Vorlage noch eine ausbleibende Antwort blockiert die Kampagne.

## 2026-12-20 · fulfillment 0.2.1 · DS-557 (persönliche Videoantworten)

- Für Entwürfe mit zwei Alternativen und Rückweg führt `demo-video` zum [DealSupply Videostudio 0.3.1](https://github.com/DealSupply/video-studio/releases/tag/v0.3.1). Die lokale Vorabversion erzeugt eine klickbare HTML-Datei und eine separate MP4. macOS ist erprobt, Windows x64 noch Pilot. Der bisherige Schnitt mit vier Standbildern bleibt verfügbar. Ein Plugin-Update installiert kein Studio.

## In Vorbereitung: DS-617 (Land je Kampagne)

- **outreach 0.22.0** (0.21.0 trägt der offene PR #53): Schreiben, Prüfen und Ändern folgen der Form der Mail einer Kampagne (ab MCP 4.100.0): Land der Empfänger (Regeln für deutsche Mails an DE, AT, CH, LI) und eigene Form der Kampagne. Die Skills lesen sie aus `get_campaign_part` Teil `settings` (`country`, `mail_form` mit `resolved`, `base`, `proposal`, `leads_in_instantly`) und aus `get_copy_rules` (`mail_form_rule`, ohne Kampagne mit `country`). Sie schreiben Komma, Kleinschreibung, ss oder ß und „Viele Grüße“ nicht mehr selbst vor. Komma, groß oder klein weiter, ss und Grußformel sind beim Prüfen nie ein Befund, die App setzt sie beim Versand.
- `outreach-campaign` fragt nach dem Land der Empfänger und setzt `campaign.country` im Blueprint und in der Prüfung, `campaign.mailForm` nur auf Wunsch. `outreach-copy` gibt `country` an `get_copy_rules` weiter, das Beispiel-Blueprint schreibt im `hallo`-Prompt weder Komma noch ß vor.
- `outreach-kampagne-aendern`: `update_campaign_setting` mit `country`, `greeting_word`, `greeting_comma`, `after_greeting`, `closing_du`, `closing_sie` und `mail_form_proposal` (`accept` oder `decline` mit `proposal_hash`), neuer Ablauf „Land umstellen“. Einen Vorschlag aus `update_ai_variable` (`mail_form_proposal`) zeigt der Skill der Person und übernimmt oder verwirft ihn nach ihrer Antwort in einem Aufruf. Neue Fehler `confirm_mail_form_instantly` (danach `confirm_instantly: true`), `setting_replaced` (`swiss_spelling` heißt jetzt `country` = `CH`) und `mail_form_no_proposal`.
- Ersetzt den Stand von DS-615 aus PR #56 (nicht gemergt, Schalter „Schweiz“ über `swiss_spelling`). #56 nicht zusätzlich mergen.

## In Vorbereitung: Datenbeschaffung über DealSupply

**outreach 0.23.1, datenbeschaffung 0.7.1, fulfillment 0.2.3**

**Neuer Skill `outreach-data`:** Er führt von der Zielgruppe zur fertigen Liste. Er übersetzt die Zielgruppe in Suchmerkmale, wählt den Weg, probt an wenigen Zeilen, nennt jeden Preis vorher, baut die Liste und füllt Lücken. Ein eigenes Konto bei einem Datenanbieter ist nicht nötig.

- **Gemeinsame Tabelle:** Nutzer und KI arbeiten in derselben Tabelle, in einer Liste oder direkt in der Kampagne. Die Liste entsteht zuerst, der Nutzer bekommt den Link und sieht zu. Was er von Hand einträgt, bleibt stehen.
- **Lücken mit einem Angebot:** Telefon, Ansprechpartner, E-Mail, Mitarbeiterzahl und Branche, Google-Bewertung, „Wirbt gerade“ und eine kostenlose Prüfung der Websites kommen aus einem Angebot (`quote_table_fill`). Ein Ja startet es, auf Wunsch zuerst mit fünf Leads. Welche Suchen es gibt, hängt vom Konto ab.
- **Ein Ja im Chat genügt,** auch für Aufträge des Datenkatalogs. Es gilt auch für ein späteres Angebot, wenn Zweck, Leads und Höchstbetrag vorher genannt waren und das Angebot in allen dreien darin liegt. Ein einzelner Abruf kostet ohne andere Angabe höchstens 2 Credits. Mehrere Suchen laufen in einem Aufruf.
- **Jede weitere Angabe** aus dem Datenkatalog lässt sich als Spalte füllen, etwa Follower. Eine schon bezahlte Antwort gilt 7 oder 30 Tage weiter. Noch einmal suchen kostet wieder, wenn dafür neu eingekauft wird.
- **Funktioniert auch ohne die neue Tabelle:** Der Skill sieht zuerst nach, was das Konto kann. Fehlen Tabelle oder Datenkatalog, arbeitet er mit den Wegen von „Leads finden“ und sagt, was dann nicht geht.
- **Export zum Telefonieren** mit einem Aufruf (`export_table`), ohne Kampagne und ohne E-Mail.
- **Geprüft vor dem Anruf:** Vor jedem Export zum Telefonieren sieht die KI jede Firma an ihrer Website an. Geschlossene und unpassende nimmt sie heraus und nennt den Grund. Den Preis dafür nennt sie zusammen mit der Suche.
- **Keine Quelle, keine Liste:** Gibt es für eine Zielgruppe heute keine Quelle, sagt die KI ab und fragt, bevor sie etwas sucht oder anlegt.
- **Eine Zuständigkeit:** Wer eine fertige Liste will oder anrufen möchte, landet bei `outreach-data`. `outreach-leads-finden` bedient die Kartensuche darin und nennt eine pausierte Suche nicht mehr „fertig“.
- **Bestimmte Rolle:** Kennt das Konto die Suche nach Rolle, füllt die Tabelle auch Einkauf, Marketing oder Vertrieb als Ansprechpartner.
- **Marktplätze:** Händler auf Amazon, eBay oder Etsy bietet der Skill nur an, wenn der Datenkatalog dafür heute eine Quelle nennt.
- **Klare Grenzen je Quelle:** Bei TikTok Shop, Etsy, Glassdoor, der Creator-Suche und G2 sagt die KI vor dem Preis, was die Quelle für deutsche Firmenlisten taugt. Ein Shopname wird nie ohne zweiten Beleg zur Firma.
- **Plugin datenbeschaffung 0.7.1:** Der Einstieg weist auf `outreach-data` hin und gibt dorthin ab, wenn der Skill installiert ist und das Konto Credits hat. Alle bisherigen Wege bleiben.
- **Angeschriebene Leads** dürfen ergänzt werden, etwa mit einer Telefonnummer. Kontaktstatus und Versandadresse bleiben unverändert, gesperrte Leads bleiben außen vor.
- **Rezepte mit Messwerten** für 21 Zielgruppen, dazu Wege für Hotels, Amazon-Händler, Messeaussteller und Firmen mit offener Stelle, je an einer Liste gemessen. Für Shopify und WooCommerce gibt es eine Suche nach Kandidaten, keine vollständige Shop-Datenbank.
- Im KI-Abo darf die Hauptsitzung öffentliche Belege für bestehende Kampagnenleads im Rahmen der Recherche-Stufe lesen, aber keine neuen Listen im Web beschaffen.
- Geschenklisten nur aus bereitgestellten Informationen oder über Wege, die keine Leads anlegen.
- Die übrigen Skills verweisen für Beschaffung, Proben, Anreicherung und Telefonlisten auf `outreach-data`.
- **Prüfen über eine Kampagne:** Die KI liest keine Websites, um auszusortieren. Will der Nutzer eine Liste geprüft haben, etwa zum Anrufen, legt sie eine Kampagne ohne Mails an und lässt nur die Prüfung laufen. Verschickt wird nichts.
- **Ungefragt keine Rechtshinweise.**
- **Bestandskunden ausschließen:** Die KI fragt einmal danach und gleicht eine Kundendatei nach Domain ab (`ausschluss.py`).
- **Klare Zuständigkeit:** „E-Mail-Adressen prüfen“ führt zu `outreach-data`, `outreach-verify` prüft nur Mailtexte.
- **Aus der Liste nehmen,** einen Teil als neue Liste anlegen und Listen umbenennen geht im Gespräch. Der Lead bleibt im Konto.
- **Ähnliche Firmen:** `outreach-aehnliche-firmen` nennt jetzt den Preis einer neuen Suche und wartet auf das Ja.
- **Prüfung vor dem Ergänzen:** Will der Nutzer eine Datei mit Ansprechpartner oder E-Mail, kommt das Angebot zur Prüfung zuerst. Ergänzt werden danach nur die passenden Firmen. Schon angeschriebene Firmen prüft der Lauf nicht, Zahl und Namen stehen als „nicht geprüft“ dabei.
- **Ansprechpartner:** `contact_role` wird immer gesetzt, sonst sucht der Server die zuletzt gesuchte Rolle.
- **Websites lesen:** erlaubt, um die richtige Firma zu finden oder eine bestellte Angabe zu holen, nicht um zu beurteilen, ob sie passt.
- **Datenkatalog:** Der Hauptskill verlangt keinen Eintrag in `ping.features` mehr, den es nicht gibt. Ein Test vergleicht alle genannten Einträge mit dem Server.
- **E-Mail-Adressen zu einer Liste** führen zu `outreach-data`, nicht zur Personensuche.
- **Prüfen in der Testphase:** Erlaubt das Konto nur eine Kampagne, fragt Claude, bevor die Prüfung den Platz belegt.
- **Handynummern:** Claude sagt vor dem Preis, dass es nur die Nummer der Firma gibt.
- **Ein Ja deckt genau einen Start,** in der Tabelle und im Datenkatalog. Claude nennt vorab jeden Schritt mit eigenem Zweck, eigenen Leads und eigenem Höchstbetrag, dann darf jeder einmal starten.
- **Dranbleiben:** Claude nennt die übliche Dauer und fragt den Stand ab, bis das Ergebnis da ist, statt den Nutzer „weiter“ schreiben zu lassen.
- **Software nach Produktart:** OMR Reviews als Weg, je Kategorie die ersten rund 50 Produkte.
- **Kundendatei aus Excel:** Der Abgleich liest auch Dateien mit Umlauten aus Excel unter Windows.
- **Prüfung gegen den Server:** `tests/vertrag_mcp.json` hält fest, welche Werkzeuge, Eingaben und Felder der Server kennt (4.181.0). Nennt `outreach-data` etwas anderes, schlägt der Test fehl. Neu erzeugen: `python3 scripts/vertrag-erzeugen.py <Antwort auf tools/list> --server <Version>`.

Für die Umstellung: Das bisherige Plugin bleibt in dieser Version für den Paketdownload verfügbar. Vor seiner Entfernung den Download und die Einrichtung in der App auf `outreach` umstellen und prüfen. Tabelle und Datenkatalog schaltet DealSupply getrennt frei.

## In Vorbereitung: DS-557 (Marketing-Offer und personalisierte Demo)

- **outreach 0.20.0:** Vor dem Setup Ziel, Leistung und Zielgruppe eingrenzen. Mit `outreach-icp` gewünschte Aufträge von offenen Chancen und Antworten unterscheiden. Beispiele oder gezielt freigegebene Bestände für Suchkriterien und neue Branchen nutzen. Reziprozität bei der Auswahl voranstellen: persönliches Geschenk, Geschäftschance und überraschenden Lösungsweg vergleichen. Die Probe am Wunschkunden und dem späteren Auftrag ausrichten. Nach der Kampagnenvorbereitung einen persönlichen Skill anbieten. Antworten zuerst als Übersicht zeigen, den ausgewählten Fall anhand der tatsächlich versandten Fassung bearbeiten und für die Optimierung einen Test empfehlen.
- **datenbeschaffung 0.7.0:** Vergleichbare Stichproben je Suchweg und Maps-Kategorie planen, bestätigte Einzelangebote in einem Testbudget zusammenfassen und den Zusatznutzen mit dem lokalen Rechner prüfen. Die große Suche bleibt eine eigene Entscheidung.
- **fulfillment 0.2.0:** Nach Abstimmung der ersten Fassung eigene Skills pro Lieferablauf erzeugen. Lokale Entwürfe für einzelne Empfänger, eine Videoübung und einen optionalen lokalen MP4-Schnitt ergänzen. Veröffentlichung, Speichern und Versand bleiben getrennt.
- **Kampagneneinrichtung:** Nur bei vollständiger Freischaltung und passenden Rechten die optionale Einrichtung verwenden. Angefangene Entwürfe mit derselben ID fortsetzen. Optionale Intro-Planfelder nicht als Mailvariablen behandeln und keinen festen Schluss voraussetzen.
- **Kompatibilität:** Bestehende Kampagnen gezielt über `outreach-kampagne-aendern` ändern, neue Serverfunktionen nur bei passender Freischaltung. Vor automatischer Übertragung die gesamte wartende Auswahl prüfen. Adressvorschläge, Freigaben und kostenpflichtige Verarbeitung getrennt entscheiden. Der bisherige eigenständige Copy-Kern bleibt außerhalb der Plugins.

## In Vorbereitung: DS-1167 (Gefundenes landet in der Liste)

- `outreach-data`: Was für eine Liste gesucht wurde, trägt die KI in derselben Runde dort ein und sagt, in welcher Spalte. Vor „unbekannt“ liest sie die naheliegende Unterseite. Ein Jahr gilt nur als Gründungsjahr, wenn die Seite die Gründung der Firma nennt.
- Eine Spalte wird nur nach einem ausdrücklichen Ja des Nutzers zu genau dieser Spalte gelöscht, vorher mit den Folgen.
- Vor jedem Kauf steht der Preis je Treffer oder je Abruf dabei, nicht nur der Höchstbetrag.
- Die Liste zeigt die Spalten des Auftrags, zur passenden Reihenfolge gibt es einen Hinweis oder auf Wunsch eine gespeicherte Ansicht.
- Ein Ja genügt für die Firmensuche zum Festpreis und die kostenlose Übernahme bis zur bestellten Menge. Weitere Firmen und alles Kostenpflichtige brauchen ein eigenes Ja (DS-1187).
- Berichtigt: Eine Kartensuche mit freiem Begriff gibt es im Katalog doch, meist teurer als „Leads finden“. Eine neue Suche nach ähnlichen Firmen kostet, auch ohne Treffer. Das Übernahme-Angebot der Personensuche (`quote_people_import`) ist kostenlos.

## In Vorbereitung: DS-630, zweiter Teil (Plugin datenbeschaffung abgelöst)

- Website-Fakten: Wurde eine Website gelesen und fehlen Tracking, Shop, System oder Karriereseite, heißt das in allen Skills nur „nicht erkannt“, nie „hat die Firma nicht“. Der Agent je Lead schreibt es nicht als fehlend in den Bericht, die Prüfung lehnt Texte ab, die es behaupten.
**outreach 0.24.2, fulfillment 0.2.4, datenbeschaffung entfällt**

Baut auf outreach 0.23.1 auf. Die Datenbeschaffung läuft nur noch über DealSupply, geführt von `outreach-data`.

- Fehlt der Adresscheck in DealSupply, bleibt die Prüfung offen. Die Hauptsitzung kann für einen Firmen-Lead nach gesonderter Zustimmung auch ein belegtes, bestätigtes Sammelpostfach als fehlende Versandadresse eintragen. Eine bestehende Auswahl bleibt erhalten. Die Prüfung bekannter Adressen ist auch mit dem E-Mail-Schalter nur für die Qualifizierung möglich.
- Die Abo-Verarbeitung prüft zuerst vorhandene Belege. Nur die Hauptsitzung kann zusätzliche Daten über DealSupply im bestätigten Kostenrahmen beschaffen. Keine Käufe in parallelen Aufträgen, kein Abschluss bei fehlendem Pflichtbeleg. Mail-Erstellung und Gegenprüfung nutzen zugeordnete Quellen. Bei Bedarf kommt ein getrennt bestätigter Server-Lauf infrage.
- Auch Demo- und SEO-Aufträge nutzen nur vorhandene Unterlagen oder ausdrücklich beauftragte DealSupply-Daten. Fehlende Messungen werden als Lücke ausgewiesen. Lokale Entwürfe, Exporte und die gesonderte Veröffentlichung bleiben möglich.
- Das Plugin `datenbeschaffung` ist entfernt: 23 Skills, Referenzen, Skripte und Tests. Ein Eintrag `renames` im Marketplace stellt bestehende Installationen in Claude Code beim nächsten Aktualisieren auf `outreach` um.
- `docs/abloesung-datenbeschaffung.md` → was aus jedem der 23 alten Skills geworden ist (13 abgelöst, 7 eingeschränkt, 3 Ausnahmen), die Ausnahmen mit Begründung (vollständige Shop-Datenbank nach System, Verkäufer auf eBay, Etsy nur über einen Umweg, Konten mit eigenem KI-Schlüssel, fremde Dateien), was mit dem Plugin entfällt und was in der App nachzuziehen ist.
- `outreach-data` → der lokale Rechner für den Probenvergleich liegt jetzt unter `scripts/vergleich.py` (vorher im Plugin datenbeschaffung), Schritt 3 nennt ihn.
- `outreach-import`, `outreach-lists` → nennen keine einzelnen Datenanbieter mehr. Der Import bleibt der Weg für Dateien, die der Nutzer mitbringt.
- `outreach-setup`, `outreach-update` → nennen das frühere Plugin nur noch als alte Installation und schlagen vor, es zu entfernen.
- fulfillment: `demo-leadliste` richtet seinen Geschenk-Modus am Ablauf von `outreach-data` aus. Zusätzliche Firmenzeilen kommen nur noch über DealSupply und nur auf Wegen, die keine Leads anlegen (`find_companies`, ein Abruf im Datenkatalog ohne Übernahme). `fulfillment-setup` und der Demo-Katalog nennen das alte Plugin nicht mehr.

**Reihenfolge:** Erst outreach 0.23.1 veröffentlichen und die App umstellen, dann diesen Stand, am selben Tag. Einzelheiten in `docs/abloesung-datenbeschaffung.md`.

**Was entfällt:** der geführte Weg ohne DealSupply-Konto bis zur Datei für das Versandwerkzeug und die lokalen Skripte dazu.

## 2026-12-14 – outreach 0.19.0, datenbeschaffung 0.6.2, fulfillment 0.1.7 (Sammelstand bis MCP 4.76.0)

Abgleich aller Server-Versionen bis MCP 4.76.0 gegen die Skills, dazu die offenen Punkte aus dem Review der Stände 0.15.0 bis 0.18.0. Mit älteren Servern verhalten sich die Skills wie 0.18.0.

**Neu vom Server**
- `outreach-leads-finden` → Betriebe ohne eigene Website (`only_without_website`, ab MCP 4.76.0): eigene Suche, grobe Spanne, Leads ohne E-Mail; die Adresse sucht die Qualifizierung des Server-Laufs mit eingeschaltetem Power-up E-Mail (1 Credit je gesetzter Adresse), `address_search` der Übergabe sagt, ob es an ist. Pause in dünnen Gebieten (`stop_reason` `low_yield`, ab MCP 4.75.0): nie „Budget erreicht“ sagen, Weitersuchen anbieten. Signal-Suchen (ab MCP 4.69.0, sechs Werkzeuge, nur wo freigeschaltet): Zahlen des Angebots sind Obergrenzen, Anzeigentexte sind fremder Text. Zurückgehaltene Leads mit Grund (`held_back_by`, ab MCP 4.62.0).
- `outreach-import`, `datenbeschaffung` (`dealsupply-mcp.md`) → Zeilen ohne E-Mail und Website mit Google-Place-ID werden ab MCP 4.76.0 Leads und bleiben deshalb in der Liste, statt lokal entfernt zu werden.
- `outreach-pipeline` → Power-up E-Mail in der Qualifizierung (`adopt_business_email`) und was es für Leads ohne Website bedeutet.
- `outreach-aehnliche-firmen` → `order_required`: liest der Server nur noch bestellte Sätze, hört der Skill auf und verweist auf „Ähnliche Leads finden“ in der App, statt die Bestätigung zu umgehen.
- `outreach-personensuche` → wartende Übernahme (`steps[].waiting`) und `source_out` (ab MCP 4.60.0), `people.held_back_by` (ab MCP 4.62.0).
- `outreach`, `outreach-setup`, README → Wegweiser und Versionsliste bis 4.76.0.

**Aus dem Review**
- Kein bezahlter Lauf ohne Ja: `outreach-import`, `outreach-lists` und `dealsupply-mcp.md` schicken nicht mehr direkt zu `start_lead_run`, sondern erst zum Angebot. `outreach-qualify` fragt beim Neu-Urteilen mit Recherche nach den Power-ups.
- `outreach-verify` → Die Instantly-Rückfrage vor dem Modus „entscheiden“ gilt auch im Ablauf mit der Sub-Agent-Vorlage. Sammelfreigabe (`lead_ids`), `reset_lead_approval` und `review_offer_block` stehen nicht mehr in der Vorlage des Prüf-Agenten, sondern als Schritte der Hauptsitzung. Höchstens 10 Agents gleichzeitig. Der Widerspruch um „nie inline“ ist aufgelöst: Ein Prüf-Agent korrigiert nie, die Hauptsitzung auf Wunsch mit `correct_lead_value`.
- `outreach-launch` → Vor `start_address_check` sagt der Skill, dass mit automatischer Übertragung und „Nur zustellbare Adressen“ danach Leads nach Instantly gehen.
- `outreach-kampagne-aendern` → Direkt ausgeführt wird nie, was löscht oder keine Vorschau hat; `price_changes` ist ein Code in `notes`; Schritt 0 nennt alle Fähigkeiten aus MCP 4.74.0; `set_field_fallback` nimmt `lead.firstName`, kein `{{firstName}}`; eine kleine Änderung an Mail 1 liest `["mail_1", "formal"]`.
- `outreach-pipeline` → `redo_research` nur mit `research_redo` in `ping.features`, auch im Angebot.
- `lead-agent` → Ohne Copy-Regeln im `systemPrompt` schreibt er keine Mail (`grund=copy-regeln-fehlen`), statt ohne Regeln weiterzuschreiben.
- `outreach-copy`, `outreach-campaign` → `second_person` ist die zweite Person derselben Firma, nicht du oder ihr.
- `outreach-generate` → Mails anhängen und neue Variablen gehen gezielt über `outreach-kampagne-aendern`, nicht mehr über den Vollersatz.
- Versionsangaben berichtigt: `purchase_hint` ab MCP 4.73.0, die Werkzeuge des Prüf-Alltags ab 4.74.0, `offer_suggestions` und `offer_chosen` ab 4.72.0, `offer_per_lead_edit` ab 4.71.0, `use_campaign_tool` ab 4.70.0.
- `outreach` → alle zehn Gründe (`blocker`), aus denen ein Kauf gesperrt ist, sind erklärt, auch `free_plan` und `no_subscription`; bei einem Planlimit nennt der Skill den Credit-Link nicht als Lösung. `outreach-kampagne-aendern` folgt bei `credits_exhausted` derselben Regel.
- `verify-agent` → kennt die englischen Blocknamen der Regeln (POSITIVE CLOSE, MUST, NEVER, OUTPUT, PRECEDENCE, SECOND PERSON, OPPORTUNITY ANGLE); in einer englischen Kampagne gelten die Regeln damit nicht mehr als fehlend.
- Schwerpunkte: kein „fallen weg“ mehr, `set_offer_focus` je Lead bleibt wie im Wegweiser; `no_station` ist kein Wert von `unavailable_reason` und steht nicht mehr so da.
- Interne Ticketnummern und Entscheidungsdaten stehen nicht mehr in den Skills; die Beschreibungen von `outreach-launch`, `outreach-kampagne-aendern` und `outreach-copy` liegen unter 1024 Zeichen.

**fulfillment**
- `demo-kampagne` → verweist auf die „Prüfung des Blueprints“ und die Prüflisten aus `get_copy_rules` statt auf die entfallene Selbstprüfung.

**Copy-Kern**
- Der Copy-Kern des Heartbeat-Skills (`copy-lehre.md`, `marketing-offer.md`, `beispiele.md`, `check_copy.py`) liegt jetzt in `kern/` an der Wurzel des Repos und nicht mehr im Skill `outreach-copy`. Das Plugin `outreach` liefert damit keine zweite Fassung der Copy-Regeln mehr aus; `outreach-copy` nutzt das Prüfskript nicht mehr. Der Export in den Heartbeat-Skill (`scripts/export-copy-kern.sh`) liest von dort.

Offen: ein Prüflauf des `verify-agent` an einer englischen Kampagne gegen einen Server.

## 2026-12-11 – outreach 0.18.0 (Kauf-Link in Ablehnungen, Review-Alltag über den Server)

DS-535 und DS-536. Neues nutzen die Skills nur, wenn `ping.features` es nennt (ab MCP 4.73.0 bzw. 4.74.0); mit älteren Servern verhalten sie sich wie 0.17.0.

**outreach**
- `outreach` → Eine Ablehnung wegen Credits, gesperrtem Guthaben, Testphase oder Planlimit trägt ab `purchase_hint` selbst `purchase`: sagen, was fehlt, bei `allowed` den Link zum Nachkaufen nennen, sonst den Grund erklären, nie in einer Schleife wiederholen. Neuer Wegweiser „Leads löschen“ (`delete_leads`, erst Vorschau, dann nach ausdrücklichem Ja `confirm_delete`). Beispiel-Liste der Fähigkeiten ergänzt.
- `outreach-verify` → einzelnen Wert korrigieren mit `correct_lead_value` (Freigabe bleibt, Vorschau vor dem Ja); mehrere Leads auf einmal freigeben oder ablehnen (`lead_ids`), Freigabe zurücknehmen (`reset_lead_approval`); Abweichung im Angebotsabsatz bestätigen oder zurücksetzen (`review_offer_block`).
- `outreach-launch` → Adressen vor dem Versand prüfen: `quote_address_check` zeigen, nach Ja `start_address_check` mit dem `quote_hash`.
- `outreach-kampagne-aendern` → Ersatzwerte der Platzhalter lesen und setzen (`get_campaign_part` Teil `fallbacks`, `set_field_fallback`, Wunsch 33).
- `outreach-pipeline` → Leads neu recherchieren im Lauf (`redo_research`, ab `research_redo`): nur auf ausdrücklichen Wunsch, im Angebot `redo_research_count` nennen.

## 2026-12-11 – outreach 0.17.0 (Copy-Regeln nur noch aus der App)

DS-399. Das Plugin führt keine eigene Fassung der Copy-Regeln mehr. Die Regeln für Betreff, Intro, Mail 1 bis 4, Anrede, Ausgabe und Formales kommen nur noch über `get_copy_rules(campaign_id, parts=[…])` (ab MCP 4.45.0), je Teil mit Prüfliste; die Werte eines Leads prüfen Agents gegen `lead.emailGeneration.systemPrompt`. Fehlt `get_copy_rules` (keine Verbindung, Server vor 4.45.0), sagen die Skills, dass die Regeln fehlen, statt nach einer alten Fassung zu schreiben.

**outreach**
- `outreach-copy` → von rund 1.050 auf rund 550 Zeilen: Kampagnensprache, Tonalität, Anrede, Anatomie, Intro-Regeln, Chance-Winkel, Sequenz, Betreffzeilen, harte Verbote, Selbstprüfung und Prüfliste stehen nicht mehr im Skill, sondern als Verweis auf die Teile der App (neue Tabelle „Welcher Teil wofür“). Bleiben: das Gespräch zum Angebot (Karten A–E, Werttest, Überleitungen), die festen Sätze je Karte (zweiter Satz, Schlussfrage, Muster), „Angebot je Lead“, Anrede im Blueprint, Prompts der Variablen, Platzhalter, Sequenz im Blueprint, Tests für Erfahrene und die neue „Prüfung des Blueprints“ (Aufbau, Variablen vorhanden, Platzhalter auflösbar, feste Sätze, Anrede stimmig, Prompts, Varianten). `check_copy.py` bleibt als mechanische Hilfe; wo es abweicht, gilt die App.
- `references/copy-lehre.md` → nur noch Hintergrund (Grundhaltung, warum Opener und Überleitung wirken, Beschwerdequote) und eine Tabelle, welcher frühere Abschnitt heute in welchem Teil der App steht.
- `outreach-generate` → hängt keine Abschnitte aus `outreach-copy` mehr an die Agenten; die Prüfliste je Variable verweist auf die Regeln im `systemPrompt`.
- `outreach-verify` → die Sequenz wird gegen die ganzen Regeln der App (`["intro"]`, `["mails"]`) und die Prüfung des Blueprints geprüft, die Werte je Lead gegen den `systemPrompt`; die abgeschriebene Checkliste je Variable ist weg.
- `verify-agent` → prüft jeden Wert gegen den `systemPrompt` des Leads, auch in deutschen Kampagnen, und liest einmal den Teil `formal` (Abmeldezeile); die abgeschriebenen Regeln zu Schluss, Sternen, Länge, Copy, Chance-Winkel, Betreff, Abmeldezeile, „Angebot je Lead“ und Routing sind weg. Es bleiben Fakten gegen Recherche und Quelle, Person und Routing-Namen, Person 2 und Fall D, die Regeln der Kampagne, Kontaktstatus, Adressprüfung, ungefähre Firmenzahlen, Tracking als Aufhänger, das Urteilsschema mit Marken des Servers und drei ausdrücklich markierte Zusätze (Preis als Aufhänger, Beobachtung zur Website nur in Chance-Variablen, frühere Abmeldezeile). Ohne Regeln im `systemPrompt` oder ohne `get_copy_rules` gibt er nie frei.
- `lead-agent` → keine eigene Intro-Gegenprobe mehr, er prüft gegen den `systemPrompt`; fehlen dort die Regeln, meldet er `copy-regeln-fehlen`.
- `outreach-campaign` (auch `references/copywriting.md`, `references/research.md`), `outreach-launch` (Launch-Check), `outreach-abo-lauf`, `outreach-kampagne-aendern`, `outreach-setup`, `marketing-offer.md`, `beispiel-blueprint.md` → verweisen auf die Teile der App statt auf entfallene Abschnitte.
- `kern/` bleibt unverändert die Quelle des Heartbeat-Skills `cold-mail-copy`; die README sagt jetzt, dass kein Outreach-Skill ihn als Regelquelle liest.

## 2026-12-11 – outreach 0.16.0 (Credits und Versand nur nach Ja, ungenutzte Werkzeuge nutzen)

DS-537. Was Credits kostet oder nach Instantly bzw. Close geht, läuft jetzt überall erst nach einem Ja; Werkzeuge, die der Server schon hatte, die Skills aber nicht nannten, sind eingebunden. Mit älteren Servern verhält sich das Plugin wie 0.15.0.

**outreach**
- `outreach-research` → neue Phase 0b: vor dem ersten Agenten `list_power_ups(campaign_id)`, eingeschaltete bezahlte Power-ups mit Preis je Treffer (`credits_per_hit`) und Anbietergebühr nennen, erst nach dem Ja starten; bei Nein die Agents mit „ohne Power-ups“ starten oder das Power-up nach Ja abschalten. `outreach-abo-lauf` gleich (Ja vor dem Start, `stufen` auch mit „ohne Power-ups“); der `lead-agent` ruft `run_power_up` mit diesem Zusatz nie auf.
- `outreach-verify` → vor dem Modus „entscheiden“ `get_instantly_status`: Ist `auto_push_enabled` an, geht jede Freigabe nach Instantly, das schreibt den Lead an; das sagen und Ja abwarten. Die Copy-Prüfung liest mit `campaign_part_edit` `get_campaign_part` (`sequence`, `mail`, `variables`) statt des ganzen Exports. Höchstens 10 Agents gleichzeitig, auch bei großen Batches.
- `outreach-kampagne-aendern` → Rückfragen einheitlich: Ein Wert, den der Nutzer selbst genannt hat und dessen Vorschau keine Folgen zeigt (kein `stale_leads` mit `rewrite_needed`, nichts in Instantly, kein Preis, keine `effects`), wird direkt ausgeführt und berichtet; Vorschau und Ja, wenn der Agent Text entwirft oder die Vorschau Folgen zeigt. `suggest_offer_cards` schlägt den ganzen Einstiegs-Schritt neu vor; die neuen Angebote unter `offer_per_lead.suggestions` zeigen und nur die gewählten nach Ja einzeln mit `change_offer_card` übernehmen. `cost.credits_estimate` `null` heißt: Preis vorab unbekannt bzw. eigener KI-Schlüssel, keine Zahl erfinden. `set_instantly_variable` hat keine Vorschau: die Zuordnung im Gespräch zeigen und das Ja abwarten (auch `references/wuensche.md`, Zeilen 26 und 31).
- `outreach-copy` → `references/fuer-erfahrene.md`: „Angebot je Lead“ an einer bestehenden Kampagne über `update_campaign_offer` und `change_offer_card`, wenn `ping.features` `offer_per_lead_edit` nennt; der Vollersatz mit `edit_campaign` nur als Rückfall.
- `outreach` → Wegweiser: `close_read` für „was ist in Close“ (ab MCP 4.52.0), `find_companies` für Firmen nach Beschreibung (ab MCP 4.51.0, kostenlos); vor `set_power_up` den Preis je Treffer aus `list_power_ups`, vor dem Einschalten von `set_close_sync` nach dem Bestand fragen (`transfer_backlog`: frühere Leads könnten nach Close gehen). Beispiel-Liste der Fähigkeiten mit `campaign_part_edit`, `offer_suggestions`, `offer_chosen`.
- `outreach-personensuche` → optionaler Schritt vorab: Firmen mit `find_companies` finden (Land und Größe im Satz, einen Satz nie blättern) und bis zu 50 Domains in `lists.domains.include` der Personensuche geben.
- `outreach-launch` → Regel 9: Schreiben über den Tunnel nur mit `prepare_external_write` → Vorschau zeigen → Ja → `confirm_external_write(confirmation_id)`; vor `PATCH`/`PUT` den Stand lesen. Kampagne lesen über `get_campaign_part(part="sequence")` statt des ganzen Exports, wo `campaign_part_edit` da ist. Close: vor dem Einschalten nach dem Bestand fragen.
- Kleinigkeiten: `outreach-import` nennt `internal_error` (neben `import_failed`, das der Server weiter als Rückfall kennt); `outreach-generate` ohne „bis zu {batch_size} gleichzeitig“ (höchstens 10); Verweise auf „Gezielt ändern“ in `outreach-generate` und `outreach-verify` zeigen auf `outreach-kampagne-aendern`.

## 2026-12-11 – outreach 0.15.0 (gezielt ändern als eigener Skill; nutzt MCP 4.27.0 bis 4.71.0, neue Wege nur nach `ping.features`)

DS-270. Eine bestehende Kampagne ändert jetzt ein eigener Skill, Stück für Stück und ohne Vollersatz. Neue Wege bietet er nur an, wenn `ping.features` ihren Namen nennt; ohne `features` oder ohne den Namen arbeitet er wie bisher. Mit älteren Servern verhält sich das Plugin wie 0.14.0, nur die Sperre beim Schreiben gilt ohne Bedingung (Server ab MCP 4.53.0 sperren schon).

**outreach**
- Neuer Skill `outreach-kampagne-aendern` mit dem Ablauf `ping` und `features` → betroffenen Teil lesen (`get_campaign_part`) → Copy-Regeln nur so weit wie die Änderung (`get_copy_rules` in Teilen) → Vorschau (`preview: true`) → alt und neu nebeneinander → Ja → ändern → Leads mit altem Stand (`stale_leads`) nennen → nur nach Ja neu schreiben über `outreach-pipeline`. Dazu `references/wuensche.md`: 32 Wünsche mit Werkzeug, Fähigkeit, Regeln, Rückfrage und Rückfallweg. Abschnitt „Gezielt ändern“ aus `outreach-campaign` hierher verschoben.
- Sperre beim Schreiben richtig: `campaign_is_writing` ist seit MCP 4.53.0 eine Ablehnung, kein Hinweis. Der Skill erklärt sie, bietet die Wege des Servers an (`way_out`: warten, schreibende Läufe nennen, in der App „Lauf stoppen und ändern“) und stoppt einen Lauf mit `cancel_lead_run` nur nach ausdrücklichem Ja.
- Neue Wege je Fähigkeit: `change_preview`, `stale_leads`, `way_out`, `edit_lock`; Verwaltung (`campaign_manage`: Variablen anlegen, löschen, verschieben, Leads herausnehmen, Kampagne löschen und kopieren); fertige Mails eines Leads als Nachher (`lead_mails`); Varianten und Tests (`variant_edit`: ändern, schalten mit `confirm_instantly`, anlegen nur auf Wunsch, löschen mit `variant_id`, Test beenden, Gewinner); Mails anhängen und löschen (`sequence_edit`, Löschen mit `mail_id` aus der Vorschau); Mails nach Instantly übertragen (`instantly_transfer`), neue Instantly-Kampagne (`instantly_create`); „Angebot je Lead“ an und aus, eigene Anweisung und Karten (`offer_per_lead_edit`: `update_campaign_offer`, `change_offer_card`, `confirm_own_prompt` eigens); vorbereitet für MCP 4.71.0 neue Angebotsvorschläge (`offer_suggestions`: `suggest_offer_cards` mit Preis vorab und `confirm_cost`) und das gewählte Angebot je Lead (`offer_chosen`). Leads und Mails einer verknüpften Instantly-Kampagne nie über den Tunnel (`use_campaign_tool`). Von Änderungen an Schwerpunkten rät der Skill ab.
- „Klein“ einheitlich nach der Entscheidung vom 17.11.2026: eine Stelle, also ein Betreff, ein Satz, ein Absatz oder die Anweisung einer Variable (`outreach-copy`, `outreach-kampagne-aendern`, wie in `get_copy_rules`). `mail_2` bis `mail_4` nur bei einer Sequenz mit genau vier Mails, sonst `["mails"]`.
- `outreach-campaign` → nur noch anlegen, leere Kampagne füllen, ausdrücklich neu aufsetzen, kopieren (Vollersatz nur in diesen drei Fällen und als Rückfall). `confirm_overwrite_required`: Ein Ja, das das Ersetzen ausdrücklich nennt, genügt; der Widerspruch zwischen Ablauf und Fehlertabelle ist aufgelöst. Ein Vollersatz während des Schreibens endet in `campaign_is_writing`. „Angebot je Lead“ für eine Kampagne mit Leads mit Mails über `update_campaign_offer`, wo der Server es kennt.
- `outreach` → Wegweiser: ändern geht an `outreach-kampagne-aendern`; Versions-Regel, Punkt 5: einen Weg nur anbieten, wenn sein Name in `ping.features` steht.
- `outreach-launch` → Übergabe an Instantly über die Werkzeuge der Kampagne, je Schritt nur, wenn `ping.features` den Namen nennt, sonst wie bisher im Reiter „Versand“ bzw. per CSV: Stand lesen (`instantly_status`: `get_instantly_status`), bestehende Instantly-Kampagne verknüpfen (`instantly_link`: `list_instantly_campaigns`, `link_instantly_campaign` mit Vorschau der `effects`) oder neue anlegen (`instantly_create`: `create_instantly_campaign`, Entwurf ohne Leads), Variablen einzeln zuordnen (`get_instantly_variables`, `set_instantly_variable`), Mails übertragen (`instantly_transfer`: `transfer_mails_to_instantly`, `confirm_overwrite` nur nach eigener Vorschau mit `differences`), Leads übertragen (`push_leads_to_instantly` mit `token` der Vorschau, `confirm_unchecked` eigens, `selection_changed`), automatisch übertragen und „nur zustellbare Adressen“ (`set_instantly_auto_push`, nie von sich aus). Jeder Schritt mit Vorschau und Ja. Zahlen je Tag, Trichter und Varianten über `get_instantly_analytics`, Abgleich sofort über `sync_instantly`, Ergebnis einer Übertragung unter `last_push_outcome`. Neue Regel: Leads und Sequenz einer verknüpften Instantly-Kampagne nie über den Tunnel (ab MCP 4.69.0 `use_campaign_tool`).
- `outreach-export` → Für Instantly erst `get_instantly_status`: Ist die Kampagne verknüpft, die Übertragung über `push_leads_to_instantly` anbieten; die Datei bleibt der Weg ohne Fähigkeit, ohne Verknüpfung oder auf Wunsch.
- `outreach-pipeline` → `without_research` (ab MCP 4.54.0) im Neuschreib-Lauf: Wahl zeigen, `research_first` mit `research_first.quote_hash`, `write_anyway` mit `without_research_leads`; die Argumente aus `stale_leads.rewrite` übernehmen.
- Verweise auf den neuen Skill in `outreach-launch` (Optimieren, Launch-Check), `outreach-setup`, `outreach-aehnliche-firmen`, `outreach-verify`, `outreach-copy` (Beschreibung und `references/fuer-erfahrene.md`) und der Beschreibung von `outreach-campaign`; README.
- Offen außerhalb des Plugins: der Skill-Katalog der App (`skillCatalog.ts`, `mcp.skill.outreach-kampagne-aendern`).

## 2026-11-27 – datenbeschaffung 0.6.1 (DealSupply ist der Standardweg, externe Quellen die Ausnahme)

DS-398, Ergänzung von Giuliano vom 26.11.2026: Die Skills lasen sich, als bräuchten Kunden standardmäßig einen Apify-Zugang.

**datenbeschaffung**
- `datenbeschaffung` beginnt mit einer Weiche (Phase 0): Mit verbundenem DealSupply, das in Credits rechnet, führt er zuerst zu `outreach-leads-finden` (lokale Betriebe in DACH über Maps), `outreach-personensuche` (Entscheider nach Rolle, auch in Software-Firmen) und `outreach-aehnliche-firmen`. Extern nur für Zielgruppen, die DealSupply nicht abdeckt (Onlineshops ohne Maps-Eintrag, B2C-Coaches auf Instagram, Händler auf Amazon, Etsy, eBay, Ziele außerhalb DACH, Vollerhebung aller SaaS einer Region, sehr große Mengen), wenn der Pilot in DealSupply schlecht liefert, bei Konten mit eigenem KI-Schlüssel (`byok`) oder Servern unter MCP 4.16.0. Ohne DealSupply-Konto bleibt der externe Weg bis zur Datei für Instantly.
- `datenbeschaffung-setup` prüft zuerst die Verbindung zu DealSupply und die Abrechnung; Apify (mit der Preisfalle im kostenlosen Plan vorn) und Outscraper nur, wenn ein externer Weg gebraucht wird.
- Beschreibung des Plugins (beide Manifeste, Marketplace, README) und die Beschreibungen von `datenbeschaffung` und `datenbeschaffung-setup` nennen DealSupply als Standard und externe Quellen als Ausnahme.

## 2026-11-26 – datenbeschaffung 0.6.0 (der ganze Weg ohne DealSupply bis Instantly, Wissen aus dem Kurshandbuch)

DS-398. Das Plugin „datenbeschaffung“ führt jetzt auch ohne DealSupply-Konto bis zu einer Liste, die Instantly einliest, und kennt die Zahlen und Faustregeln aus dem Kurshandbuch „Datenbeschaffung“ (Stand 19.08.2026). Mit DealSupply bleibt der Weg wie bisher. Neue Zahlen stammen aus dem Kurshandbuch (Kapitel jeweils genannt) oder aus dem Bestand des Plugins.

**datenbeschaffung**
- Modus mit oder ohne DealSupply: Der Einstieg `datenbeschaffung` bestimmt ihn über `ping` bzw. eine Frage und gibt ihn an alle Skills weiter. Ohne DealSupply spricht kein Skill mehr von „der Recherche der Plattform“; jede Zeile braucht eine Adresse (`--uebergabe email`), `impressum-enrichment` ist Pflicht und übernimmt den Geschäftsführer, die Sperrliste kommt aus dem eigenen CRM, und am Ende steht eine Datei für Instantly mit Anleitung (Blocklist zuerst importieren, Zuordnung, Dubletten-Prüfung, „Verify leads“). Neue Referenz `ohne-dealsupply.md`.
- Neue Skripte mit Tests (`tests/test_instantly.py`): `sperrliste.py` baut aus CRM-Exporten die Blocklist für Instantly (Spalte `Blocked`, Domain statt Firmenadresse, private Postfächer als Adresse, Kurshandbuch Kap. 9) und nimmt gesperrte Zeilen aus der Lead-Liste; `instantly_csv.py` übersetzt die fertige Liste in die Spaltennamen, die Instantly verlangt (Hilfe von Instantly, 26.11.2026), und macht aus dem Inhaber Vor- und Nachname, wo der Name eindeutig ist.
- `listen-qualitaet`: ehrlich, was Handarbeit bleibt (20er-Stichprobe, CRM-Export); Sperrliste statt Bestandsabgleich ohne DealSupply; Prüfung der Adressen wahlweise in Instantly (0,25 Credits je Lead laut Instantly); keine Liste älter als sechs Monate (Kap. 2, FAQ); Kaskade 100 % → rund 55 % versandbereit (Kap. 9).
- `enrichment-waterfall`: auch ohne DealSupply nutzbar, mit dem Namen aus dem Impressum; Reihenfolge des manuellen Waterfalls (Hunter, Apollo, Findymail) und Preise ab (Kap. 10).
- `weg-e-plattform`: falscher Satz „keine Kurs-Lektion“ gestrichen; EU-Marktplätze vor amazon.com, Qualitäts-Einschätzung je Seller (Aktivität, Reputation, Vollständigkeit), Kostentabelle je 100, 500 und 1.000 Seller, eigene Website über Social-Links oder den Seller-Namen (Kap. 8).
- `weg-b-storeleads`, `weg-b-ecom-google`: Dropshipping und Print-on-Demand ausschließen, eigene Domain, UND/ODER im Advanced-Modus, Shop-Signale (Warenkorb, versandkostenfrei, Euro-Preise) in der Prüfliste, Kosten für 500 Shops mit Impressum (4 bis 5 $), Personalisierungs-Hebel (Kap. 5); weitere Nischen nach demselben Muster, als ungeprüft markiert.
- Weg D: Übersicht „welcher der fünf Coach-Wege für wen“ mit Kosten je 1.000 Leads und dem Hinweis, dass sich die Wege kaum überschneiden (Kap. 7), im Einstieg; die vier Coach-Skills verweisen darauf.
- `impressum-enrichment`, `kontaktseiten-fallback`: Trefferquoten je Website-Typ, Qualitätsschwelle (60 bis 70 %, unter 50 % Ursache suchen), Batches von 200, Fallback bringt 5 bis 15 % mehr (Kap. 10); unter 20 Domains liest die KI Impressum und Kontaktseite selbst, kostenlos.
- Außerhalb DACH: neue Referenz `ausserhalb-dach.md` (was belegt ist, was nicht, Ländercode und Städte des Ziellands, Grenzen je Werkzeug); `website_suche.py` nimmt `--land` und `--sprache`.
- `datenbeschaffung-setup`: Preisfalle im kostenlosen Apify-Plan gleich zu Beginn, DealSupply-Verbindung optional, bezahlter Claude-Tarif und Python.
- Personalisierungs-Hebel je Weg (Kap. 2, 4 bis 6): neue Referenz `personalisierung.md`, Hinweis in jedem Weg-Skill und im Einstieg.
- `kosten.md`: Abschnitt „Richtwerte aus dem Kurshandbuch“. Einstieg nennt das Plugin richtig (eigenes Plugin „datenbeschaffung“, `outreach` nur für die Verbindung).

## 2026-11-26 – outreach 0.14.0 (nutzt MCP 4.42.0 bis 4.46.0, die Copy-Regeln der App ab MCP 4.45.0)

Passt zu DealSupply mit MCP 4.46.0 auf Prod (DS-349, dazu DS-265, DS-283, DS-271, DS-348, DS-294, DS-354, DS-113 und DS-394). Abgleich aller Skill-Stellen aus dem MCP-Durchgang des Handtests v4.22.0-rc.3 gegen den Server von heute; was 0.13.0 schon nachgezogen hatte, bleibt. Neues nutzen die Skills nur, wenn der Server es kennt; ältere Server arbeiten wie bisher.

**outreach**
- `outreach-copy` → neuer Abschnitt „Die Regeln der App zuerst“ (ab MCP 4.45.0, DS-265): Die Copy-Regeln kommen aus `get_copy_rules`. Klein ist nur der Betreff oder ein einzelner Satz einer Mail (Entscheidung vom 26.11.2026): dann nur der passende Teil mit Prüfliste; alles andere (eine ganze Mail, mehrere Sätze, ein Intro- oder anderer Variablen-Prompt, eine neue Kampagne, Anrede oder Sprache umstellen, die Prüfung einer Sequenz) holt die ganzen Regeln in zwei Aufrufen (`["intro"]`, `["mails"]`); die Werte eines Leads: nichts davon, `get_lead_data` trägt die Regeln schon in `systemPrompt`. Mit `campaign_id` gelten Sprache, Anrede und die festen Sätze der Kampagne, die jeder Regel vorgehen. Bei einem Widerspruch gilt die App; auf Servern ohne das Werkzeug gilt der Skill wie bisher. Der Wortlaut wird nicht abgeschrieben. `kern/README.md` sagt, dass der Kern für Kampagnen in DealSupply hinter der App zurücksteht und für den Heartbeat-Skill bleibt.
- `outreach-campaign` → liest vor dem Schreiben einer neuen oder leeren Kampagne die ganzen Regeln der App, bei einer gezielten Änderung von Betreff oder einem Satz den passenden Teil (`subject`, `mail_1`, `mail_2` …), sonst die ganzen Regeln. `outreach-verify` → prüft die Sequenz der Kampagne nach den ganzen Regeln der App. `outreach-generate`, `outreach-verify`, `lead-agent`, `verify-agent` → je Lead gilt `systemPrompt`, `get_copy_rules` wird je Lead nicht aufgerufen.
- `outreach-aehnliche-firmen` → erkennt, wenn die ähnlichen Firmen im Konto nicht freigeschaltet sind (DS-281): Die Werkzeuge stehen immer in der Tool-Liste, erst der erste Aufruf antwortet `feature_disabled`; dann hört der Skill auf, sagt es freundlich und nennt `outreach-import` bzw. `datenbeschaffung`. Eine neue Kampagne aus ähnlichen Firmen bringt ab MCP 4.42.0 die Qualifizierungs-Regeln der Ausgangskampagne mit (DS-283; nur bei Quelle Kampagne oder einem Lead in genau einer Kampagne), der Skill sagt das vor dem Angebot, zeigt die Regeln danach mit `get_campaign_part` und nennt `confirm_overwrite` für einen späteren Blueprint; der alte Hinweis „startet ohne Regeln“ gilt nur noch vor 4.42.0. `quote_changed` kommt ab 4.42.0 nur, wenn sich das Angebot selbst ändert (DS-271). Status `new` für ältere Leads war ein Fehler vor 4.42.1 (DS-348). `rate_limited` auch bei einer Ablehnung der Datenquelle ohne Kosten, `source_unavailable` höchstens eine Stunde (ab 4.45.1, DS-354).
- `outreach-leads-finden` → Gebiet immer mit Land nennen und bei gleichen Namen nachfragen, das Land im Angebot vor der Zustimmung prüfen (`areas[].country`, `country_code`, ab MCP 4.44.0, DS-294); `credits.budget` und die Abrundung des Budgets auf ganze Einträge mit Rezensionen; ein Abbruch berechnet nur, was bis dahin gefunden war, vor dem ersten Ort nichts; nach der Übergabe zählt `campaign_pending`, nicht `hand_over_leads`. Das Gebiet nennt Kantone der Schweiz.
- `outreach-personensuche` → begonnene Personensuchen, auch Entwürfe aus der App, über `list_prospect_searches(kind="people")` (ab MCP 4.44.0); bei einer weiteren Übernahme die `list_id` des letzten Schritts mitgeben, sonst entsteht eine zweite gleichnamige Liste; `subscription_required` im Angebot der E-Mail-Suche vor der Zustimmung nennen und nicht starten.
- `outreach-generate` → leere Warteschlange: `campaign_leads_total` und `hint` erklären, dass Qualifizierung oder Recherche fehlen (ab MCP 4.44.0).
- `outreach-export` → Spalten `phone_number_e164`, `phone_type` und `profile_phone_types` (ab MCP 4.46.0, DS-113); ein Download-Link mit 404 trotz `ready` war ein Fehler vor MCP 4.42.1 (DS-348), dann der Export in der App.
- `outreach-launch` → Kennzahlen nach Giulianos Richtwerten vom 17.11.2026 statt der alten Zielwerte (Zielband 4 bis 6 % Antwortrate, 1 bis 2 % positive Antworten): Antwortrate ab 5 % gut, Ziel 10 bis 20 %, hängt stark vom Angebot ab; positive Antworten mindestens 10 % der Antworten, Ziel 20 bis 30 %; Öffnungsrate keine gute Kennzahl mehr, wenn gemessen über 50 %, Ziel 80 bis 90 %. Bounce- und Beschwerdequote, Sofort-Stopp-Schwellen und die Grenzen zum Handeln bleiben unverändert. Phase 4 nennt die Richtwerte.
- `outreach-import` → Leads ohne E-Mail kosten im Server-Lauf Credits nach dem Angebot von `quote_lead_run` statt „etwa 2 bis 3 Cent“.
- `outreach` → Angebotsregel nennt die Übernahme ähnlicher Firmen, die Workspace-Regel `find_similar_companies`, die Übernahme zu Beispiel-Websites, `list_prospect_searches(kind="people")` und `list_prospect_area_postal_codes`; Wegweiser nennt `get_copy_rules` und dass nicht jedes Konto die ähnlichen Firmen hat.
- `outreach-setup`, README → abgestimmt auf MCP 4.46.0 mit 82 Werkzeugen (statt „4.22.0“ im Setup); die Stände 4.42.0 bis 4.46.0. README, Abschnitt Pflege: Ein neuer oder umbenannter Skill zieht den Skill-Katalog der App mit (DS-394).

## 2026-11-20 – outreach 0.13.0, datenbeschaffung 0.5.5 (nutzt MCP 4.38.0 bis 4.41.0 und die ähnlichen Firmen ab MCP 4.16.0)

Passt zu DealSupply v4.22.0 mit MCP 4.41.0 (DS-312, DS-311, DS-321, DS-322, DS-329, DS-330, dazu DS-190, DS-242, DS-243, DS-252, DS-257, DS-261, DS-266). Die Skills folgen dem Server von 4.37.0 bis 4.41.0 und holen nach, was sie aus früheren Versionen noch nicht kannten. Neues nutzen sie nur, wenn `ping` die Version meldet; ältere Server arbeiten wie bisher.

**outreach**
- Neuer Skill `outreach-aehnliche-firmen` (ab MCP 4.16.0): Firmen, die den guten Leads einer Kampagne, einem einzelnen Lead oder bis zu fünf Beispiel-Websites ähneln, ansehen (`list_similar_companies`, `find_similar_companies`) und nach Zustimmung zum Angebot als Firmen-Leads übernehmen (`quote_similar_companies_import`, `import_similar_companies`). Ansehen und Angebot kosten nichts, bezahlt wird nur je Firma, die ein neuer Lead wird. Ziel vor dem Angebot klären (Liste, bestehende oder neue Kampagne), `limits.binds` und `fit_to_free_slots`, Stand über denselben Aufruf mit derselben `request_id`, Fehlertabelle. Zwei bekannte Fehler des Servers behandelt der Skill offen: Eine neue Kampagne aus ähnlichen Firmen startet ohne Qualifizierungs-Regeln (DS-283), deshalb vorher sagen, eine Liste oder die Ausgangskampagne vorschlagen und keinen Lauf starten, bevor die Kriterien stehen; und die Übernahme aus einer Kampagne kann mit `quote_changed` scheitern, solange weitere Vorschläge eintreffen (DS-271), dann einmal neu zustimmen lassen, danach warten oder die Firmen einzelner Leads übernehmen, nie in einer Schleife.
- `outreach-leads-finden` → Spanne statt einer Zahl (ab MCP 4.41.0, DS-312): Der Skill sagt „etwa X bis Y Betriebe“ aus `estimate.range.low` und `high`, mit den Kosten aus `credits.expected_low` und `expected_high`; fest zugesagt ist nur `credits.max`. Bei `estimate.range.or_more` (Budget und Rezensionstexte) ist die Zahl am Budget die vorsichtige Zahl und nie ein „höchstens“ oder „Maximum“: „etwa X bis Y Betriebe oder mehr“. `area_low` und `area_high` für die ganzen Gebiete, `new_lead_share` für den Anteil neuer Leads. Nach dem Lauf stellt der Bericht die Spanne aus `runs[].estimate` neben das Ergebnis. Endet eine Suche mit `cap_reached` und `budget_left: true`, sagt der Skill nicht „Budget aufgebraucht“, sondern dass das Gebiet wenig hergab.
- `outreach-leads-finden` → Umkreis bis 100 km (ab MCP 4.39.0, DS-311), mit dem Hinweis, dass ein großer Umkreis sehr viele Postleitzahlen fasst und ein Budget braucht. Weitere Gebiete einer Suche dürfen eigene Rezensionen und Filter haben; `search_settings_differ` gibt es nur noch auf älteren Servern. Weitersuchen nimmt die Einstellungen des Laufs, der die Gebiete offen ließ.
- `outreach-leads-finden`, `outreach-export`, `outreach-qualify`, `outreach-generate`, `lead-agent` → Attribute `maps_claim_status` und `maps_star_scores` und die Liste `lead.mapsRanks` (ab MCP 4.24.0, DS-252) sind reine Information: kein Urteil, kein Anker, nie in einer Mail.
- `outreach-verify`, `verify-agent` → ungeprüfte Versandadressen vor der Übergabe an Instantly (ab MCP 4.40.0, DS-321, DS-322): Bei automatischer Übertragung nennt `approve_lead_variables` unter `instantly` die Zahl der freigegebenen Leads mit ungeprüfter Adresse (`unchecked_addresses`) und die Einstellung „Nur zustellbare Adressen“ (`only_deliverable`). Ist die Zahl über 0, sagt der Skill das dem Nutzer vor weiteren Freigaben, nennt den E-Mail-Check und fragt, ob weiter freigegeben werden soll; mit der Einstellung an sagt er, dass diese Leads in der App warten. Der `verify-agent` hängt beide Werte an seine Antwortzeile, entscheidet aber nichts.
- `outreach-launch` → Übergabe an Instantly: die Nachfrage der App bei ungeprüften Adressen, die Einstellung „Nur zustellbare Adressen“ je Kampagne, der E-Mail-Check im Reiter „Versand“, und wo die App nach einer Übertragung zeigt, wie viele Leads angekommen sind und warum nicht (DS-329; über den MCP gibt es diese Zahlen nicht). Zurücksetzen exportierter Leads: ältere Übertragungen gibt der Job ab MCP 4.36.0 nur gemeinsam frei (DS-190).
- `outreach-export` → Die Datei prüft keine Adressen; „Nur zustellbare Adressen“ gilt nur für die Übertragung an Instantly. Beim Zweck `sending` empfiehlt der Skill, die Adressen vor dem Versand zu prüfen. Die Maps-Attribute stehen als Spalten `attr_maps_claim_status` und `attr_maps_star_scores` in den Zwecken `overview` und `crm`.
- `outreach-personensuche` → Kosten der Suche (ab MCP 4.25.0, DS-243): `search_cost` sagt, ob neue Filterstände gerade Credits kosten; der Skill nennt die Suche dann nicht mehr kostenlos und probiert sparsam. Ein Tageslimit gibt es dort nicht mehr. Suchweg nach dem Stand des Servers (ab MCP 4.29.0, DS-261): zuerst die Branche, eine Nische als Branche und 15 bis 20 Fachbegriffe in der Sprache der Zielfirmen, vor dem Angebot eine Probe je Firma (`one_per_company`); die bisherige Regel „Branche oder Stichworte, nie beides“ und das kurze Kernwort entfallen. `keywords_off` beim Ersetzen der Filter mitnehmen. Eine gestoppte E-Mail-Suche verwirft die Adresse, die gerade gesucht wird (ab MCP 4.28.0, DS-257).
- `outreach-campaign`, `outreach-pipeline` → Agent, den das Konto nicht hat (ab MCP 4.38.0, DS-330): `create_campaign` und `edit_campaign` lassen ihn weg und nennen ihn in `warnings`, statt mit `validation_failed` abzulehnen; der Schlüssel des Qualifizierungs-Agenten steht unter `qualificationSettings.__agentConfig.agentKey`. `quote_lead_run`, `start_lead_run` und `resume_lead_run` antworten mit `agent_unavailable`; ein Lauf, dem der Agent unterwegs fehlt, endet als `failed` oder `completed_with_failures` mit Grund in `statusReason`.
- `outreach-generate` → `save_lead_variables` speichert einen Gedankenstrich ab MCP 4.30.0 als Komma (DS-266).
- `outreach` → Wegweiser für die ähnlichen Firmen. `outreach-setup`, README → nennen die Stände 4.24.0 bis 4.41.0, 81 Werkzeuge und den neuen Skill.

**datenbeschaffung**
- `dealsupply-mcp.md` → `mark_leads_contacted`: ältere Übertragungen gibt der Freigabe-Job ab MCP 4.36.0 nur gemeinsam frei.

## 2026-11-19 – outreach 0.12.0, datenbeschaffung 0.5.4 (nutzt MCP 4.27.0 für gezielte Änderungen an einer Kampagne, MCP 4.32.0 für Filter und Ansichten, MCP 4.37.0 für den eigenen KI-Schlüssel)

Passt zu DealSupply v4.21.0 mit MCP 4.37.0 (DS-267, DS-100, dazu DS-269, DS-124 und DS-125). Die Skills führen zu den neuen Werkzeugen, wo sie der bessere Weg sind, und sagen, wann der alte Weg bleibt. Neues nutzen sie nur, wenn `ping` die Version meldet; ältere Server arbeiten wie bisher.

**outreach**
- `outreach-campaign` → neuer Abschnitt „Gezielt ändern“ (ab MCP 4.27.0, DS-267): Eine Mail ändert `update_campaign_mail` (Betreff, Text, Wartezeit), eine Einstellung `update_campaign_setting` (Name, Sprache, Anrede, Recherche-Stufe, Recherche-Anweisung, Personen je Firma, die sechs Kriterien der Qualifizierung), eine KI-Variable `update_ai_variable` (ab 4.27.0 auch Titel und Beschreibung); `get_campaign_part` liest vorher den Teil und den Stand der Kampagne (`state`: wird gerade geschrieben, aktiver Lauf, Mails in Instantly, Leads mit Mails). Ablauf: lesen, sagen, was die Änderung auslöst, ändern, `changed`, `also_changed` und `notes` weitersagen, Copy prüfen. Der Vollersatz über `edit_campaign` bleibt für Mails anhängen oder entfernen, Varianten, neue Variablen, Schwerpunkte, Station, das Füllen einer leeren Kampagne und für ältere Server.
- `outreach-campaign` → `edit_campaign` (ab MCP 4.26.0, DS-269): erst ohne jede Zustimmung senden und jede Rückfrage einzeln vorlegen. Stehen die Mails schon in Instantly, kommt `confirm_pushed_sequence_change`; `confirm_overwrite=true` beantwortet das nicht mehr. Die Antwort nennt unter `removed`, was entfernt wurde. Bei `variants_transferred` hilft kein Blueprint mit Varianten mehr, sondern die gezielte Änderung der einen Mail. Eine fehlende `intelligence` bleibt ab 4.26.0 stehen. Fehlertabelle: `confirm_pushed_sequence_change`, `mail_not_found`, `research_tier_locked`, `research_tier_unavailable`, `update_failed`, `ai_variable_not_found`.
- `outreach-lists` → neuer Abschnitt „Filter und Ansichten“ (ab MCP 4.32.0, DS-100): `describe_lead_filters` nennt Felder, Operatoren und Werte, `count_leads` zählt einen Filter oder eine Ansicht, ohne Leads zu laden, und listet mit `facets` die Werte dynamischer Felder (Städte, Kategorien, Tags) mit Zahlen, `list_lead_views` zeigt System- und gespeicherte Ansichten, `save_lead_view` und `delete_lead_view` speichern und löschen nur auf Wunsch. Aufbau des Ausdrucks, die drei Orte (`global`, `campaign`, `review`), zählen vor jedem Schreiben, Fehler. `search_leads`, `export_leads`, `add_leads_to_campaign` und `bulk_set_lead_attributes` nennen `filter` und `view_id`; mehr als 1000 Treffer lehnt der Server ab, er schneidet nie ab. Der alte Weg bleibt für ganze Listen (`list_id`), die Suche nach einem Lead und den Dubletten-Abgleich.
- `outreach-pipeline` → Auswahl eines Laufs über Filter oder Ansicht der Kampagne (ab MCP 4.32.0): vorher `count_leads`, dann `filter`/`view_id` direkt an `quote_lead_run` und `start_lead_run`, für den Abo-Lauf `list_leads` im Filter-Modus. „Alles, was ansteht“ ist der Filter `run.open_work`. `lead_ids`, die vorgegebene Auswahl aus dem Startdialog und `select_by_filter` bleiben.
- `outreach-pipeline` → Credit-Konto mit eigenem KI-Schlüssel (`own_ai_key`, ab MCP 4.37.0, DS-125): Die KI kostet keine Credits, das Guthaben zahlt Power-ups und Daten, die Lauf-Quote des Plans begrenzt die Auswahl wie bei `byok`. Power-ups bucht der Lauf dann je Aufruf aus dem freien Guthaben (`power_ups.per_call`), ohne Deckung fällt der Aufruf aus (`credits_short`, `budget_reached`, `wallet_blocked`); ihr Betrag ist ein Höchstwert, kein Preis je Lead. `budget_usd` gilt dort nicht. Eigene Fassung der Kostenzeile im Bericht.
- `outreach-pipeline` → die App wählt die KI-Modelle (ab MCP 4.31.0, DS-124): `model_not_priced` und `model_missing` gehen an den Support statt an den Nutzer, `effort_not_priced` löst die Denktiefe des Agents auf der Seite Agents, `suggestedModel` steht nur noch bei Konten mit eigener Modellwahl, `models` im Start ist Information.
- `outreach-export` → Auswahl nach Filter oder Ansicht: `export_campaign_leads` nimmt keinen Filter, die Leads kommen aus `list_leads` im Filter-Modus und gehen als `scope="selection"` mit `lead_ids` hinein; die Zahlen der Review-Reiter nennt `list_lead_views(place="review", with_counts=true)`.
- `outreach-launch` → Eine einzelne Mail einer laufenden Kampagne ändert `update_campaign_mail`; Instantly behält den alten Text bis zur Übertragung in der App (`instantly_needs_transfer`). `get_campaign_part(part="state")` zeigt, ob die Mails in Instantly stehen und ob dort ein älterer Text liegt. `mark_leads_contacted` nimmt ab MCP 4.32.0 auch Filter oder Ansicht.
- `outreach-abo-lauf` → Die Lead-Liste kann aus einem Filter oder einer Ansicht kommen; beim Fortsetzen in neuer Sitzung denselben Filter erneut aufrufen. Am Abo-Lauf selbst ändert der eigene KI-Schlüssel nichts.
- `outreach-generate`, `outreach-verify` → verweisen für den festen Text einer Mail auf `update_campaign_mail`.
- `outreach` → Wegweiser für gezielte Änderungen und für Filter und Ansichten; `own_ai_key` bei Guthaben und Limits; Workspace-Regel nennt die Filter-Werkzeuge ohne Objekt-ID.
- `outreach-setup`, README → nennen die Stände 4.26.0, 4.27.0, 4.31.0, 4.32.0 und 4.37.0 und den eigenen KI-Schlüssel beim Abrechnungsmodus.
- Nachbesserung nach dem Test auf Staging (MCP 4.37.0, fünf Aufgaben):
  - `outreach` → neue Versions-Regel: `ping` einmal je Gespräch, ein neues Werkzeug zeigt die Tool-Liste, einen neuen Parameter an einem alten Werkzeug nur die Version. Der Einstieg prüft die Verbindung mit `ping`. Der Wegweiser nennt für Zählfragen zu einer Kampagne `place="campaign"` mit `campaign_id`.
  - `outreach-lists` → Facetten enden still bei den 50 häufigsten Werten je dynamischem Feld: nie als vollständig ausgeben, mit `value_search` nachfassen. In den Filter gehört der `key` der Facette, nicht das `label`. `"__none__"` gilt auch bei dynamischen Feldern. Welches Feld für „ohne E-Mail“ gilt (`lead.email`, `contact.sending_address`, `contact.email_state`, `contact.send_block`). Arbeitsvorräte nach `workQueue` aus der Antwort. `save_lead_view`: erst zählen und auf das Ja warten, bei 0 Treffern vorher sagen, danach mit `list_lead_views(with_counts=true)` bestätigen. Abläufe mit `place="campaign"`. Gleichstand bei „die meisten“: beide nennen.
  - `outreach-pipeline` → Das Angebot nennt `matched_total` und `requested_count` (ein Feld `selected` gibt es nicht); `reused_research_count`, `stage_credits` und `with_work_credits` gehören in die Preisnennung. Der `quote_hash` bindet den Preisstand, nicht die Auswahl: beim Start wörtlich denselben Filter übergeben. Die Vorprüfung liest ab MCP 4.27.0 `get_campaign_part` statt des ganzen Exports; für eine reine Preisfrage reicht das Angebot. `mail_queue` und `not_contacted` sind keine Arbeitsvorräte, `interest_shown` ist einer.
  - `outreach-campaign` → Für eine gezielte Änderung mit genannter ID ist nur `get_campaign_part` Pflicht, `list_campaigns` und der Export entfallen. Die Copy-Prüfung reicht bei einer Einzeländerung so weit wie die Änderung; ein ausdrücklicher Wunsch des Nutzers (etwa ein Betreff für Mail 2) wird mit seiner Folge genannt und ausgeführt. Neuer Ablauf „Anrede oder Sprache umstellen“: vorher und nachher Variablen und Mails lesen, alle Prompts mit fester Anrede nennen (auch `hallo` und `intro`), einen eigenen `routing`-Prompt nicht durch die App-Fassung ersetzen.
- Nachbesserung nach dem zweiten Test auf Staging:
  - `outreach-pipeline` → `max_credits` ist je Lead die Summe der Preise seiner offenen Stufen, nicht Leads mal `credits_per_lead`; `reused_research_count` erklärt nur einen Teil. Die Zusammensetzung zeigt `count_leads` mit `facets=["run.open_work"]` auf demselben Filter. Aus den Zahlen des Servers herleiten ist erwünscht, als Preis gilt immer die Zahl des Angebots. Bei einer reinen Preisfrage entfallen `list_power_ups` und `list_lead_runs`.
  - `outreach-lists` → Rezept für die vollständige Werteliste: Restzahl über `not_in` auf die gesammelten `key` (blättert nicht), `value_search` mit Teiltexten, Abbruch bei Restzahl 0; ab 200 Leads Rest oder zehn Suchen der Export. `contact.status` `do_not_contact` als eigener Grund für „nicht anschreibbar“.
  - `outreach-campaign` → Anrede oder Sprache: Der Hinweis des Servers kommt pauschal, erst das Lesen entscheidet; passen alle Texte schon, ist es ein Aufruf ohne Liste und ohne zweites Ja. `list_workspaces` ist bei genannter Kampagnen-ID entbehrlich, wenn `ping` einen Workspace zeigt.

**datenbeschaffung**
- `dealsupply-mcp.md` → neuer Abschnitt „Filter und Ansichten“ (ab MCP 4.32.0): `describe_lead_filters`, `count_leads` und `list_lead_views` für Zahlen und Verteilungen im Bestand vor einem Scrape; Signaturen von `search_leads`, `export_leads`, `add_leads_to_campaign`, `mark_leads_contacted` und `bulk_set_lead_attributes` um `filter` und `view_id` ergänzt. Nach dem Test: Grenze von 50 Werten je Facette, `key` statt `label`, `"__none__"` bei dynamischen Feldern, die Felder für „ohne E-Mail“.

## 2026-11-17 – outreach 0.11.0 (nutzt MCP 4.33.0 zum Melden; folgt auf outreach 0.10.3)

Fehler und Wünsche gehen aus dem Chat an DealSupply (DS-278). Die Skills fragen erst, gemeldet wird nur nach einem Ja. Das Werkzeug `report_feedback` gibt es ab MCP 4.33.0 und nur, wo DealSupply das Melden eingerichtet hat; fehlt es in der Tool-Liste, verweisen die Skills auf „Melden“ in der App, sonst ändert sich nichts.

**outreach**
- `outreach` → neue Melde-Regel für alle Skills: Nach einem Fehler, der sich nicht im Chat lösen lässt, kommt die Frage „Soll ich das als Fehler an DealSupply melden?“, gemeldet wird erst nach einem Ja mit `report_feedback` und `attach_last_failure=true`, damit die Aufzeichnung des Servers mitgeht statt einer Nacherzählung. Selbst lösbare Fehler (falsche ID, `validation_failed`, Scope, Workspace, Credits, Limits) sind kein Anlass. Kann DealSupply etwas nicht, bietet der Skill an, das als Wunsch zu melden. Kein Geheimnis und keine Daten von Leads im Text; danach der Weg zum Stand: Roadmap, Reiter „Meine Meldungen“, ein Punkt an „Roadmap“ zeigt Neues. `rate_limited` (höchstens 10 Meldungen je Stunde, zusammen mit der App) und `feedback_failed` (auf „Melden“ in der App verweisen) sind beschrieben.
- `outreach-campaign`, `outreach-import`, `outreach-lists`, `outreach-export`, `outreach-qualify`, `outreach-research`, `outreach-generate`, `outreach-verify`, `outreach-pipeline`, `outreach-launch`, `outreach-leads-finden`, `outreach-personensuche` → verweisen auf die Melde-Regel.
- `outreach-abo-lauf` → fragt nach dem Bericht einmal für alle Fehler der Agents, je Fehlerbild eine Meldung mit `failed_call_id`.
- `lead-agent`, `verify-agent` → melden nie selbst, sondern nennen den Fehler in ihrer Antwort.
- `outreach-setup`, README → nennen MCP 4.33.0 für das Melden.

## 2026-11-16 – outreach 0.10.3, datenbeschaffung 0.5.3 (benötigt MCP 4.23.0 für das Zurücksetzen exportierter Leads)

Passt zu DealSupply mit MCP 4.23.0 (DS-190). Hochgeladene, nie angeschriebene Leads lassen sich nach dem Löschen in Instantly zurücksetzen; DealSupply prüft dafür in einem Job, ob sie dort fehlen und ob Instantly eine Mail an sie listet. Ältere Server lehnen das Zurücksetzen weiter mit `reset_blocked.exported` ab.

**outreach**
- `outreach-launch` → Aufräumen: Leads in eine andere Kampagne holen (etwa eine Sie-Fassung): in Instantly löschen, `mark_leads_contacted(status="not_contacted", confirm_reset=true)`, dann `release_job.job_id` mit `get_job_status` abwarten (große Mengen dauern Minuten) und das Ergebnis je Grund dem Nutzer sagen.

**datenbeschaffung**
- `dealsupply-mcp.md` → `mark_leads_contacted`: `release_job` und die Gründe `exported`, `exported_sent`, `exported_unverified`, `instantly_unavailable` im Ergebnis des Jobs.

## 2026-11-15 – outreach 0.10.2 (benötigt MCP 4.16.0 für Leads finden und die Personensuche)

Nachbesserungen an den beiden Such-Skills nach einem Probelauf. Kein neues Werkzeug.

**outreach**
- `outreach-leads-finden` → Branchen mit mehreren Wortformen suchen (Tätigkeit, Beruf, englisch) und verwandte Branchen zusammen ins Angebot nehmen. Ob ein Budget für das ganze Gebiet reicht, sagt der Skill nach `limits.whole_areas` und den Zahlen, mit Budget nur als Schätzung. Hinweis `estimate_from_start_values`. Erste Statusabfrage nach etwa 10 Sekunden. `merged` erklärt: ein weiterer Standort derselben Firma ist berechnet, aber kein eigener Lead. Nach `cap_reached` Weitersuchen anbieten, ohne weitere Betriebe zu versprechen. Klarer: Stadt oder Postleitzahl, Parameter weglassen statt leer senden, `start_arguments` Feld für Feld übergeben.
- `outreach-personensuche` → neuer Abschnitt, wie man sucht: breit anfangen, Branche oder Stichworte, für die Leitung alle fünf Führungsebenen statt eines Jobtitels, Jobtitel in beiden Sprachen. Vorgehen bei wenigen oder keinen Treffern: Zahlen aus `loosened` nennen, einen Lockerungsschritt vorschlagen, den Nutzer entscheiden lassen, das Gewerbe nie stillschweigend weglassen. Treffer vor dem Angebot auf Plausibilität ansehen. Bei `people.max` 0 kein Angebot zur Zustimmung und kein Start. Orte: nur den genau passenden Eintrag, `key` gehört nicht in den Filter, `exclude` ist nie Pflicht. `website_only` sortiert erst bei der Übernahme aus; `count` zählt in der Reihenfolge der Trefferliste.
- `outreach-personensuche` (dritter Test) → Suchregeln als eine Folge: Start mit Ort und einem Filter für das Gewerbe; Branche statt Stichworte, nie dazu; das kurze Kernwort nur in kleinen Gebieten; Jobtitel als Alternative zu den Führungsebenen mit den zusammengesetzten Titeln der Branche; `exact_job_titles` für Funktionen. Lockern: `loosened` zuerst lesen und nur den Schritt vorschlagen, der mehr verspricht; Umland vor Bundesland, die Zahl erst nach dem Umstellen; bei fremden Gewerben zurück auf das engere Gebiet. Ausdrücklich genannte Rolle und Größe fallen nur mit Zustimmung. Jobtitel nur, wenn die Führungsebenen null oder fast nichts liefern; das Weiten des Orts zählt nicht zu den zwei Änderungen und geht vom Stand mit Rolle aus.
- Nachtest Verify und Kampagne → `outreach-campaign`: Die Prüfung auf vorhandene Leads liest den ganzen Bestand im Listenmodus (Urteil unter `qualification.fitLevel`) und gilt auch beim Bearbeiten, sobald sich Zielgruppe oder Angebot ändern; „Für Erfahrene“ nur beim Anlegen und beim Füllen einer leeren Kampagne. `outreach-verify`: Berichte je Modus mit einer Zeile für `hinweis`, Einleitung und Hinweise an Schritt 4 angeglichen. `verify-agent`: liest `get_lead_data` immer (Kontaktstatus, Adress-Urteile, Website- und Firmenfakten), Routing-Fall A, B oder C ist kein Befund. `kern/check_copy.py --dealsupply`: unbekannte Platzhalter, eigene Unterschrift, fehlendes `{{ai.hallo}}`, `{{ai.intro}}` oder `{{ai.routing}}` und „Link“ in einer Frage sind Fehler; der Skill nennt, was das Skript prüft und was nur der Agent. Neu `references/beispiel-sequenz.md` als Beispiel in der Form von DealSupply.
- `outreach-personensuche` (Nachtest) → Stufenfolge für die Rolle: Führungsebenen, dann Jobtitel statt Führungsebenen, erst dann ohne Rolle mit Auswahl von Hand über `deselected`; eine ausdrücklich verlangte Rolle wird nie stillschweigend aufgegeben. Ein Katalogtreffer für eine Branche heißt nicht, dass die Firmen dort einsortiert sind. `count` zählt nach dem Abwählen. Vor dem Angebot nach dem Ziel fragen. `outreach-leads-finden` → `start_arguments` gelten unverändert, auch mit Standardwerten; Faustregel für Wortformen; gleichnamige Orte bestätigen lassen.
- `get_lead_data` → Alle Blöcke liegen unter `lead` (`lead.emailGeneration`, `lead.researchGeneration`, `lead.qualificationGeneration`, `lead.research`); die Skills und Agenten schreiben die Pfade jetzt überall so. Immer mit `stage` abrufen; der Mail-Block ist groß, gezielt die benötigten Schlüssel lesen.
- `outreach-verify`, `verify-agent` → Ein fehlender Schluss im Intro ist nie ein Befund. Im Modus „nur Urteil“ wird nichts geschrieben, auch nicht nachgebessert; nachgebessert wird erst nach Zustimmung des Nutzers. Die Sub-Agent-Vorlage folgt demselben Verfahren wie der `verify-agent` (drei Urteile, Schreiben nur im Modus „entscheiden“).
- `outreach-campaign` → Leere Kampagne füllen: vorhandene Leads und ihre Urteile nennen, bevor für einen anderen Zielkunden eingerichtet wird. `setup_state` und `setup_path` können `null` sein. Routing-Prompt ohne MCP-Prompts aus `routing-baustein.md` (Stand v4.20.0). Schema: Werte für `tone`, `researchDepth`, `researchGoals`, `researchPriorities`.
- `outreach-pipeline` → `skipReasons` kennt `no_offer_focus`; erste Statusabfrage nach etwa 10 Sekunden, dazwischen wirklich warten.
- `outreach-copy` → `kern/check_copy.py` ist mit Pfad und Aufruf beschrieben und versteht die Platzhalter der Sequenz: `{{ai.hallo}}` gilt als Anrede, `{{ai.intro}}` zählt mit. Neu `tests/test_check_copy.py`.
- `outreach-qualify`, `lead-agent`, `references/qualifizierung.md` → „Kein Geschäftsbetrieb“ braucht einen Beleg; eine vorübergehend nicht lesbare Website ist kein Ausschluss.

## 2026-11-15 – outreach 0.10.1, datenbeschaffung 0.5.2 (benötigt MCP 4.17.0 für Website-Fakten und Firmenfakten)

Die Skills folgen dem Server bis MCP 4.22.0 in allem, was noch fehlte (DS-107, DS-108, DS-109, DS-180, DS-237, DS-239, DS-244). Neues nutzen sie nur, wenn `ping` die Version meldet.

**outreach**
- `lead-agent`, `outreach-research`, `outreach-generate` → Website-Fakten (`lead.websiteFacts`) und Firmenfakten (`lead.companyFacts`) ab MCP 4.17.0: neutral nennen, ohne Defizit-Ton; Tracking und Pixel sind nie Aufhänger einer Mail; „nicht geprüft“ heißt nie „nichts gefunden“; ein Näherungswert steht nie als genaue Zahl in einer Mail.
- `outreach-verify`, `verify-agent` → prüfen genau das und lehnen sonst ab.
- `outreach-copy` (SKILL, `kern/copy-lehre.md`, `references/`) → Geht es um die Firma oder um das, was sie bekommt, steht ihr/euer („auf euch zugeschnitten“, „ich hab was für euch“); die Person selbst bleibt im Singular. Das galt bisher als Fehler.
- `outreach-campaign` → Schwerpunkte tragen `catchAll` am Auffang-Schwerpunkt; exportierte Schwerpunkte unverändert zurückschicken, sonst geht der Auffang verloren. `ctaNoun` bleibt ohne Anredewort. Eine Kampagne aus Leads finden nimmt den ersten Blueprint ohne Rückfrage an (ab MCP 4.18.0).
- `outreach-qualify`, `outreach-research`, `lead-agent` → `agent.additionalPrompt` trägt ab MCP 4.18.0 nur noch die Anweisung des Agenten-Profils.
- `outreach-import` → verweist auf `outreach-leads-finden` und `outreach-personensuche`; der Satz, Beschaffen passiere nur außerhalb von DealSupply, ist richtiggestellt. Place ID und CID: was der Server ab MCP 4.16.0 selbst erkennt und warum `place_id` weiter mitgegeben wird.
- `outreach-lists` → verweist auf beide Skills; `export_leads` nennt `googlePlaceId` und `googleCid`; `check_leads_exist` nennt `person_key` bei Personen-Leads.
- `outreach-pipeline`, `outreach-abo-lauf` → Personen-Leads ohne Adresse (`people_without_address_count`); `unknown_power_up` bei einem Schalter ohne passende Stufe.
- `outreach-leads-finden` → Rest-Gebiet (ab MCP 4.22.0): dasselbe Gebiet kann ein zweites Mal erscheinen, der Fortschritt fällt dann zurück. Mitgekaufte Rezensionstexte kosten im Lauf nicht noch einmal.
- `outreach-setup` → nennt die Stände 4.17.0 bis 4.22.0.

**datenbeschaffung**
- `datenbeschaffung`, `datenbeschaffung-referenzen`, `dealsupply-mcp.md` → Die Aussage, DealSupply finde selbst keine Leads, ist richtiggestellt: Für lokale Betriebe und Entscheider zuerst auf `outreach-leads-finden` und `outreach-personensuche` verweisen. Die Wege mit eigenem Anbieterkonto bleiben, wie sie sind.
- `dealsupply-mcp.md` → Place ID und CID am Lead (ab MCP 4.16.0).

## 2026-11-15 – outreach 0.10.0 (benötigt MCP 4.16.0 für Leads finden und die Personensuche)

Neue Leads direkt aus DealSupply: lokale Betriebe über Google Maps und Entscheider in Firmen über die Personensuche. Beides führt das Plugin jetzt Schritt für Schritt. Jeder Schritt, der Credits kostet, läuft erst nach der Zustimmung des Nutzers zum Angebot. Die Werkzeuge gibt es ab MCP 4.16.0 (`ping`); auf älteren Servern sagen die Skills das dem Nutzer.

**outreach**
- Neu `outreach-leads-finden` → Branche und Gebiet aus dem Katalog (`search_prospect_categories`, `search_prospect_areas`), Angebot (`quote_prospect_search`) zeigen, nach Zustimmung starten (`start_prospect_search`), Stand abfragen (`get_prospect_search_status`), Ergebnis berichten, an eine bestehende oder neue Kampagne übergeben (`hand_over_prospect_search`). Dazu weitersuchen (`resume_prospect_search`), weitere Gebiete in dieselbe Liste, aussortierte Einträge ohne Mehrkosten übernehmen (`import_prospect_entries`), abbrechen. Eine Störung der Datenquelle wird als Störung gemeldet, nie als leeres Gebiet.
- Neu `outreach-personensuche` → Filterwerte aus dem Katalog (`search_people_filter_values`), Suche anlegen und kostenlos blättern (`create_people_search`, `list_people_results`, `update_prospect_search`), Angebot für die Übernahme (`quote_people_import`) und nach Zustimmung übernehmen (`import_people`), Angebot für die E-Mail-Suche (`quote_people_email_search`) und nach Zustimmung starten (`start_people_email_search`), stoppen (`cancel_people_step`).
- `outreach` → leitet zu beiden Skills weiter; eine Regel für alles, was Credits kostet: erst Angebot, dann Zustimmung, dann Start. Die Workspace-Regel nennt die neuen Werkzeuge.
- Ist eine Funktion für ein Konto nicht freigeschaltet (`feature_disabled`), sagen die Skills das freundlich und nennen den Import als Weg.
- `outreach-setup`, README → abgestimmt auf MCP 4.22.0. Ähnliche Firmen führen die Skills noch nicht.

## 2026-11-15 – outreach 0.9.0, datenbeschaffung 0.5.1, fulfillment 0.1.6 (benötigt MCP 4.16.0 für Budget in Credits und Fortsetzen nach einem Budget-Stopp)

Kampagnen entstehen wie in der App, Läufe und Urteile folgen dem Server, und das Produkt heißt überall DealSupply (DS-231, DS-232, DS-233). Was neuer ist als MCP 4.15.0, nutzen die Skills nur, wenn `ping` 4.16.0 oder höher meldet; auf älteren Servern gelten die bisherigen Regeln.

**outreach**
- `outreach-campaign`, `outreach-copy` → Neue Kampagnen bekommen wie in der App die Variable `routing` (Routing-Absatz im Abschied, Prompt wörtlich aus dem Server, je Sprache und Anrede) und enden in jeder Mail mit der Grußformel und `{{accountSignature}}`; nach Name, Rolle oder Firma für eine Unterschrift wird nicht mehr gefragt. Der `intro`-Prompt trägt nur noch, was für die Kampagne gilt, die allgemeinen Opener-Regeln legt der Server dazu.
- `outreach-campaign` → `edit_campaign` läuft zuerst ohne `confirm_overwrite`: Nur so sagt der Server, ob die Mails schon nach Instantly übertragen sind. Dann wird vor dem Ersetzen ausdrücklich gefragt.
- `outreach-copy` (SKILL, `references/`, `kern/`) → feste Angebotssätze und Beispiele wie in der App; `kern/check_copy.py --sprache en` kennt die englische Grußformel und Anrede.
- `outreach-pipeline` → Budget eines Server-Laufs als Betrag in Credits (`budget_credits`, ab MCP 4.16.0), `capped_by` nennt den Grund einer Kappung, gekappte Leads bleiben offen im Lauf. Ein Lauf, der am Budget stoppt, wird mit neuem Budget fortgesetzt (`resume_lead_run`, Angebot vorher über `quote_lead_run` mit `lead_run_id`) statt neu gestartet. Neue Ablehnungen `budget_too_low`, `budget_used_up`, `billing_mode_changed`. Bei eigenem OpenRouter-Key deckelt `budget_usd` den Lauf. Vor MCP 4.16.0 wird `budget_credits` nie gesendet.
- `outreach-pipeline`, `outreach-abo-lauf` → Google-Bewertungen (`google_reviews`, ab MCP 4.16.0) sind ein fester Schritt des Server-Laufs; im Abo-Lauf nutzt der `lead-agent` Bewertungen, die schon am Lead liegen.
- `outreach-research`, `lead-agent` → Die Recherche schreibt das Berichtsformat des Servers (neu `references/berichtsformat.md`); der Mail-Block wird erst nach der Recherche geladen (`get_lead_data` mit `stage`).
- `outreach-qualify`, `lead-agent` → Urteile als offener Vorfilter, kein Urteil aus den Importdaten allein, aussortierte Leads nach geänderten Kriterien nur mit Zustimmung neu urteilen.
- `outreach-verify`, `verify-agent`, `lead-agent` → Anker-Rangfolge und Plural erst ab drei Rezensionen wie der Server; `markWritten: satz_zu_lang` ist ein Befund; ein `routing`, das bei zwei angeschriebenen Personen die andere als Alternative nennt, wird abgelehnt.
- `outreach-lists` → `check_leads_exist` hat einen gemeinsamen Deckel je Trefferliste; `lead_mutation_busy` bei `delete_list` (ab MCP 4.16.0): kurz warten und wiederholen.
- `outreach-launch` → DealSupply als Produktname; die Checkliste erwartet die Signatur im Versandpostfach; neue Ansprache versendeter Leads auch direkt über `start_lead_run(reset_contacted=true)`, nur nach Zustimmung.
- `outreach-setup` → Wer bisher nur über Akquise in die App kam, meldet sich zuerst dort an und verbindet danach im selben Browser. In Claude Code heißt die mitgebrachte Verbindung `plugin:outreach:dealsupply`.
- `outreach-update` → Schritte für Claude Code bei einer alten Version (Marketplace und Plugin aktualisieren, Auto-Update einschalten, mehrere Profile, alte Quelle); ältere Verbindungen vor der Prüfung entfernen.
- Live-Ansicht → erkennt die mitgebrachte Verbindung auch unter ihrem Namen in Claude Code; ein Lauf kommt auch aus `budget_exhausted` zurück.
- README, `outreach-setup` → abgestimmt auf MCP 4.16.0. Leads finden, Personensuche und ähnliche Firmen führen die Skills noch nicht.

**datenbeschaffung**
- DealSupply als Produktname in allen Skills und Referenzen; die Referenz `listm8-mcp.md` heißt jetzt `dealsupply-mcp.md`.
- `dealsupply-mcp.md` → gemeinsamer Deckel bei `check_leads_exist`; `delete_list` ab MCP 4.16.0 behält Leads mit laufendem Job oder offener E-Mail-Suche und meldet `lead_mutation_busy`.
- `datenbeschaffung-update` → Schritte für Claude Code wie in `outreach-update`.

**fulfillment**
- Beschreibung des Plugins: Die Seite wird nicht auffindbar veröffentlicht, der Link am Lead gespeichert.
- `fulfillment-update` → Schritte für Claude Code wie in `outreach-update`.

## 2026-11-10 – outreach 0.8.0 (benötigt ListM8 MCP 4.15.0 für „Angebot je Lead“)

„Angebot je Lead“ folgt dem freigegebenen Wortlaut und der Nummerierung der App (DS-195, Server DS-206). Plugin und Server kommen im selben Release: Ein Server vor 4.15.0 zählt das Haupt-Angebot als letzte Nummer, dort legt das Plugin nur noch Kampagnen mit einem Angebot für alle an.

**outreach**
- `outreach-copy/references/fuer-erfahrene.md` → Die Anweisung ist neu aus dem Server übernommen (Deutsch Du, Deutsch Sie, Englisch): Absatz 1 und 3 in Kundensprache, kein Echo des Intros in Absatz 2, strengere Länge, keine Zahlen aus der Recherche, Lieferzusage der Karte C ohne den Satz zur Schlussfrage. Das Haupt-Angebot ist Angebot 1, die weiteren folgen ab 2; passen mehrere, gilt das mit der kleinsten Nummer. ListM8 baut die Anweisung beim Import selbst, das Plugin zeigt sie nur vor dem Anlegen.
- Mail 3 mit „Angebot je Lead“ endet mit „Melde dich gerne, wenn das Thema für dich relevant ist.“ (Sie „Melden Sie sich gerne, wenn das Thema für Sie relevant ist.“, englisch “Feel free to get in touch if this is relevant for you.”); `kern/check_copy.py` und die Beispiele folgen.
- `outreach-generate`, `lead-agent` → Wahl nach der kleinsten Nummer, sonst das Haupt-Angebot (Nummer 1); `validation_failed` bei fehlendem oder unbekanntem `angebot`: Nummer korrigieren und erneut speichern.
- `outreach-verify`, `verify-agent` → prüfen die Wahl nach derselben Regel.
- `outreach-campaign` → `offer_per_lead_inconsistent` beim Bearbeiten: nicht erneut senden, sondern Mail 1 mit ihren Varianten und die drei Variablen passend mitschicken oder in der App umschalten lassen; beim Anlegen kommt dieselbe Lücke als Warnung und wird vor den Leads repariert; nicht übernommene Station-Antworten aus `warnings` dem Nutzer zeigen.
- `outreach-verify`, `verify-agent` → prüfen auch die neuen Regeln der Anweisung (kein Echo des Intros, keine Zahl aus der Recherche).
- `outreach-setup`, README → abgestimmt auf MCP 4.15.0.
- `outreach-update` → neuer Abschnitt für das Update von 0.5.x oder älter: Verbindung `dealsupply` einmal neu anmelden, danach eine von Hand angelegte oder alte Verbindung `akquise` entfernen.

## 2026-11-10 – outreach 0.7.0, fulfillment 0.1.5 (benötigt ListM8 MCP 4.14.0 für „Angebot je Lead“)

Neue Kampagnen starten wie in der App einfach: ein Angebot für alle Leads mit dem festen zweiten Satz der Karte, ohne A/B-Test. Tests und „Angebot je Lead“ gibt es für Erfahrene auf Wunsch (DS-195, Weg A). „Angebot je Lead“ braucht ListM8 MCP 4.14.0 (`ping`); ältere Server bekommen immer ein Angebot für alle, alles andere läuft dort wie bisher.

**outreach**
- `outreach-copy` (SKILL, `references/copy-lehre.md`, `kern/copy-lehre.md`, beide `marketing-offer.md`, `beispiel-blueprint.md`, `kern/beispiele.md`) → Der zweite Satz zum Angebot ist bei Karte A, B und C der feste Satz der App (C „Ich bin gerade noch an den letzten Feinheiten dran.“, A „Darin wäre alles genau auf euch zugeschnitten.“, B „Im Pilot bekommt ihr das kostenlos, dafür bräuchten wir nur ehrliches Feedback.“, je in der Sie-Form und auf Englisch), D und E ohne. `angebot_ausfuehrung` entsteht nicht mehr von selbst. Angebotssatz, zweiter Satz und Schlussfrage stehen immer in drei eigenen Absätzen. Bestehende Kampagnen mit `angebot_ausfuehrung` behalten ihre Variable.
- Neu `outreach-copy/references/fuer-erfahrene.md` → die eine Frage „Für Erfahrene“ beim Anlegen; Tests in Mail 1 wie in der App (Betreff-Test als B mit „Frage zu {{Firma}}“, Intro-Test als nächste Variante, beide A, B und C), Empfehlung „ohne Tests“; „Angebot je Lead“ für Karte A und C mit denselben Feldern wie die Karten der App (Haupt-Angebot plus höchstens drei weitere, je Sache, Wort, Detail und Bedingung aus den sieben Website-Merkmalen), Vorschlägen, der abgenommenen Vorlage (Deutsch Du, Deutsch Sie, Englisch), Blueprint (Station-Antworten `offerPerLead`, `offerCards`, drei Platzhalter in Mail 1, Mail 3 neutral) und Beispiel.
- `outreach-campaign` → fragt einmal „Für Erfahrene“, baut ohne Wahl den Standard, zeigt bei „Angebot je Lead“ Angebote und Anweisung vor dem Anlegen und prüft danach den Station-Block. Keine `offerFocuses`, keine `offerRole`, kein `offerPrompt`. Beim Bearbeiten bleiben Varianten, Schwerpunkte, Station und Variablen, wie sie sind; „Angebot je Lead“ für bestehende Kampagnen in der App.
- `outreach-launch` → der A/B-Test ist ein Punkt der Launch-Checkliste nur bei gewählten Tests.
- `outreach-verify`, `verify-agent` → ein fester zweiter Satz und fehlende Varianten ohne gewählte Tests sind kein Befund; bei „Angebot je Lead“ sind `offer_text` und `offer_cta` Serverwerte, `angebot_ausfuehrung` wird nach den Regeln der Anweisung geprüft, die Wahl des Angebots gegen den `WEBSITE-BEFUND`.
- `outreach-generate`, `lead-agent` → bei „Angebot je Lead“ die Nummer unter `angebot` melden, nur Absatz 2 schreiben, `offer_text` und `offer_cta` leer schicken.
- `kern/check_copy.py` → Step 3 darf mit „Angebot je Lead“ mit dem neutralen Schluss enden.
- `outreach-setup`, README → abgestimmt auf MCP 4.14.0.
- Enthält die Copy-Korrekturen aus DS-180 (Betreff B „Frage zu {{Firma}}“, Auffang-Schwerpunkt, eine Längenregel), die bisher ohne eigene Version waren.

**fulfillment**
- `fulfillment`, `fulfillment-referenzen` (`lead-kontext.md`, `demo-link.md`, `qualitaet.md`), `demo-webseite` → Bei „Angebot je Lead“ ist das versprochene Angebot der Wert von `offer_text` des Leads, nicht das Haupt-Angebot. Ein On-Top-Detail gibt es nur, wo der zweite Satz eins nennt; der feste Feinheiten-Satz nennt keins, dann entfällt „Ich habe vor allem … umgesetzt.“ und nichts wird erfunden.

## 2026-11-07 – outreach 0.6.0, datenbeschaffung 0.5.0, fulfillment 0.1.4

Sammelstand auf ListM8 MCP 4.12.0 (Stand develop, nächster Release nach v4.18.4). Er bringt alles, was der Server seit 4.0.0 kann und die Skills bisher nur auf Zweigen kannten, dazu die Copy-Nacharbeit von 0.4.8 bis 0.5.9 (Einträge darunter). Neues nutzen die Skills nur, wenn `ping` die passende Version meldet; ältere Server ab 3.0.0 laufen weiter wie bisher.

**outreach** (neu in diesem Stand, MCP 4.9.0 bis 4.12.0)
- `outreach-campaign` → Blueprint mit A/B-Varianten (`sequence.steps[].variants`, `variantAActive`, `aiVariables[].angle`/`title`/`description`/`role`), Schwerpunkten (`campaign.offerFocuses`, bis 20, Prüffragen mit `fitsWhen`), Angebotsblöcken (`aiVariables[].offerRole`), zwei Personen je Firma (`campaign.recipientsPerCompany`) und Station (`campaign.station`, nur aus dem Export übernehmen). Beim Bearbeiten Varianten mitschicken; `confirm_discard_variants` nur nach Ja mit `discard_variants=true`, `variants_transferred` ist nicht übersteuerbar (MCP 4.11.0).
- `outreach-campaign`, `outreach-pipeline`, `outreach` → Eine in der App eingerichtete Kampagne gibt `release_campaign` frei, nur nach ausdrücklichem Ja; `release_blocked` nennt die Lücken. `start_lead_run` lehnt bis dahin mit `setup_open` ab, im Karten-Test sperrt `model_trial_locked` teure Modelle und Deep (MCP 4.9.0).
- `outreach-generate`, `lead-agent` → Angebotsblöcke: `schwerpunkt` mit Grund, je Block `<name>__stand` `uebernommen` (Vorlage vom Server) oder `angepasst` mit Grund, `proof` und `noun` nie schreiben; `no_offer_focus` überspringt den Lead (`grund=kein-schwerpunkt`), `set_offer_focus` nur auf Wunsch des Nutzers. Person 2 über `second_person` im selben Aufruf, mit eigenem Intro und derselben Anredeform; `second_person_not_open`. Antwortfelder `offer_blocks`, `second_person`, `server_adjusted` (MCP 4.11.0, 4.12.0).
- `outreach-verify`, `verify-agent` → `get_lead_variables` mit `markWritten`, `offerRole`/`templateState` (eine Vorlage ist ein Serverwert und kein Befund zum Wortlaut), `offerFocus` und `secondPerson`; Person 2 wird mitgeprüft, eine Freigabe gilt für beide.
- `outreach-export` → Spalten für Person 2 und `rows_per_person`. `outreach-lists` → `check_leads_exist` trifft Person 2 (`matched_via: second_person`).
- `outreach-setup`, README → Versionsliste von 4.0.0 bis 4.12.0, 46 Tools.
- Power-ups gelten ab MCP 4.6.0 (die Zweige nannten 4.1.0 bzw. 4.4.0, so hat der Server sie nie ausgeliefert).
- Live-Ansicht → die Tests zu Leads ohne E-Mail laufen über die Verbindung `dealsupply` (44 Tests grün).

### Bisher nur auf Zweigen: Intro-Varianten mit Tags und Verbindung `dealsupply` (MCP 4.10.0, PR #19)

Passt zu ListM8 MCP 4.10.0 (Sammelstand des Redesigns, DS-103). Die Verbindung zieht von `outreach.akquise.de` nach `app.dealsupply.ai`.

*outreach* (Verbindung `dealsupply`)
- `.mcp.json`, `mcp.json` → Die mitgelieferte MCP-Verbindung heißt `dealsupply` und zeigt auf `https://app.dealsupply.ai/_mcp/v1`; die Verbindung `akquise` (`outreach.akquise.de`) entfällt. Nach dem Update `dealsupply` einmal anmelden (Claude Code `/mcp`, Claude App unter Connectors, Codex `codex mcp login dealsupply`); eine von Hand angelegte Verbindung `akquise` entfernen.
- `outreach-setup`, README → Einrichtung mit `dealsupply`, Hinweis zum Umstieg von `akquise`, Kunden anderer Outreach-Apps lassen `dealsupply` unverbunden.
- Live-Ansicht → Standard-Server `dealsupply`, Links in die App auf `app.dealsupply.ai`; Server mit anderem Namen (auch ein altes `akquise`) erkennt sie weiter an ihren Tools. Tests umgestellt.

*outreach* (Intro-Varianten mit Tags, MCP 4.10.0)
- `outreach-generate`, `lead-agent` → Intro-Variablen aus `emailGeneration.introVariables` in Rangfolge; Variante A ist das erste Element (meist `intro`, maßgeblich ist die Position, nicht der Name), dann `intro_b` …, jede mit eigenem Anker nach dem Block INTRO-VARIANTEN UND TAGS im `systemPrompt`. `expectedOutput` wörtlich übernehmen, also je Intro-Variable `<name>__anker` und `<name>__schluss` mitschicken. Eine weitere Variante ohne guten eigenen Anker ist ein Rückfall (`"<name>__anker": "rueckfall"`, leerer Wert); der Server speichert sie ohne eigenen Text, gesendet wird der aktuelle Text von Variante A. Eine wörtliche Kopie von A zählt ebenfalls als Rückfall. Zwei selbst geschriebene Varianten enden nie gleich, sonst `validation_failed`. `save_lead_variables`-Referenz mit `tags_written` und `fallbacks`.
- `lead-agent` (Nachbessern) → unveränderte Variablen mit ihren Tags aus `anchorWritten`/`closingWritten` zurückschreiben; Zeilen mit `fallback: true` wieder leer als Rückfall schicken.
- `outreach-verify`, `verify-agent` → `get_lead_variables` mit `anchorWritten`, `closingWritten`, `fallback` und `notStored`: Eine Rückfall-Zeile zeigt den aktuellen Text von Variante A, ist kein fehlender Wert und kein Ablehnungsgrund.
- Ältere Server ohne Tags in `expectedOutput`: Tags werden nicht mitgeschickt, alles bleibt wie bisher.

### Bisher nur auf Zweigen: Close (MCP 4.8.0, PR #18)

Passt zu ListM8 MCP 4.8.0 (Close-Spiegel). Ältere Server kennen `get_close_status` und `set_close_sync` nicht.

*outreach* (Close)
- `outreach` → neuer Abschnitt „Close erklären“: Fragen zum Stand in Close beantwortet `get_close_status` (Verbindung, Leads je Status im Workspace, zuletzt fehlgeschlagene, optional der Schalter einer Kampagne); `set_close_sync` schaltet eine Kampagne an oder aus (`enabled`, optional `transfer_backlog=false`), nur auf Wunsch des Nutzers. Verbinden, Einrichten, Einstiegsstufe und Lead-Status je Stufe gibt es nur in der App, für alle Kampagnen. Leads mit `do_not_contact` kommen nie neu nach Close.
- `outreach-launch` → Zeile „ins CRM Close spiegeln“ in „Wer macht was“.
- `outreach-setup` → Close-Werkzeuge ab MCP 4.8.0.

### Bisher nur auf Zweigen: Power-ups (MCP 4.6.0, aus PR #16 ohne „Leads finden“)

*outreach* (Power-ups, ListM8-MCP 4.6.0, LISTM8-75). Alles Neue gilt erst ab Server-Version 4.6.0 (`ping`); ältere Server kennen die Tools nicht.
- `lead-agent`, `outreach-research` → Eingeschaltete Power-ups aus `get_lead_data.researchGeneration.powerUps` über `run_power_up`: `verify_email` prüft nach dem Lesen der Seiten alle belegten Kandidaten in einem Aufruf (Anbietergebühr ohne Marge, nur Adressen mit Herkunft), `find_person_email` sucht erst nach Impressum, Team- und Kontaktseite und nur für einen Entscheider, dessen persönliche Adresse auf keiner gelesenen Seite steht (Treffer zum Stückpreis, ohne Treffer die Anbietergebühr; höchstens drei Personen). Ein Treffer von `find_person_email` mit Urteil `valid` ist belegt und wird `bestEmail`, auch statt einer allgemeinen Importadresse. Eine nur auf einer Seite gelesene Adresse kennt der Server erst nach dem Speichern: erst `bestEmail` schreiben, dann prüfen. `invalid` und `catch_all_unconfirmed` werden nie `bestEmail`; bei `failed`, `unavailable`, `limit_reached` kein zweiter Aufruf mit derselben Eingabe. Im Server-Lauf prüft der Server am Ende jeder Recherche eine noch ungeprüfte Versandadresse selbst (kostenlos) und wählt bei unzustellbarem Postfach neu.
- `outreach-generate`, `outreach-verify`, `verify-agent` → `undeliverable_address` beim Speichern oder Freigeben: Das Postfach der Versandadresse existiert laut Prüfung nicht. Nicht wiederholen; eine andere Adresse desselben Betriebs mit `switch_primary_email` wählen (nur auf Wunsch des Nutzers) oder den Lead überspringen. Eine Versandadresse mit Urteil `invalid` in `emailVerdicts` ist ein Befund (`art=adresse`, ohne gültige Alternative `art=recht`).
- `outreach-abo-lauf`, `outreach-pipeline` → `list_power_ups` vor dem Lauf, Einschalten mit `set_power_up` nur mit Zustimmung; der Power-up-Block von `quote_lead_run` gehört in die Preisnennung, Treffer und Credits aus `get_lead_run_status.powerUps` in den Bericht. Neuer Grund `invalid_address` in `skipReasons` und `quote_lead_run.without_work`.
- `outreach-campaign` → Power-ups stehen nicht im Blueprint, sie werden nach dem Anlegen mit `set_power_up` geschaltet.

### Bisher nur auf Zweigen: Leads ohne E-Mail (MCP 4.0.0, PR #10)

Leads ohne E-Mail-Adresse (ListM8 MCP 4.0.0). Ein Lead braucht beim Import eine gültige E-Mail oder eine eigene Website; die Recherche sucht die Kontaktadresse dann selbst. Alles Neue gilt erst ab Server-Version 4.0.0 (`ping`); ältere Server behalten den alten Ablauf, jeder Lead braucht dort eine E-Mail.

*outreach*
- `outreach-import` → Prüft zuerst die Server-Version; nur sie entscheidet über den Kontrakt, nicht der Wortlaut einer Fehlermeldung. Ab 4.0.0 reicht E-Mail ODER eigene Website (Baukasten-Unterseiten wie `name.jimdosite.com` zählen, reine Profil- oder Plattform-Links nicht). Ungültige E-Mail mit brauchbarer Website wird ohne Adresse importiert. Teilimport statt Komplett-Ablehnung: `accepted`, `rejected_total`, `rejected_rows` mit Codes (`missing_contact`, `invalid_email`, `platform_only_website` usw.); `validation_failed` nur, wenn nichts importierbar ist; `limit_reached` ist dort ein Fehler für den ganzen Aufruf und nur im Job-Ergebnis ein Zeilencode. Bericht nennt Abgelehnte, Hinweise und Duplikate nach `matchedVia` (E-Mail oder Domain).
- `outreach-research`, `lead-agent` → Ein Lead ohne Adresse bekommt als erstes Ziel die eigene Kontaktadresse (Regeln aus `researchGeneration.contactEmail`): persönliche Adresse von Inhaber oder Geschäftsführung vor info@, nie geraten, nie Plattform-, Verzeichnis-, Agentur- oder Kammeradressen. Fund als `bestEmail` schreiben (der Server macht sie zur Identität; `address_conflict` nicht wiederholen). Kein Fund: Recherche mit Abschnitt „## Kontakt“ und den geprüften Seiten speichern, der Lead scheidet mit `no_contact_email` aus und bekommt keine Mail-Variablen. Antwortzeile mit `adresse=` bzw. `grund=keine-adresse`. Ein Lead mit `not_found` bekommt im Abo-Lauf trotzdem sein Qualifizierungsurteil, sonst bliebe er in der Warteschlange.
- `outreach-generate`, `outreach-verify`, `verify-agent` → `no_contact_email` beim Speichern oder Freigeben ist kein Fehler, nicht wiederholen. Versandadresse ist `sendingEmail`, sonst `email`; ein Lead ohne beide wird nie freigegeben.
- `outreach-pipeline`, `outreach-abo-lauf` → Bericht zählt „ohne Adresse“ aus den `skipReasons` des Laufs bzw. den Antwortzeilen der Agents.
- `outreach-lists`, `outreach-launch` → Leads ohne E-Mail: im Dedup-Index ist `e` leer (nur über `d` bekannt), `check_leads_exist` findet sie nur über die Domain (Abgleich nach ganzen Labels; `match_kind: website_identity` = derselbe Lead, `company_known` = Firma bekannt; ohne `match_kind` eigener Host-Vergleich), `mark_leads_contacted` erreicht sie nur über `lead_ids`; Export und Push nehmen nie Leads ohne Versandadresse mit.
- `outreach-setup` → nennt die Server-Version und was ab 4.0.0 gilt. `outreach-campaign` (Recherche-Referenz) → Hinweis, dass die Regeln zur Kontaktadresse vom Server kommen.
- Live-Ansicht → Import zeigt abgelehnte Zeilen („470 importiert · 3 abgelehnt“); ein Lead, dessen Recherche keine Adresse fand, verlässt im Abo-Lauf die Mail-Phase; Leads ohne E-Mail erscheinen mit ihrer Website bzw. Versandadresse; ein kombinierter Schreibaufruf (Urteil plus Recherche) zählt beide Phasen. 4 neue Tests.

*datenbeschaffung*
- `build_csv.py` → `--uebergabe kontakt` (E-Mail oder eigene Website, Standard für ListM8 ab 4.0.0) und `--uebergabe email` (alter Vertrag, `--require-email` bleibt als Alias); verworfene Zeilen mit Grund per `--verworfen` in eine eigene CSV; Hinweis `nur-plattform-url`; CSV als Eingabe, ein zweiter Durchlauf behält Inhaber, Zusatzspalten und frühere Hinweise. Neue Referenz `plattform-hosts.md` (Spiegel der Server-Liste: Profil-Plattformen, Marken mit Länderdomains, Baukästen).
- `dedup.py` → Index-Zeilen ohne Adresse zählen über ihre Domain; Zeilen ohne E-Mail auf bekanntem Host fallen als derselbe Lead weg; Domains nach ganzen Labels wie `check_leads_exist` (ohne `www.`, Umlaut-Domains als Punycode, keine Teilstring-Treffer; derselbe Lead nur bei exakt gleichem Host, Eltern-Domain nur Warnung); `--drop-known-domains-ohne-email`. 9 neue Tests.
- `datenbeschaffung`, `listen-qualitaet`, alle Wege, `impressum-enrichment`, `kontaktseiten-fallback`, `enrichment-waterfall`, `outscraper-bulk` → Die Kontaktlücke: vorab anreichern oder der ListM8-Recherche überlassen (Kosten- und Entscheidungstabelle in `datenumfang.md`); Anreicherung ist ab 4.0.0 optional. Bei ungültiger Adresse aus der Verifizierung bleibt die Zeile mit Website erhalten (Adresse raus, Hinweis `adresse-verworfen`).
- `listm8-mcp.md`, `csv-spalten.md`, `outreach-uebergabe.md`, `listen-und-icp.md`, `erfahrungswerte.md` → neuer Import-Vertrag, Antwortfelder, Dedup über die Website, Platzhalter für die Fundquote der Recherche.

### Bisher nur auf Zweigen: Mails im Review neu schreiben, Sperre je Lead (MCP 2.5.0, PR #9)

*outreach* (ListM8-MCP 2.5.0: E-Mails neu generieren, Sperre je Lead)
- `outreach-pipeline` → `start_lead_run` kennt `regenerate_emails` für Mails im Review (nur mit Stufe `email`, kostet erneut, nur mit Zustimmung); mit `select_by_filter` gilt dann `campaign_status=pending_review`. Während eines Laufs sperren die Variablen-Werkzeuge nur noch den einzelnen Lead.
- `outreach-verify`, `outreach-generate`, Lead-Agent → kennen den Code `email_generation_active` (Mail dieses Leads wird gerade generiert) und überspringen nur diesen Lead; Neugenerierung im Review über `regenerate_emails=true`.

## 2026-11-06 – outreach 0.5.9

Befunde aus dem Nachtest des Endstands (DS-172).

**outreach**
- `outreach-generate` → Den Anker `geschichte` ehrlich melden: ListM8 setzt dahinter die feste Reaktion „das hab ich richtig gern gelesen“ selbst ein, wenn das Intro mit einer anderen bekannten Reaktion endet (nicht bei Kampagnen, deren Intro-Prompt den Schluss selbst regelt), und nennt den Tausch in `server_adjusted`. Ein Intro von Person 2 ist mit keinem Intro von Person 1 wortgleich, gleich welche Variante.
- `verify-agent` → Die getauschte Geschichts-Reaktion und die vom Server gesetzte Sie-Begrüßung sind kein Befund.
- `outreach-copy`, `outreach-generate`, `verify-agent` → Der Betreff von B wird über `emailGeneration.subjectVariables` (Rolle `subject_variant`) erkannt, nicht über den Namen `betreff_b`; der Rückfall-Schlüssel ist `<name>__rueckfall`. Der Rückfall auf den Betreff von A ist in ListM8 keine gespeicherte Kopie: Er bleibt ohne Text und wird beim Versand eingesetzt, auch für Person 2; `get_lead_variables` zeigt ihn mit `fallback: true` (Stand develop, Xeno bccd25e0c).
- `outreach-copy`, `outreach-generate`, `outreach-verify` → Sie-Form: nie „Guten Tag Herr/Frau Nachname,“; mit belegter Anrede „Hallo Herr/Frau Nachname,“ ohne Titel und Vornamen, ohne belegte Anrede „Guten Tag Vorname Nachname,“ (G18). Beide Personen einer Firma grüßen in derselben Form.

## 2026-11-06 – outreach 0.5.8

Entscheidungen vom 06.11.2026 aus dem Credits-Test (DS-170): Betreff B beginnt mit dem Detail, Reaktion nach einem Geschichts-Anker.

**outreach**
- `outreach-copy`, `outreach-generate`, `verify-agent` → Ein echter Betreff B beginnt direkt mit dem Detail („Dachsanierung am Hansmeyerhof“, „Traufblechmontage bei Nitz“), nie mit „Frage zu/zum/zur …“ oder „question about …“; diese Form hat allein der Rückfall „Frage zu <Kurzname>“. ListM8 zählt einen Betreff in dieser Form immer als Rückfall (E53). Beispiele „Frage zu den Samstagskursen“ und „kurze Frage zum Neubau Freising“ ersetzt.
- `check_copy.py` → Hinweis, wenn Betreff B wie der Rückfall beginnt.
- `outreach-copy`, `lead-agent`, `verify-agent` → Hinter Firmengeschichte, Gründung oder Alter heißt die Reaktion immer „das hab ich richtig gern gelesen“ („That was really nice to read.“), nicht „das fand ich richtig sympathisch“ (E54).
- Nach dem Review: Die Form „Frage zu …“ zählt in ListM8 nur in Kampagnen mit dem neuen Betreff-Prompt (Regel ANFANG/START) als Rückfall, ältere Kampagnen behalten ihren Prompt; ein nackter Standard-Betreff zählt immer als Rückfall. `check_copy.py` erkennt dieselben Formen wie ListM8 („Fragen zu“, „eine/kleine/kurze Frage zu“, „Frage wegen/an“, „questions about“, „a quick question about“, nie „Fragebogen“, „Rückfrage“, „questionnaire“).
- `outreach-generate`, `verify-agent` → Die feste Geschichts-Reaktion darf in zwei Intro-Varianten gleich stehen; derselbe Satz in vielen Mails ist dort kein systematischer Befund. Rückfall von Betreff B ohne Kurznamen ist der Betreff von Variante A.
- `outreach-copy`, `lead-agent`, `verify-agent` → „hängen geblieben“ (seit 31.10.2026 verboten) aus allen Reaktionslisten und Beispielen entfernt, steht in den Verbotslisten; `verify-agent` wertet es als Verstoß.

## 2026-11-06 – outreach 0.5.7

Entscheidungen vom 06.11.2026 (DS-167): Wort für die Sache für jede Kampagne, Träger der Förderung.

**outreach**
- `outreach-copy` → Wort für die Sache auch ohne Schwerpunkte: Jede Kampagne hat in ListM8 ein eigenes Wort (Angebots-Seite, vom Assistenten vorgeschlagen). Es steht nur in der Schlussfrage von Mail 3, Mail 1 behält „es“ bzw. „das“; ohne Wort nimmt Mail 3 die Frage aus Mail 1 wörtlich.
- `outreach-copy` → Karte D: Nennt der Nutzer Träger oder Programm der Förderung, steht er statt „der Staat“ („Wusstest du, dass das Land Baden-Württemberg aktuell bis zu …“).
- `outreach-copy` → Das Wort für die Sache der Kampagne gilt in Mail 3, solange dort nicht das Wort des Schwerpunkts steht (`{{ai.offer_noun}}`), auch bei aktiven Schwerpunkten; ListM8 speichert es ohne Satzzeichen und Anführungszeichen, mit kleinem Artikel. Der Träger der Förderung steht mit Artikel („das Land Baden-Württemberg“).
- Person 2 bekommt in ListM8 ein eigenes Intro mit Detail zur Firma, kein Kollegen-Intro mehr; die Regeln kommen aus `get_lead_data` (ZWEITE PERSON), der Anker `kollege` wird abgelehnt.

## 2026-11-06 – outreach 0.5.6

Nacharbeit aus dem Gesamttest, Lauf 5 (DS-166): Schwerpunkte in den Folgemails, Schlussfrage von Mail 3, Betreff B.

**outreach**
- `outreach-copy` → Mail 2 bis 4 nennen mit Schwerpunkten nie einen Schwerpunkt beim Namen; ListM8 streicht einen Satz mit Schwerpunkt-Label. Mail 3 endet immer mit der Frage aus Mail 1, eine eigene Schlussfrage weicht ihr.
- `outreach-copy` → Zweiter Satz und Routing folgen dem gewählten Schwerpunkt, nie dem Haupt-Offer, wenn ein anderer gewählt ist; Pilot-Satz am besten 15 bis 20 Wörter; Prüffragen am besten nach einer Sache mit fester Recherche-Zeile.
- `outreach-copy`, `verify-agent`, `check_copy.py` → Betreff B unter 3 Wörtern ist ein Verstoß, ListM8 setzt den Rückfall.

## 2026-11-06 – outreach 0.5.5

Nacharbeit aus Testlauf 4 (DS-165): Betreff B, Kleinschreibung nach der Anrede, Beleg wörtlich.

**outreach**
- `outreach-copy` → Betreff B: auch kein wertendes Wort zum Detail („Pragmatische Lösungen von Artd“), nur der Gegenstand des Intros ohne Zusatz; Rückfall „Frage zu {{Firma}}“ mit dem Kurznamen aus `firma`, „kurze Frage“ nur ohne sicheren Kurznamen. `save_lead_variables` ersetzt einen gebrochenen oder nackten Standard-Betreff entsprechend.
- `outreach-copy` → Mail 2 bis 4: nach „Hallo …,“ klein weiter, auch in der Sie-Form („da ich bisher nichts gehört habe“); ListM8 setzt das erste Funktionswort selbst klein.
- `outreach-copy` → Mail 3: Beleg wörtlich wie angegeben, kein „bis zu“, das nicht in der Angabe steht (Förderquoten der Karte D bleiben „bis zu“).
- `verify-agent` → Die Marke `gleicher_gegenstand` gilt vorerst nicht als Befund (wie in der Review von ListM8 ausgeblendet, bis die Regel geschärft ist).

## 2026-11-06 – outreach 0.5.4, fulfillment 0.1.4

Stand der Copy-Nacharbeit (Paket 2 und 3) auf Paket 1: zweiter Angebotssatz je Lead für A, B und C, Betreff-Test in Variante B, weitere Intros mit freiem Anker, Schwerpunkt je Lead.

**outreach**
- `outreach-copy` → Karte B: Rahmensatz je Lead, der den Pilot an diesem Lead festmacht (was er konkret bekäme, bezogen auf seine Recherche, und was er dafür gibt), höchstens 25 Wörter; das Detail des gewählten Schwerpunkts ist Grundlage des zweiten Satzes.
- `outreach-copy` → Karte C: Der Feinheiten-Satz kommt je Lead von der KI über `{{ai.angebot_ausfuehrung}}` wie bei A und B; er beginnt wörtlich mit „Ich bin gerade noch an den letzten Feinheiten dran, vor allem“. Ältere Kampagnen behalten den festen Satz im Body.
- `outreach-copy` → Betreff-Test: Variante B von Mail 1 ist Variante A mit dem persönlichen Betreff `{{ai.betreff_b}}` je Lead (Regeln, Rückfall „Frage zu {{Firma}}“ bzw. „kurze Frage“); der Intro-Test läuft als Variante C. `check_copy.py` zeigt „Betreff B: …“ und zählt den Kurznamen der Firma als ein Wort (`--firma` oder Zeile „Kurzname: …“); ein Betreff, der eine harte Regel bricht, wird zum Betreff von Variante A.
- `outreach-copy` → Schwerpunkte: je Lead der, der nach Prüfung und Recherche am besten passt, Rang 1 nur ohne klar besseren; Prüffragen nur nach Sichtbarem auf der Website.
- `outreach-generate`, `verify-agent` → weitere Intro-Varianten nehmen den nächsten freien Eintrag aus „Stärkste Anker“; Marken `rueckfall_trotz_anker` und `gleicher_gegenstand` als weiche Befunde.
- `outreach-campaign`, `outreach-verify`, `beispiel-blueprint.md` → zweiter Satz bei A, B und C, Schlussfragen und Wortzahlen nach dem zusammengeführten Stand.

**fulfillment**
- `fulfillment`, `lead-kontext.md` → Das On-Top-Detail der Karte C steht seit 05.11.2026 je Lead in `angebot_ausfuehrung` (`get_lead_variables`), bei älteren Kampagnen fest im Body.

## 2026-11-05 – outreach 0.5.3

Stand der Copy-Nacharbeit (Paket 1): Mail 3 und die Schlussfragen je Karte folgen der App.

**outreach**
- `outreach-copy` → Mail 3 endet mit genau einer Frage, der Schlussfrage aus Mail 1 (mit dem Wort für die Sache, wo die Karte eins hat); die Beispiele für Step 3 enden nicht mehr mit „melde dich gerne“.
- `outreach-copy` → Schlussfragen je Karte wie in der App, mit Sie-Form: A „Wäre es in Ordnung, wenn ich das auch für dich erstelle? …“, B „Wärst du grundsätzlich offen dafür?“, C unverändert, D „Wäre es in Ordnung, wenn ich dir kurz aufschreibe, welches Programm für dich infrage kommt? …“, E „Wäre das grundsätzlich interessant?“.
- `outreach-copy` → Betreff von Step 1 bei jeder Karte „kurze Frage“; die Karten-Betreffs („Meeting …“, „Anfrage für …“, „Deine Förderung“, „Partnerschaft …?“) entfallen. Nur Step 1 trägt einen Betreff.
- `references/copy-lehre.md` → Aufbau von Step 3 wie in der App: Beleg als erster Absatz, höchstens ein kurzer eigener Satz, Schlussfrage aus Mail 1 als letzter Absatz.
- `beispiel-blueprint.md` → Step 3 mit einem Beleg direkt nach der Anrede und der Schlussfrage aus Mail 1; Varianten A und B mit ihren Schlussfragen.

## 2026-11-05 – outreach 0.5.2, fulfillment 0.1.3

Führt zwei getrennt gewachsene Stände zusammen: die Linie 0.5.x auf GitHub (Workspaces, Export, Kampagnensprache, Start-Satz aus der App mit `{{accountSignature}}`) und die lokale Linie 0.4.2 bis 0.4.8 (Copy-Kern, Chance-Winkel, Abmeldezeile, Import, Verbindung `dealsupply`, Versand-Setup, zweiter Satz zum Angebot, Schlussfrage ohne „Link“). Beide Einträge unten bleiben gültig; die Versionsnummern 0.4.x und fulfillment 0.1.1/0.1.2 der lokalen Linie wurden nie veröffentlicht.

**outreach**
- `outreach-copy` → Signatur aus dem Konto (`{{accountSignature}}`) und feste Abmeldezeile stehen nebeneinander; die Abmeldezeile folgt unter `{{accountSignature}}`.
- `outreach-campaign` → Setup-Check prüft `campaign.language`, `salutation` nur bei `de` und `angebot_ausfuehrung` bei Karte A und B.
- `outreach-verify` → Copy-Prüfung mit zweitem Satz je Karte, Schlusssatz ohne „Link“ und den Regeln für englische Kampagnen.
- `verify-agent` → liest `angleWritten` und die Kampagnensprache.
- `beispiel-blueprint.md` → zweiter Satz, Schlusssatz und Sprache in der Übersicht.
- `outreach-launch` → Sperren gelten im ganzen Workspace (Regel 5 nach der neuen Tracking-Regel).

**fulfillment**
- `lead-kontext.md` → Antworter mit `opportunity` und `replied`, Suche außerhalb des Standard-Workspaces mit `workspace`.

## 2026-11-05 – outreach 0.4.8

**outreach**
- `outreach-copy` → Mail 1 bekommt nach dem Angebotssatz immer einen zweiten Satz zum Angebot, passend zur Karte: bei C der Feinheiten-Satz (Fortschritt, „Ich bin gerade noch an den letzten Feinheiten dran, vor allem …“), bei A ein Inhaltssatz (was für diesen Lead konkret drin wäre, im Konjunktiv, nie als erledigte Arbeit), bei B ein Rahmensatz (was der Empfänger im Pilot bekommt und was er dafür gibt), bei D und E keiner. Ersetzt „Feinheiten-Satz Pflicht bei A und C, optional bei B“. Bei A und B schreibt die KI den Satz je Lead über die neue Variable `{{ai.angebot_ausfuehrung}}` (eigener Absatz direkt nach dem Angebotssatz); Pflichtinhalt des Prompts, Selbstprüfung und Prüfliste nachgezogen, Beispiele für A und B neu.
- `outreach-copy` → Schlusssatz ohne „Link“: Standard „Wäre es in Ordnung, wenn ich es dir morgen zusende? Völlig unverbindlich natürlich.“ (Sie-Form „… wenn ich es Ihnen morgen zusende? …“), mit Wort für die Sache „… wenn ich dir morgen den Entwurf zusende? …“. Das „morgen“ steht damit im Schlusssatz, der Halbsatz „und werde morgen mit … fertig“ im Feinheiten-Satz entfällt.
- `beispiel-blueprint.md` → Variante für Karte A und B mit Step-1-Body und ausformuliertem `angebot_ausfuehrung`-Prompt je Karte.
- `outreach-campaign` → `angebot_ausfuehrung` bei Karte A und B anlegen; `outreach-verify` prüft den zweiten Satz je Karte und den Schlusssatz ohne „Link“.
- Copy-Kern (`skills/outreach-copy/kern/`) → dieselben Regeln, Beispiele für Karte A und B.

## 2026-11-01 – outreach 0.5.1

Passt zu ListM8 v4.18 mit dem Weg „Mit deiner KI“ (LISTM8-86, MCP 4.7.0, `list_campaigns` mit `setup_state`/`setup_path`). Ältere Server ohne diese Felder: Der Ablauf erkennt die leere Kampagne an fehlenden Schritten und Variablen.

**outreach**
- `outreach-campaign` → neuer Ablauf „Genannte leere Kampagne füllen“: Der Start-Satz aus der App („Richte mit outreach die Kampagne #123 ein.“, auch mit Workspace oder englisch) füllt genau diese Kampagne per `edit_campaign`, nie per `create_campaign`. Prüft vorher mit `export_campaign_blueprint` und `list_campaigns`, ob sie leer ist und im genannten Workspace liegt; nicht leer oder im Assistenten angefangen heißt nachfragen. Mails und Team in einem Aufruf, danach Prüfen und Freigeben in der App; Lead-Läufe warten bis zur Freigabe.
- Signatur aus dem Konto auf diesem Weg: keine Frage nach Name, Rolle und Firma, jede Mail endet mit der Grußformel und `{{accountSignature}}` (`outreach-campaign`, `outreach-copy`, `copy-lehre.md`).
- `outreach`, `outreach-setup` → leiten den Start-Satz an diesen Ablauf weiter.
- `outreach-launch` → Checkliste: Bei `{{accountSignature}}` braucht jedes Versandpostfach in Instantly eine schlanke Signatur.

## 2026-11-01 – outreach 0.5.0, datenbeschaffung 0.4.2, fulfillment 0.1.1

Passt zu ListM8 v4.18.0 (MCP 4.7.0). Fasst die bisher getrennten Stände Workspaces (#11), Export (#14) und Kampagnensprache (#15) in einer Version zusammen.

### Workspaces (MCP über alle Workspaces einer Person)

**outreach** (ListM8 #95, neues Tool `list_workspaces`)
- `outreach` → neuer Abschnitt „Workspace-Regel“, auf den alle Outreach-Skills verweisen: Workspace kennen (`list_workspaces`, bei mehreren fragen), `workspace=<uuid>` nur bei Aufrufen ohne Objekt-ID (`list_campaigns`, `search_leads`, `list_lists`, `list_lead_runs`, `export_leads`, `check_leads_exist`, `import_leads`, `create_campaign`, `create_list`, `get_credit_balance`, `mark_leads_contacted` mit E-Mails), nie bei `campaign_id`, `lead_id(s)`, `list_id`, `lead_run_id`, `job_id`; vor jedem Schreiben oder Lauf den Workspace nennen; `workspace` in den Antworten lesen; Betrachter (`viewer`) nur lesend; Fehlercodes `workspace_not_found`, `workspace_mismatch`, `workspace_read_only`.
- `outreach-setup` → neuer Schritt 2b: `list_workspaces` nach der Verbindungsprüfung. Ein Workspace wird nur genannt, bei mehreren fragt der Skill, in welchem gearbeitet wird; Betrachter erfahren, dass dort nur Lesen geht; offene Einladungen werden nur genannt.
- `outreach-campaign`, `outreach-generate`, `outreach-import`, `outreach-launch`, `outreach-lists`, `outreach-pipeline`, `outreach-qualify`, `outreach-research`, `outreach-verify` → Verweis auf die Workspace-Regel. Dazu: `create_campaign` im gewählten Workspace, Import und Dubletten-Abgleich im selben Workspace, Liste und Kampagne nur aus einem Workspace, `list_campaigns` nimmt optional `workspace`, Sperren per `mark_leads_contacted(lead_ids=…)` statt E-Mail-Liste, Sperren gelten im ganzen Workspace.
- `outreach-abo-lauf`, `lead-agent`, `verify-agent` → Aufrufe mit `campaign_id`/`lead_id` laufen im Workspace der Kampagne, nie `workspace` mitgeben; `workspace_read_only` beendet die Arbeit am Lead.
- Live-Ansicht → Das Band fragt `list_lead_runs` im Workspace, den die Antworten eines Laufs nennen; Läufe ohne Workspace-Angabe wie bisher. Zwei Tests.
- Ältere Server ohne `list_workspaces`: Die Skills fallen still auf den Standard-Workspace zurück und geben `workspace` nie mit.
- `outreach-setup` → nach dem Wechsel in einen anderen Workspace Guthaben und Plätze mit `get_credit_balance(workspace=<uuid>)` neu lesen; Credits gehören zum Workspace.

**datenbeschaffung**
- `listm8-mcp.md` → Abschnitt „Workspace“: Abgleich, Liste und Import immer im selben, gewählten Workspace; ein Bestandsindex aus einem anderen Workspace zählt nicht. Signaturen mit `workspace` und `list_workspaces`.
- `outreach-uebergabe.md`, `setup.md`, `listen-qualitaet`, `datenbeschaffung` → Index, Prüfung, Liste und Import im selben Workspace; Kampagne und Liste aus demselben Workspace.
- `datenbeschaffung-setup` → nennt den Workspace bei der Prüfung der Outreach-Verbindung, fragt bei mehreren, in welchen importiert wird.

**fulfillment**
- `fulfillment`, `fulfillment-setup`, `lead-kontext.md`, `demo-link.md` → bei mehreren Workspaces nach dem Workspace der Kampagne fragen, `list_campaigns` und `search_leads` dort aufrufen; der Demo-Link (`bulk_set_lead_attributes` mit `lead_ids`) braucht keine Angabe und scheitert für Betrachter mit `workspace_read_only`.

### Export (MCP 4.4.0)

Passt zu ListM8 MCP 4.4.0 (Kampagnen-Export als Datei). Ältere Server kennen `export_campaign_leads` nicht; dann verweist der Skill auf den Export in der App.

**outreach**
- Neu `outreach-export` → Leads einer Kampagne als Excel oder CSV, wie der Export-Dialog der App: Zweck (`sending`, `overview`, `crm`), Umfang, erst `dry_run` mit Zahlen und Ausschlussgründen, dann Datei im Hintergrund, `get_lead_export` bis `ready`, Download per `curl` oder Link (24 Stunden, ohne Anmeldung). Markieren als exportiert nur auf Wunsch, beim ersten Download.
- `outreach` → leitet „als Excel/CSV exportieren“ an `outreach-export`.
- `outreach-lists` → Kampagnen-Export verweist auf `outreach-export`; `export_leads` bleibt für Bestand, Listen und Abgleichsindex.
- `outreach-launch` → Übergabe ohne Instantly-Integration per `outreach-export` (Zweck `sending`, noch nicht exportierte Freigaben, markieren).

### Kampagnensprache (MCP 4.7.0)

Passt zu ListM8 MCP 4.7.0 (Kampagnensprache). Ältere Server kennen `campaign.language` nicht; dann ist jede Kampagne deutsch und alles bleibt wie bisher.

**outreach** (Kampagnensprache `de`/`en`)
- `outreach-campaign` → Sprache im Briefing erfragen (Vorschlag Deutsch) und als `campaign.language` setzen (`de` Standard, `en`). Fehlt das Feld, nimmt `create_campaign` Deutsch (außer `emailLanguage` nennt eindeutig Englisch), `edit_campaign` behält die bisherige Sprache. Setup-Check und Bestätigung nennen die Sprache.
- `outreach-copy` → neuer Abschnitt „Kampagnensprache“: Die Copy-Regeln gelten für deutsche Kampagnen. Englische haben eigene Regeln (Anrede `Hi {first name},`, ohne Person `Hi there,`, kein du/Sie, Gruß `Best,`, Betreff klein mit 2–5 Wörtern wie `quick question`/`quick update`, Opener beginnt groß, Reaktion als eigener Satz oder „which“-Nebensatz, kein „free“, keine Floskel-Einstiege, Mail 1 höchstens 100 Wörter, P.S.-Abmeldezeile in Mail 1 und 3, Anführungszeichen “…”, natürliches US-Englisch, nicht übersetzen); maßgeblich sind die Server-Regeln aus `get_lead_data`. Die Regeln sind geprüft; eine ausführliche englische Copy-Lehre (Beispiele, Offer-Karten A–E) kann später folgen. `beispiel-blueprint` trägt `language: "de"`, `copy-lehre` und `marketing-offer` verweisen auf den Abschnitt.
- `outreach-generate`, `lead-agent` → Mail-Variablen in der Sprache aus `emailGeneration.language`; bei `en` gelten `salutationRule` und `systemPrompt`, die deutschen Prüfpunkte (Umlaute, „…“, du/Sie, deutsche Einstiege und Reaktionen) entfallen. `save_lead_variables` prüft das offene „ nur in deutschen Kampagnen.
- `outreach-qualify`, `lead-agent` → `qualificationSummary` in der Sprache aus `qualificationGeneration.writeBack.summaryLanguage`.
- `outreach-research` → Der Recherchebericht bleibt deutsch, auch in englischen Kampagnen.
- `outreach-verify`, `verify-agent` → Sprache der Kampagne prüfen; bei `en` sind `systemPrompt` und `salutationRule` die Grundlage, die deutschen Prüfpunkte entfallen.
- `outreach-setup` → englische Kampagnen ab MCP 4.7.0.

**fulfillment**
- `lead-kontext`, `demo-link` → Die Antwort an den Lead in der Sprache der Kampagne (`campaign.language`), in englischen Kampagnen mit `Hi Vorname,` und `Best,`.

## 2026-11-01 – outreach 0.4.7

**outreach**
- `outreach-launch` → Versand-Setup auf DealSupplys Stand: Domains beim Domain-Anbieter kaufen (Endungen wie .de, .at, .com, .info, .org; Zapmail selbst verkauft kein .de) und in Zapmail über „Connect Existing Domains“ verbinden, bei Cloudflare über die Verbindung des Cloudflare-Kontos statt Nameservern; Namen nah an der Hauptdomain. Postfächer bei Google oder Microsoft (beides in Zapmail), eine echte Person in Schreibweisen, Profilbild. Warm-up mit Instantlys Voreinstellungen, Start erst bei Health Score über 90 %, am besten 98 bis 100 %. Daily campaign limit 30 und „Campaign slow ramp“ am Postfach statt Wochenplan 100, 200, 300; die Kampagne bekommt gleich Postfächer mal 30. Sendefenster Mo bis Fr 09:00 bis 17:00 wie in der App. Open- und Link-Tracking standardmäßig aus, nur für sofortiges Anrufen nach dem Öffnen an.
- `outreach-copy` → Tracking-Absatz auf dieselbe Regel gebracht.

## 2026-11-01 – fulfillment 0.1.2

**fulfillment**
- `fulfillment` (Modus B) und `lead-kontext.md` → Antworter in zwei Abrufen: erst `contact_status="opportunity"` (interessierte Antwort, auch aus dem Instantly-Abgleich), dann `"replied"`. Bisher fand der Skill nur `replied` und bot interessierte Leads nie an. Der Filter nimmt genau einen Wert, deshalb zwei Aufrufe.

## 2026-11-01 – outreach 0.4.6, fulfillment 0.1.1

**outreach**
- Die mitgelieferte MCP-Verbindung heißt jetzt `dealsupply` und zeigt auf `https://app.dealsupply.ai/_mcp/v1` (vorher `akquise`, `outreach.akquise.de`). Wer das Plugin bisher über die Verbindung `akquise` genutzt hat, meldet sich einmal neu an; eine von Hand angelegte DealSupply-Verbindung kann danach weg.
- Live-Ansicht in Claude Code: Standard-Server `dealsupply`, Links ohne eigene Adresse vom Server führen auf `app.dealsupply.ai`.
- `outreach-copy` → keine Verweise mehr auf fremde Regelwerke anderer Marken; die Regeln selbst bleiben gleich.
- `outreach-setup` → Anmeldeweg für DealSupply-Kunden mit den heutigen Menünamen der Claude App („Connectors“ → „Connect“); ChatGPT im Browser als eigene Umgebung (nur Verbindung, keine Skills).

**fulfillment**
- `demo-akquise-kampagne` heißt jetzt `demo-kampagne` (Aufruf `/demo-kampagne`, in Claude Code `/fulfillment:demo-kampagne`); Inhalt unverändert. `fulfillment`, `fulfillment-setup` und die Referenzen nennen den neuen Namen.

## 2026-11-01 – outreach 0.4.5

**outreach**
- `outreach-import` → auf den Stand des Import-Werkzeugs gebracht: Leads brauchen eine Mail **oder** eine eigene Website, Leads ohne Mail werden normal recherchiert; ungültige Zeilen meldet der Server einzeln in `rejected_rows`, statt den ganzen Aufruf abzuweisen; Person der Zeile über `firstName`, `lastName`, `academicTitle`, `salutation` oder `fullName`; Platzprüfung und Report zählen neue Leads statt neuer Mail-Adressen.

## 2026-11-01 – outreach 0.4.4

**outreach**
- `outreach-import` → Google-Maps-Listen: die Place ID immer als `place_id` mitgeben. Der Skill erkennt sie an Spaltennamen, am Wertformat (`ChIJ…`) und in Maps-Links, trennt sie von `cid` und `google_id` und fragt nach, wenn sie in einer Maps-Liste fehlt. Dazu die Liste der Google-Maps-Schlüssel, die der Import ohne `attribute_mappings` behält.

## 2026-10-27 – outreach 0.4.2

Fasst die Arbeitsstände 0.3.43 bis 0.3.45 auf der Linie 0.4.x zusammen.

**outreach**
- `outreach-copy` → software-freier Copy-Kern unter `skills/outreach-copy/kern/` (Copy-Lehre, Offer-Lehre, Beispiele, Prüfskript). Er ist die Quelle für den Heartbeat-Skill `cold-mail-copy`; `scripts/export-copy-kern.sh` überträgt ihn, `--check` meldet Abweichungen.
- `outreach-copy`, `lead-agent`, `verify-agent` → Chance-Winkel für KI-Variablen in Instantly-Varianten (A/B-Test der Intros: Lob gegen Chance, ohne Beleg Rückfall auf Lob).
- `outreach-copy`, `verify-agent`, Copy-Kern → feste, menschliche Abmeldezeile unter der Signatur („Falls das gerade kein Thema für dich ist, gib mir kurz Bescheid, dann melde ich mich nicht mehr.“). „STOPP“, „Abmelden“, „unsubscribe“ und ähnliche Opt-out-Fachsprache sind verboten; der technische Abmeldeweg im Versandtool bleibt.

## 2026-10-27 – Umzug nach DealSupply (ohne neue Plugin-Version)

**outreach**, **datenbeschaffung**, **fulfillment**
- Das Repo zieht von `RankM8/outreach-plugins` nach `DealSupply/outreach-plugins`. README, Manifeste (`repository`, `author`, `developerName`), Marketplace-Owner und die Update-Skills nennen die neue Adresse. Der Marketplace heißt weiter `outreach-plugins`, die Befehle zum Aktualisieren bleiben gleich; GitHub leitet die alte Adresse weiter. Das SEO-Werkzeug RankM8 in `fulfillment` bleibt unverändert.

## 2026-10-26 – outreach 0.4.1, datenbeschaffung 0.4.1

Passt zu ListM8 MCP 4.3.0 (Richtpreis mit Abrechnung nach Aufwand). Ältere Server kennen `charging` nicht; dann gilt der feste Preis wie bisher.

**outreach** (Richtpreise)
- `outreach-pipeline` → das Angebot nennt in `charging` die Abrechnungsart: `fixed` bucht den Preis genau, `guide` ist ein Richtpreis (jede Stufe bucht ihren Aufwand, mindestens den Richtpreis, höchstens das Doppelte). Bei `guide` alle Preise als ca.-Angabe nennen; `estimated_credits` ist die Summe zu diesen Preisen (Untergrenze), `max_credits` die echte Obergrenze (das Doppelte). Den Teil über dem Richtpreis bucht der Server nur bis zum freien Guthaben und zum Lauf-Budget. `effort_not_priced` gibt es nur noch bei Festpreisen. Abbruch und Statusbericht: bei Richtpreisen kann `spent_credits` über Preis mal Leads liegen, höchstens beim Doppelten und nie über `budget_credits`.
- `outreach-research`, `outreach-qualify`, `outreach-generate`, `outreach-launch` → „Credits je Lead“ statt „Credits zum festen Preis je Lead“.

**datenbeschaffung**
- `listm8-mcp.md` → „Credits je Lead“ statt „Credits zum festen Preis“.

## 2026-10-26 – outreach 0.3.42

**outreach**
- `outreach-launch` (`technisches-setup`) → Zapmail-Preis korrigiert: Der Starter-Plan kostet 39 USD im Monat für 10 Postfächer (rund 3,90 USD je Postfach, jedes weitere 3,50 USD), nicht 3,90 USD für alle zehn. Geprüft auf zapmail.ai am 26.10.2026. Die Gesamtkosten des Setups steigen dadurch auf rund 125 EUR im Monat (Hypergrowth) bzw. rund 80 EUR (Growth).

## 2026-10-23 – outreach 0.3.41

**outreach** (gleichauf mit dem ListM8-Server)
- `outreach-research`, `lead-agent` → Quelle im Bericht ist die Seite oder Plattform (URL, Impressum, Google-Profil, Import), nie ein Arbeitsschritt wie „Vorqualifizierung“ oder „Recherche“. Grund: Im Gegencheck vom 23.10. nannte ein Modell in 10 von 15 Berichten „Vorqualifizierung“ als Quelle.

## 2026-10-23 – outreach 0.3.40

**outreach** (gleichauf mit dem ListM8-Server: Reaktion als Richtung, Mittelweg)
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent` → Die fünf erprobten Reaktionen sind Richtung und Tonlage, keine Pflicht. Der Server schlägt je Lead eine vor; passt eine eigene kurze Reaktion besser zum Detail, wird sie im selben Ton formuliert (etwa „da musste ich direkt schmunzeln“ bei einer historischen Kegelbahn), höchstens etwa sechs Wörter, keine Floskel. Passt der Vorschlag nicht, eine eigene statt einer festen Ausweichform. Nie derselbe Satz in allen Mails.
- `verify-agent` → Eine eigene, passende Reaktion ist kein Befund; Gutachten-Ton, Übertreibung und Floskeln bleiben Befunde, eine deutlich zu lange freie Reaktion ist ein Hinweis.

## 2026-10-23 – outreach 0.3.39

**outreach** (gleichauf mit dem ListM8-Server: Reaktionsliste nach Antwortdaten)
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent`, `verify-agent` → Die Reaktion im Intro-Schluss nutzt die fünf Formen mit den besten Antwortquoten im Prod-Dump vom 23.10.2026 (725 kontaktierte Intros): „das fand ich richtig schön“ (13,0 %), „das ist mir direkt hängen geblieben“ (9,6 %), „das hat mir gut gefallen“ (8,9 %), „das fand ich richtig sympathisch“ (8,2 %), „das hat mich angesprochen“ (6,1 %). „schöne Idee“ und „schöner Ansatz“ sind raus, ebenso die ungetesteten Formen. „richtig“ in einer Reaktion ist erlaubt, Übertreibung und Floskeln nicht.
- `verify-agent` → Hinweis bei übertriebener Reaktion oder „sympathisch“/„schön“ hinter einer Bewertungszahl, nicht mehr bei „richtig“.

## 2026-10-23 – outreach 0.3.38

**outreach** (gleichauf mit dem ListM8-Server: Reaktion vor Würdigung)
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent`, `verify-agent`, `outreach-generate`, `outreach-verify` → Neue Rangfolge im Intro-Schluss: 1) kein Schluss, wenn das Detail selbst ein Lob ist (Kundenstimme, Auszeichnung, Bewertungslob) oder der feste Folgesatz lobt; 2) sonst eine kurze, schlichte Reaktion in der Vergangenheit am Detail („das ist mir direkt aufgefallen“, „das fand ich direkt spannend“), je Lead wechselnd; 3) eine Würdigung nur ausnahmsweise mit etwas Neuem und Konkretem, nie im Gutachten-Ton und nie als „das zeigt, wie …“. Grund: In den Blindtests vom 23.10. geriet die Würdigung in 18 von 77 Mails zum Gutachten oder wiederholte das Detail, Reaktionen wurden kaum bemängelt.
- `verify-agent` → Ein fehlender Schluss ist kein Befund mehr; Folgerung im Gutachten-Ton ist einer, eine gesteigerte Reaktion ein Hinweis. Derselbe Reaktionssatz in fast allen Mails einer Kampagne ist ein systematischer Befund.
- `copy-lehre` → Beispiele ohne Schluss oder mit Reaktion, Würdigung und Superlativ nur als Ausnahme, Gegenbeispiel mit dem Herrenstudio.

## 2026-10-23 – outreach 0.3.37

**outreach** (gleichauf mit dem ListM8-Server: Kern-Passung vor dem offenen Vorfilter)
- `lead-agent` → Ein Kerngeschäft außerhalb des Zielkunden ist `not_qualified`, auch ohne Disqualifier der Liste; eine einzelne Zusatzleistung oder thematische Nähe ist keine Überschneidung.
- `outreach-campaign` (Referenz Qualifizierung) → Der „Passt, wenn …"-Satz nennt ein Merkmal der Zielbranche, nie eines, das jede Nachbarbranche erfüllt; „Ablehnung nur mit konkret benanntem Disqualifier" schützt nur Grenzfälle der Zielbranche. Grund: Im Blindtest vom 23.10. gingen 18 von 77 Mails an unpassende Leads (Massagepraxen, Hotels, Tantra-Massage, proktologische Praxis).

## 2026-10-23 – outreach 0.3.36

**outreach** (gleichauf mit dem ListM8-Server: Recherche-Bericht in Kundensprache)
- `outreach-research`, `lead-agent` → Der Bericht enthält nur Ergebnisse über die Firma in Alltagssprache. Regeln aus `anchorRules`, `campaignFrame` und `researchTier` stehen weder mit Namen noch mit Inhalt darin: keine Schwellen, keine Abwägung, ob ein Anker trägt, keine Abhakliste der Ausschlussgründe (stattdessen die Tatsache über den Betrieb), kein Seitenbudget, keine Recherche-Stufe, keine Herkunft „aus der Vorqualifizierung“, kein Prüfstatus von Adressen, keine Suchvorlagen. Grund: Im Blindtest mit fünf Modellen stand Arbeitssprache in 49 von 80 Berichten.

## 2026-10-23 – outreach 0.3.35

**outreach** (gleichauf mit dem ListM8-Server, Beispiele folgen den eigenen Schluss-Regeln)
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent`, `verify-agent` → Seltenheit als eigene Erfahrung („so eine Nachsorge ist mir noch nicht begegnet“), nie im allgemeinen „man“; Anerkennung nur mit Inhalt („da steckt richtig viel Handarbeit drin“) statt „das spricht für eure Arbeit“; ein Schluss, der ausmalt, was Kunden dank des Details tun können oder sich sparen, ist in jeder Satzform Mechanik-Nutzen. Beispiele entsprechend ersetzt (Badumbau, Krone To Go).
- `outreach-copy` → Der Schluss hängt mit Komma am Detail, ein zweiter Satz nur, wenn er als eigener Satz besser klingt.
- `outreach-research`, `lead-agent` → Was einen Anker abhebt, steht im Bericht am Detail, nicht als „ungewöhnlich“ oder Branchenurteil.

## 2026-10-23 – outreach 0.3.34

**outreach** (gleichauf mit dem ListM8-Server, Blindvergleich vom 23.10.2026)
- `outreach-research`, `lead-agent` → Recherche-Bericht in Alltagssprache: keine Arbeitsbegriffe aus den Anker-Regeln (MINDESTSTÄRKE, Bedingung (a) bis (d), Austauschtest, Sperrliste, Ersatzsatz, PFLICHT-WEBSUCHE) und keine Feldnamen, denn der Bericht erscheint für Kunden in der Lead-Ansicht. Superlative und Vergleiche mit anderen Betrieben nur mit Beleg aus der Quelle.
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent`, `verify-agent`, `outreach-generate` → Intro zusammen höchstens 30 Wörter, EIN Detail statt gestapelter Lobpunkte; die Würdigung sagt etwas Neues statt das Detail umzuformulieren, Seltenheit nur als eigene Erfahrung am Detail, nie als Vergleich mit anderen Betrieben; im Zweifel Reaktion oder kein Schluss, nie zwei Schlussformen hintereinander.
- `verify-agent` → umformuliertes Detail, Gutachten-Urteil, Vergleich ohne Beleg, zwei Schlussformen und gestapelte Lobpunkte sind Verstöße.

## 2026-10-23 – outreach 0.3.33

**outreach** (gleichauf mit dem ListM8-Server: Abschluss-Stufen statt Nutzen zuerst)
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent`, `verify-agent`, `outreach-verify`, `outreach-generate` → Intro = Einstieg + Anker + Abschluss, der Abschluss bleibt keine Pflicht. Stufen: 1) Würdigung am Detail (Folgerung, Anerkennung, Seltenheit mit dem Detail, Kundensicht, lobender Nutzen), 2) Reaktion in der Vergangenheit am Detail, lieber schlicht als gesteigert, 3) Superlativ nur bei wirklich beeindruckendem Anker und am Detail. Hinter einer Bewertungszahl bleibt die Reaktion.
- Verboten: Mechanik-Nutzen (ein Schluss, der erklärt, was man dank des Details tun kann, etwa „so können sich Interessierte vorab ein Bild machen“), Lob ohne Detail, doppeltes Lob. Das Prüfer-Verbot gilt nur noch für leere Urteile, die aus dem Detail nicht folgen. Grund: In etwa einem Drittel der Intros stand ein Mechanik-Nutzen.
- `copy-lehre` → Beispieltabelle nach Stufen, Kundenlob ohne Schluss, Gegenbeispiel Mechanik-Nutzen. `verify-agent` → Mechanik-Nutzen ist ein Befund, eine Reaktion statt möglicher Würdigung nicht.

## 2026-10-17 – outreach 0.3.32

**outreach** (gleichauf mit dem ListM8-Server: der Schluss im Intro ist keine Pflicht mehr)
- `outreach-copy`, `copy-lehre`, `beispiel-blueprint`, `lead-agent`, `verify-agent`, `outreach-verify`, `outreach-generate` → Ein Lob aus Bewertungstexten trägt das Intro allein; ein Schluss, der das Lob nur wiederholt, fällt weg, und neben einem lobenden festen Folgesatz wird nie zweimal gelobt. Ein neutrales Faktum und eine Bewertungszahl bekommen weiter einen kurzen Schluss. Grund: Bei der einzigen Kampagne mit Antwortdaten kamen alle Interessenten aus Intros ohne Schluss.
- Die Reaktion aus dem Block `SCHLUSS DES OPENERS` ist ein Vorschlag, keine Vorgabe. `verify-agent`: fehlender Schluss hinter Kundenlob ist kein Befund, doppeltes Lob ein Hinweis.
- `copy-lehre` → Beispiel zur Bewertungszahl schließt mit einer Reaktion statt mit einem Nutzen (Widerspruch zur Server-Regel behoben).

## 2026-10-15 – outreach 0.3.32

**outreach** (Kundenfall 15.10.2026: Claude lehnte eine Prompt-Änderung über den MCP ab)
- `outreach-campaign` → Einen Variablen-Prompt ändert `update_ai_variable` (ListM8-MCP 2.4.0) ohne Export und Voll-Blueprint. Die Warnung, `edit_campaign` lösche alle erzeugten Werte, ist ersetzt: Der Server gleicht Variablen seit August 2026 per Name ab, Werte bleiben. Rückfrage bleibt Pflicht, bevor schon erzeugte Leads neu generiert werden.
- `outreach-launch`, `outreach-generate`, `outreach-verify`, `outreach-copy` (Copy-Lehre) → nennen `update_ai_variable` für Prompt-Änderungen und korrigieren dieselbe Löschwarnung.

## 2026-10-14 – outreach 0.4.0, datenbeschaffung 0.3.1

Setzt ListM8 MCP 3.0.0 voraus (Credits zum festen Preis je Lead). Meldet `ping` eine ältere Version, kennt der Server noch keine Credits; dafür steht in `outreach-pipeline` genau ein Satz.

**outreach** (Credits zum festen Preis, Angebot vor dem Lauf, Account-Limit)
- `outreach-pipeline` → Server-Lauf mit Credits zum festen Preis je Lead statt OpenRouter-Guthaben: einmal je Lauf `get_credit_balance` (`billing_mode`, `available`, `purchase`), dann Pflicht-Angebot `quote_lead_run` (Preis je Lead, aussortierter Lead, `max_credits`, Leads ohne Arbeit, Kappung) und Start mit `quote_hash` nach Zustimmung. Lauf-Budget nur noch `budget_percent` (Anteil am verfügbaren Guthaben); `budget_usd` ist veraltet und wird vom Server ignoriert. BYOK-Konten (eigener OpenRouter-Key): keine Preise, kein Lauf-Budget, kein Nachkauf. Preise nur als Beispiel im Standardmodell (Basis 0,75, Smart 1, Deep 2, aussortiert 0,25), verbindlich ist das Angebot.
- `outreach-pipeline` → neue Startfehler als Tabelle: `price_changed`, `model_not_priced`, `effort_not_priced`, `model_missing`, `credits_exhausted`, `limit_reached` (auch ohne aktives Abo), `run_not_startable`. Neuer Endzustand `credits_exhausted`: Nachkauf nur bei `purchase.allowed` (Link `purchase.app_url`), danach `resume_lead_run` für denselben Lauf; `billing_mode_changed` heißt neuer Lauf. `budget_exhausted` meint nur noch das Lauf-Budget aus `budget_percent`. Abbruch: laufende Stufen buchen ihren eingefrorenen Festpreis. Bericht nennt gebuchte Credits und das Guthaben danach, bei BYOK das eigene OpenRouter-Konto, im Abo „keine Credits“.
- `outreach` → Fragen zu Guthaben, Credits, Limits, freien Plätzen und Nachkauf beantwortet ein Aufruf von `get_credit_balance` (`account`, `by_origin`, `purchase`); kein Nachkauf, wenn `purchase.allowed` false ist; Jahresabo wechselt erst nach Laufzeitende auf monatlich.
- `outreach-setup` → nach der Verbindung `ping` (Version) und `get_credit_balance` (Abrechnungsmodus, verfügbare Credits, Leads im Account, fehlendes Abo); ein eigener OpenRouter-Key nur bei BYOK.
- `outreach-import` → Platzprüfung vor dem Import gegen `account.free_slots`: nur neue E-Mail-Adressen belegen einen Platz. Passt es nicht, lehnt der Server den ganzen Aufruf mit `limit_reached` ab; Teilimport mit `allow_partial=true` nur nach Rückfrage. Neue Antwortfelder (`new_leads`, `known_leads`, `free_slots`) und Job-Felder (`skipped_over_limit`).
- `outreach-lists` → Löschen mit `delete_leads=true` gibt Plätze sofort frei; schon gebuchte Credits werden nicht erstattet.
- `outreach-campaign` → `limit_reached` bei Kampagnen nur ohne aktives Abo bzw. hinter der Paywall; `references/research.md`: die Recherche-Stufe bestimmt den Credit-Preis je Lead, `deep` nur mit Zustimmung.
- `outreach-abo-lauf`, `outreach-qualify`, `outreach-research`, `outreach-generate`, `outreach-verify`, `lead-agent` → Abo-Lauf und Manuell-Modus kosten keine Credits und kein OpenRouter-Guthaben, nur Abo-Kontingent.
- Live-Ansicht → Kosten in Credits mit deutschem Zahlformat (bis drei Nachkommastellen, „12,25 Credits“, Budget als „12,25/50 Credits“), bei BYOK ohne Betrag; `credits_exhausted` ist ein Endzustand („Credits aufgebraucht“), `budget_exhausted` heißt „Lauf-Budget erreicht“; `resume_lead_run` holt denselben Lauf zurück ins Band und zeigt „Lead-Run fortgesetzt“.

**datenbeschaffung** (Platzprüfung vor dem Import)
- `datenbeschaffung` → Phase 3 liest mit MCP `get_credit_balance.account.free_slots`: Die geplanten neuen Leads müssen vor dem bezahlten Scrape in die freien Plätze passen (sonst kleinere Menge, Leads löschen oder Plan wechseln); ohne aktives Abo lässt sich nichts importieren. Der KI-Lauf danach hat einen eigenen Preis in Credits (`quote_lead_run`) oder läuft im Abo ohne Credits.
- `listen-qualitaet` → Platzprüfung vor `import_leads` wiederholen, wenn die bereinigte Liste mehr neue Adressen hat als geplant.
- `listm8-mcp.md` → Vertragsstand MCP 3.0.0: Import und Listen kosten keine Credits; neue Zeile `get_credit_balance`; Lead-Limit beim Import (`limit_reached`, `allow_partial`, neue Antwort- und Job-Felder); Löschen gibt Plätze sofort frei, gebuchte Credits werden nicht erstattet; der KI-Lauf kostet Credits zum festen Preis je Lead.
- `outreach-uebergabe.md` → Platzprüfung beim Import, `start_lead_run` nach Preis-Angebot oder Abo-Lauf, Löschen gibt Plätze sofort frei.
- `datenumfang.md` → die Recherche-Tiefe steuert nur das Seitenbudget; den Credit-Preis bestimmt die Recherche-Stufe.

## 2026-10-14 – datenbeschaffung 0.4.0

**datenbeschaffung** (neuer Weg F: SaaS- und Software-Firmen in DACH, Testreihe vom 14.10.2026)
- `weg-f-saas` → neuer Weg für „alle SaaS in DACH“: OMR Reviews und Startbase kostenlos, dazu die LinkedIn-Firmensuche segmentiert nach Region und Größe, Einordnung SaaS gegen Agentur durch Claude, Details nur für SaaS, die noch keine Quelle kennt, Zusammenführen auf die Domain und Sitzprüfung im Impressum. Kernbefund aus der Vollerhebung Hamburg: LinkedIn 387, OMR 246, nur 62 in beiden; keine Quelle allein findet mehr als etwa ein Viertel (Startbase dazu: 135, mit LinkedIn nur 27 gemeinsam; geschätzt 1.500 bis 2.000 SaaS in Hamburg).
- `datenbeschaffung` → Routing: Software- und SaaS-Firmen gehen an `weg-f-saas`, nicht mehr an `weg-a-b2b-google`.
- Neue Skripte: `omr_products.py` (OMR-Schnittstelle, 14.023 Produkte in einer Minute), `startbase_saas.py` (Geschäftsmodell SaaS, Zielgruppe B2B), `linkedin_saas.py` (Segmente zusammenlegen, Sitzfilter, Tabelle zum Einordnen, Details-Input), `website_suche.py` (Website über Rechtsträger und Ort, 52 bis 58 % Treffer), `quellen_zusammenfuehren.py` (Domain-Abgleich, Herkunft in `quellen`), `sitz_check.py` (Sitz, PLZ, Impressum-Adresse und Produkt-Signale, kostenlos). 8 Tests.
- `apify-actors.md` → LinkedIn-Firmendetails (`harvestapi/linkedin-company`), Trefferzahl je Segment über `totalResultCount`; Capterra-Actors ausgeschlossen bzw. nicht empfohlen; Impressum-Actor an JavaScript-Lücken schwach und langsam.
- `kosten.md`, `erfahrungswerte.md`, `datenumfang.md` → belegte Kosten und Trefferquoten der SaaS-Quellen, Spalten für OMR- und LinkedIn-Daten.

## 2026-10-13 – outreach 0.3.31

**outreach** (gleichauf mit dem ListM8-Server, A/B-Vergleich App gegen MCP vom 13.10.2026)
- `outreach-copy`, `verify-agent`, `lead-agent`, `outreach-verify` → Positiver Schluss: Eine kurze Reaktion direkt hinter dem benannten Detail („…, das ist mir gleich ins Auge gefallen“) muss das Detail nicht wiederholen und ist kein Befund. Wiederholte Reaktionen über eine Kampagne sind erwartet (der Server gibt sie je Lead aus einer festen Liste vor); gleich lautende Nutzen-Schlüsse wie „Interessierte können sich vorab orientieren“ hinter Bewertungszahlen bleiben ein systematischer Befund.
- `outreach-copy` → Bewertungszahlen erst, wenn weder Bewertungslob noch ein abhebendes Website-Detail besteht, Schluss dann mit der Reaktion; Wachstum oder Auszeichnungen eines Franchisegebers gehören nicht dem angeschriebenen Standort. Was der Standort selbst anbietet, bleibt ein Anker.
- `verify-agent` → Eine Reaktion, die nicht zum Anker passt („Idee“ hinter einer Bewertungszahl) oder den Einstieg doppelt, ist ein Hinweis.


## 2026-10-12 – fulfillment 0.1.0, outreach 0.3.30

**fulfillment** (neues Plugin: das Marketing-Offer liefern)
- `fulfillment` → Einstieg mit zwei Modi: „Offer finden“ (welches Offer lässt sich mit KI so liefern, dass dem Nutzer 5-10 Minuten bleiben; Übergabe an `outreach-copy`) und „Demo liefern“ (Offer aus `blueprint.campaign.intelligence.offer_contract`, Antworter über `list_leads(contact_status="replied")` mit leeren Queue-Filtern, Weiterleitung an den Bau-Skill). `get_lead_data` sperrt angeschriebene Leads (`contact_gate`); die Demo-Skills lesen deshalb die Website des Leads live.
- `demo-webseite` → Webseiten-Entwurf aus der bestehenden Website des Leads: Steckbrief, Struktur, eine `index.html` (überall machbar, auch ohne Dateisystem), Qualitätsprüfung, Abstimmung.
- `demo-seo` → SEO-Ergebnis statt „Analyse“: Suchbegriffe auf Platz 11–20 (`domain_keywords`), lokale Suche (`serp_search`), neue Title-Tags, KI-Suchmaschinen mit fertiger `llms.txt`. RankM8 optional; ohne Verbindung die Bausteine ohne Messdaten. Mit dem RankM8-Tool `quick_check` misst ein Aufruf Seite-2-Begriffe, lokale Suche, KI-Crawler und `llms.txt`; `share_quick_check` liefert eine fertige, nicht auffindbare Report-Seite als Alternative zur eigenen Netlify-Seite.
- `demo-anzeigen` → 3 Meta-Anzeigen, Google-Suchanzeige, Stellenanzeige oder 30-Tage-Content-Plan; nichts wird geschaltet.
- `demo-leadliste` → Lead-System als Demo, das schon 30–50 passende Wunschkunden gefunden hat; `datenbeschaffung` im Geschenk-Modus (ICP, Pilot, harter Deckel 2 $; kein Bestandsabgleich, kein Import, keine Kampagne), nur Firmendaten.
- `demo-akquise-kampagne` → Muster-Kampagne für Leads, die selbst Kunden gewinnen wollen: Zielgruppe, Offer, Sequenz und 3 Beispiel-Mails nach `outreach-copy`; nichts wird versendet.
- `demo-ausliefern` → nicht auffindbar veröffentlichen bei Netlify (Connector, CLI oder Drop; Gratisplan etwa 20 Veröffentlichungen im Monat), `noindex` per Meta-Tag (plus `_headers`, wenn die KI Dateien schreibt), schwer erratbare Adresse, Link als `demo-url` und `demo-datum` per `bulk_set_lead_attributes` am Lead (Bindestrich-Schlüssel, sonst legt die App das Feld doppelt an), Antwort-Text zum Kopieren, Löschen nach 30 Tagen.
- `fulfillment-setup`, `fulfillment-update` → Einrichtung (Outreach-Verbindung, Plugins, Netlify, optional RankM8) und Aktualisierung.
- `fulfillment-referenzen` → Demo-Katalog, Lead-Kontext, Umgebungen, Netlify, Demo-Link und Antwort-Vorlagen, Qualitätsprüfung, Recht und Grenzen, Webseiten-Bauplan (Erfahrungswerte aus über 60 Demo-Seiten).

**outreach**
- `outreach` → Weiterleitung an `fulfillment` (Offer-Lieferbarkeit prüfen, Demo für einen Antworter bauen).
- `outreach-copy` → `references/marketing-offer.md`: Verweis auf den Demo-Katalog des Plugins fulfillment bei der Frage, ob ein Offer lieferbar ist.
- `outreach-update` → nennt das Plugin fulfillment.
- `outreach-abo-lauf` → Beschreibung in Anführungszeichen: Der Doppelpunkt brach das YAML, `npx skills add` übersprang den Skill bisher.

## 2026-10-11 – outreach 0.3.29

**outreach** (ListM8 MCP 2.3.0: Recherche-Stufen Basis, Smart, Deep Research)
- `lead-agent`, `outreach-research` → Abo-Recherche hält sich an `get_lead_data.researchGeneration.researchTier.rules`: Basis nur Website und importierte Daten (eine Suche nach Firma und Ort nur, wenn die Website gar nichts liefert), Smart höchstens eine Bewertungssuche ohne starken Anker, Deep wie bisher mit Bewertungen zuerst. „Bewertungen zuerst“ gilt damit nur noch für Deep. Fehlt das Feld (älterer Server), gilt Deep. Gilt auch für „Nachbessern“ mit `art=recherche`.
- `outreach-pipeline` → Server-Lauf: `research_tier` für einen einzelnen Lauf, nur auf Nennung des Users.
- `outreach-campaign` → `references/research.md`: optionaler Blueprint-Schlüssel `researchAgentConfig.researchTier`, Wirkung der Stufen auf „Bewertungen zuerst“.

## 2026-10-11 – datenbeschaffung 0.3.0

**datenbeschaffung** (Testreihe mit echten Läufen: Maps, B2B-Datenbanken, LinkedIn, Instagram, Impressum, Verifier)
- `erfahrungswerte.md` → Messwerte vom 11.10.2026: Maps-Treffer, E-Mail-Quote und Rezensionen je Branche (Elektro, SHK, Agenturen, Dachdecker, Maschinenbau), B2B-Quellen im Vergleich, E-Mail-Lücke nach Maps, Coaches über LinkedIn und Instagram.
- `weg-c-local-maps` → `reviewsStartDate: "18 months"` im Standard-Input (halb so viele bezahlte Rezensionen); Kategorie im Pilot prüfen statt der Übersetzung zu trauen (`roofing contractor` 12 % Treffer, `Dachdecker` 57 %, mit `categoryFilterWords` 86 %); Suchwörter für Agenturen und Maschinenbau.
- `datenbeschaffung` → Industrie und Maschinenbau zuerst über Maps (85 % passend, 95 % mit Adresse), dann LinkedIn-Firmensuche plus Impressum, dann Datenbank.
- `build_csv.py` → erkennt Branchenportale als Website und verwirft deren Adressen; Adresse der eigenen Domain vor Freemail vor fremder Domain (Umlaut-Domains und andere Endungen zählen als eigene); Impressum-Adressen nur von der eigenen Domain oder Freemail; Inhaber nur bei Inhaber, Geschäftsführung, Gründer; Platzhalter- und Umlaut-Adressen verworfen; versteht die Formen von B2B-Datenbanken, LinkedIn-Personen und -Firmen, Instagram-Profilen und Impressum-Actors; markiert geratene Adressen. 18 Tests.
- `listen-qualitaet` → Entscheidungstabelle für das Verifier-Ergebnis; geratene Adressen nur „gut“; Preisfalle im kostenlosen Apify-Plan (0,10 $ je Adresse).
- `apify-actors.md`, `zugriff.md` → Actors mit Vollzugriff auf das Apify-Konto ausgeschlossen (`code_crafter/leads-finder`); neue Abschnitte B2B-Datenbanken und LinkedIn-Firmen; Verifier-Preise je Stufe.
- `kosten.md`, `datenumfang.md`, `impressum-enrichment`, `weg-a-apollo`, `weg-d-coaches-linkedin`, `weg-d-instagram-hashtag` → belegte Kosten je Quelle; Rezensions-Stichworte nur mit Ortsdetails; zweiter Impressum-Lauf nach Maps lohnt selten, bei LinkedIn-Firmen ist er der Normalfall; Angestellte bei LinkedIn-Coaches aussortieren; deutsche Hashtags.
- `noise-domains.md` → drei Branchenportale aus den Maps-Läufen.

## 2026-10-11 – datenbeschaffung 0.2.0

**datenbeschaffung** (Nur beschaffen, was die Plattform nicht selbst findet)
- `datenbeschaffung-referenzen` → neue Referenz `datenumfang.md`: was die Plattform je Lead selbst erledigt (Website, Impressum, Ansprechpartner, persönliche Adresse), was je Quelle mitkommen muss (Google-Bewertung und Rezensionen, LinkedIn-, Instagram-, Plattform- und Shopdaten), was nie hochgeladen wird, die E-Mail-Lücke und eine Empfehlung zur Recherche-Tiefe.
- `build_csv.py` → reicht die Zusatzspalten jetzt durch. Bisher schrieb es nur elf feste Spalten; Google-Bewertung, Anzahl, Rezensionen und alle Plattformspalten der Wege (Follower, Bio, Headline, LinkedIn, Plattform, Umsatz) gingen vor dem Import verloren. Neu: `rating`, `reviews_count`, `place_id`, `reviews_tags`, `google_rezensionstexte` (5 neueste mit Text, ohne Namen der Verfasser), `inhaber`/`inhaber_rolle` aus dem Impressum des Maps-Scrapes, feste Namen für die Plattformspalten, `--keep` für weitere Rohfelder. Versandadresse: persönliche vor info@, nie bewerbung@ o. Ä., solange es eine andere gibt; Adresse aus dem Impressum, wenn der Scrape keine hat. Der Google-Maps-Link wird nie mehr als Website übernommen. Tests unter `plugins/datenbeschaffung/tests/`.
- `weg-c-local-maps` → Rezensionen im Standard-Input (`maxReviews: 10`, neueste, ohne Personendaten), Kosten aus dem Testlauf vom 11.10.2026 (0,0036 $ je Place ohne, 0,0061 $ mit Rezensionen), E-Mail-Lücke nur noch für die Adresse.
- `datenbeschaffung` → neuer Leitsatz und Phase 2b „Datenumfang festlegen“; Apify-Zugang erst nach der Wahl des Wegs prüfen; Maps-Weg auch für Agenturen und Kanzleien mit Maps-Eintrag; Empfehlung der Recherche-Tiefe bei der Übergabe.
- `impressum-enrichment`, `enrichment-waterfall`, `weg-a-apollo`, `weg-b-storeleads`, `weg-d-coaches-google`, `weg-a-b2b-google` → keine Entscheider-, Register- oder Mobilnummern-Beschaffung vorab; Impressum nur für die Adresse mit dem günstigsten passenden Actor; Waterfall erst nach der Recherche; Apollo für schwer auffindbare Firmen, nicht wegen der Kontaktdaten.
- `outreach-uebergabe.md`, `listm8-mcp.md`, `csv-spalten.md`, `listen-qualitaet` → Google-Spalten erkennt der Import selbst; empfohlene Attributnamen für alle übrigen Spalten; Prüfung vor dem Import, ob die Einstiegsdaten in der CSV stehen.
- `kosten.md`, `apify-actors.md`, `zugriff.md` → Preise des Maps-Actors je Preisstufe, Mindestdeckel je Actor (Google Maps 0,50 $).

## 2026-10-10 – outreach 0.3.28

**outreach** (Zusammenführung zweier paralleler Stände)
- Enthält die veröffentlichten Stände 0.3.21–0.3.23 (Startdialog-Auswahl im Abo-Lauf, Grenzen des Zurücksetzens, Anführungszeichen) und die bisher unveröffentlichten Arbeitsstände 0.3.21–0.3.27 vom 07. und 08.10. (Abo-Lauf als Workflow, Opener-Regeln vom Server, Anrede, Sterne-Anker, positiver Schluss). Beide sind unten einzeln beschrieben.
- `outreach-pipeline`: Startdialog-Auswahl und Abo-Lauf als Workflow (`outreach-abo-lauf`) zusammengeführt.
- `lead-agent`: Anführungszeichen-Regel und `validation_failed`-Behandlung neben der Intro-Gegenprobe nach den Server-Regeln.

## 2026-10-10 – outreach 0.3.23

**outreach** (Prod: Intro an einem geraden Anführungszeichen abgeschnitten)
- `outreach-copy` → Anführungszeichen nur als deutsches Paar „…“, geschlossen immer mit “, nie mit dem geraden Zeichen ("); neue harte Zeile in der Prüftabelle. Ein gerades Zeichen hinter „ beendet im JSON den String, das Objekt bleibt gültig und der Wert kommt abgeschnitten an.
- `lead-agent` → dieselbe Regel beim Schreiben; meldet `save_lead_variables` `validation_failed: Unclosed quotation mark`, das Zitat schließen und den vollständigen Text neu speichern. Der Server lehnt solche Werte seit ListM8 vom 10.10.2026 ab.

## 2026-10-08 – outreach 0.3.22

**outreach** (Abo-Prompt aus dem Startdialog der App, MCP 2.1.0)
- `outreach-pipeline` → Abo-Lauf übernimmt eine vorgegebene Auswahl: Enthält der Auftrag einen `list_leads`-Aufruf (Listen-Modus mit `run_stages`, so kopiert ihn der Startdialog „KI-Verarbeitung starten“) oder Lead-IDs, gilt genau diese Auswahl mit den genannten Stufen. Der Aufruf läuft einmal unverändert, die Leads kommen aus `lead_ids` und werden vor dem ersten Agenten festgehalten (kein Blättern mit `offset`: bearbeitete Leads fallen aus der Auswahl). Fehlt `applied_filters`, sind Server oder Verbindung zu alt: abbrechen statt mit der Standardauswahl weiterzumachen. Keine Rückfrage nach Laufart oder Anzahl mehr, wenn die Auswahl feststeht; Fortschritt nur für die Stufen des Laufs; der Agent bekommt die Stufen im Auftrag.
- `outreach-pipeline` → Server-Lauf: `select_by_filter` kennt nur die Basisfilter, eine Auswahl mit den Listenfiltern geht über `list_leads` und `lead_ids`.
- `outreach-qualify`, `outreach-research`, `outreach-generate` → eine vorgegebene Auswahl gilt statt der Warteschlange der Phase; `outreach-generate` erwähnt den Listen-Modus bei den Parametern von `list_leads`.

## 2026-10-07 – outreach 0.3.21, datenbeschaffung 0.1.3

**outreach**, **datenbeschaffung** (ListM8: versendete Leads ohne Reaktion können erneut durch die Pipeline)
- `datenbeschaffung-referenzen` → `listm8-mcp.md`: `mark_leads_contacted` setzt mit `status="not_contacted"` nur noch kontaktierte Leads ohne Reaktion und mit beendeter Instantly-Sequenz zurück. Die übrigen bleiben unverändert und stehen je Grund in `reset_blocked`. Ein zurückgesetzter Lead bekommt beim nächsten Lauf neue Recherche und neue E-Mail und geht nur in eine andere Instantly-Kampagne.
- `outreach-launch` → Phase 6: Weg für die neue Ansprache versendeter Leads (Pop-up im KI-Lauf, per MCP Reset plus `start_lead_run`) und die Grenzen des Resets.

## 2026-10-08 – outreach Arbeitsstand 0.3.27 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Messrunde: die Reaktion im positiven Schluss wurde wörtlich aus den zwei Mustern kopiert, 7 von 17 Schlüssen „das hat mir gut gefallen“ / „das fand ich eine schöne Idee“)
- Die Reaktion kommt jetzt wörtlich aus dem Block `SCHLUSS DES OPENERS` im System-Prompt; der Server wählt je Lead eine von acht Formen über die Lead-ID (wie den Einstieg im Block `EINSTIEG DES OPENERS`). Bietet sich ein Nutzen an, bleibt der Nutzen vorn.
- Fehlt der Block (älterer Server), variiert der Agent die Reaktion selbst und übernimmt die zwei bekannten Muster nicht wörtlich.
- Angeglichen in `lead-agent` und `outreach-copy`.

## 2026-10-08 – outreach Arbeitsstand 0.3.26 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Messrunde 30 Leads Dental: ein Drittel der neuen Schlüsse urteilte über die Qualität der Arbeit und klang wie die Begutachtung durch einen Fremden)
- Positiver Schluss mit Rangfolge: 1) Nutzen oder Wirkung, wenn sie sich aus dem Detail anbietet; 2) sonst eine kurze persönliche Reaktion, die am Detail hängt und es benennt, in der Vergangenheit erzählt („das fand ich eine schöne Idee“, „hat mir gut gefallen“), nie allein und nie als feste Wendung; 3) nie ein Prüfer-Urteil über die Qualität der Arbeit („das wirkt vertrauenswürdig“, „so einen Schnitt hält man nur, wenn die Arbeit stimmt“, „da machst du vieles richtig“ u. a.).
- Inhaltsleere Formeln bleiben verboten, ergänzt um „hat man nicht alle Tage“. Abgrenzung: „finde ich stark“ ist eine Formel, die Reaktion am benannten Detail ist erlaubt.
- Angeglichen in `copy-lehre.md` (Abschnitt „Positiver Schluss“, Beispiel mit Reaktion, Prompt-Vorlage, Prüftabelle, Checkliste), `outreach-copy`, `lead-agent`, `verify-agent`, `outreach-verify`, `outreach-generate` und `beispiel-blueprint.md`. `verify-agent` nennt eine Reaktion wörtlich in `grund`, damit der Bericht dieselbe Reaktion bei mehreren Leads als systematischen Befund meldet. Gleichstand mit den Server-Regeln.

## 2026-10-08 – outreach Arbeitsstand 0.3.25 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Messrunde 30 Leads Dental: Sterne-Anker mit 9 bis 40 Bewertungen trugen nicht, sie bekamen nur Note 2 bis 3)
- Anzahl und Schnitt der Bewertungen sind als eigener Anker erst ab mindestens 30 Bewertungen UND einem Schnitt ab 4,5 erlaubt (vorher ohne Mindestanzahl, ab 4,5). Darunter gilt der nächste Anker bzw. der Fallback der Kampagne.
- Angeglichen in `copy-lehre.md` (Rangfolge, Angle 3, Prompt-Vorlage, Prüftabelle, Checkliste), `outreach-copy`, `lead-agent` (Intro-Gegenprobe und Nachbesserung), `verify-agent` (Prüfblock Opener), `outreach-verify`, `outreach-generate`, `research.md` und `beispiel-blueprint.md`. Gleichstand mit den Server-Regeln.

## 2026-10-08 – outreach Arbeitsstand 0.3.24 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Gleichstand mit den Server-Regeln zu Anrede und Zuschreibung)
- `outreach-copy`, `copy-lehre`, `outreach-verify`, `verify-agent`: Die Person wird nie mit ihr/euch angesprochen, Tatsachen über einen Betrieb mit mehreren Personen dürfen aber mit ihr/euer stehen („dass ihr nach ISO 9001 zertifiziert seid“). Firmenleistungen gehören dem Betrieb, „du hast …“ nur bei eigener Leistung, Ein-Personen-Betrieb oder Personenmarke; kein du/ihr-Wechsel im selben Satz. Verify wertet „dass ihr … habt“ nicht mehr als Fehler.
- `outreach-copy`: Anrede bei Adressen nur mit Nachnamen (instagram.leitner@) und bei weiteren allgemeinen Adressen (hello@, partnership@, business@, kooperation@ u. a.); Personenmarken und Ein-Personen-Betriebe immer mit Vornamen, auch hinter einer allgemeinen Adresse.

## 2026-10-08 – outreach Arbeitsstand 0.3.23 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Server ist die eine Quelle der Opener-Regeln)
- `lead-agent` nimmt die Regeln aus `get_lead_data` als maßgeblich: `researchGeneration.anchorRules` und `campaignFrame` für die Recherche, `emailGeneration.systemPrompt` mit dem Block `EINSTIEG DES OPENERS` für die Mail. Die Regeltexte im Plugin gelten nur noch, wenn ein älterer Server diese Felder nicht liefert.

## 2026-10-08 – outreach Arbeitsstand 0.3.22 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Copy-Beratung zu Opener und Angle-Bibliothek nach den Haiku-Läufen Dental: viele Opener nannten Standardleistungen wie Angstpatienten oder Lachgas, Anzahl und Schnitt der Bewertungen blieben ungenutzt)
- `copy-lehre.md` → neuer Abschnitt „Abhebung und Austauschtest“ als zentrale Opener-Regel: Abhebungs-Typen, Austauschtest (passt der Satz auf zehn andere Betriebe derselben Branche in der Stadt, ist er kein Aufhänger; ein Nutzen rettet keine Standardleistung), Gegensatzpaare aus Dental und Handwerk, positiver Schluss mit Leitplanken, Rangfolge der Anker (Lob aus Bewertungstexten > abhebendes Website-Detail > Anzahl und Schnitt als eigener Anker ab 4,5 > Fallback), Einstiege nach der letzten Ziffer der Lead-ID und eine Sperrliste branchenüblicher Leistungen je Kampagne. „Anzahl und Sterne nie allein“ entfällt. Angle-Hierarchie, Prompt-Vorlage, Prüftabelle und Beispiele angeglichen; die Beispiele bestehen den Austauschtest und tragen bewusst verschiedene Schlüsse.
- `outreach-copy` → Intro-Regeln und Pflichtinhalt des `intro`-Prompts auf Austauschtest, Sperrliste, positiven Schluss, Sterne-Regel und Einstiegswechsel umgestellt; „bewährte Einstiege dürfen gleich bleiben“ entfällt. Keine ausformulierten Schlüsse als Beispiel, weil schreibende Modelle sie kopieren.
- `beispiel-blueprint.md` → Beispiel „Umgang mit Angstpatienten“ gestrichen, Sperrliste Dental in Research-Vorgaben und `intro`-Prompt, `intro`-Prompt nach der neuen Regel.
- `outreach-campaign` → Pflicht, je Kampagne eine Sperrliste aus Branche und Zielgruppe zu erzeugen und in Research-Vorgaben und `intro`-Prompt einzutragen; `research.md` mit neuer Anker-Rangfolge und Austauschtest.
- `lead-agent` → recherchiert Bewertungen zuerst über Bewertungsportale (Google Maps ist per WebFetch nicht lesbar, Import-Werte gelten als Quelle), beachtet die Sperrliste und prüft das Intro gegen Austauschtest, Sperrliste, Sterne-Regel, positiven Schluss und Einstieg; meldet `aufhänger=` als Thema des Ankers.
- `verify-agent`, `outreach-verify`, `outreach-generate`, `outreach-research` → prüfen bzw. recherchieren nach denselben Regeln; Verstoß ist `ablehnen` mit `art=text`.
- `outreach-abo-lauf` → Der Bericht meldet einen systematischen Befund, wenn mehr als ein Drittel der Leads dasselbe Anker-Thema trägt.

## 2026-10-07 – outreach Arbeitsstand 0.3.21 (unveröffentlicht, ausgeliefert mit 0.3.28)

**outreach** (Messung 07.10.: 30 Leads im Abo-Lauf, Einzel-Agents gegen Workflow)
- Neuer Skill `outreach-abo-lauf`: Der Abo-Lauf läuft in Claude Code als ein Workflow. Je Lead baut der `lead-agent` (Haiku), eine Stichprobe prüft der `verify-agent` (Sonnet), Befunde zu Text, Recherche und Adresse werden in derselben Kette nachgebessert und gegengeprüft. Die Sitzung liest nur noch das Ergebnis statt jeder Agent-Meldung; die Steuerung kostete dadurch rund 90 % weniger. Dazu Fortsetzen nach Abbruch, `nur_pruefen` für bereits generierte Leads und Ausweichwege ohne Workflow bzw. ohne Subagents.
- `outreach-pipeline` ist der gemeinsame Einstieg für Server-Lauf und Abo-Lauf: gleiche Vorprüfung, Lead- und Stufenwahl, gleicher Bericht und gleicher nächster Schritt; die Laufarten unterscheiden sich nur in Tempo (Server) und Kosten (Abo). Bei `run_not_startable`, `budget_exhausted` und `provider_exhausted` wird der Abo-Lauf als Ausweg angeboten.
- `lead-agent` läuft standardmäßig auf Haiku (vorher Sonnet) und fragt nie zurück; ein Agent hatte im Workflow statt zu arbeiten nachgefragt.
- `outreach-verify`, `outreach-qualify`, `outreach-research`, `outreach-generate` und der Einstieg `outreach` verweisen für größere Mengen auf den Workflow aus `outreach-abo-lauf`.

## 2026-10-05 – outreach 0.3.20

**outreach** (Abgleich mit dem Kurs Outbound 3.0, Lektionen 2.4 und 2.5)
- `outreach-copy` → Entry-Mail nach der Master-Formel: Lob → „Deswegen …“ → Offer → Feinheiten-Satz als eigener Absatz mit Fertigstellung („Ich bin gerade noch an den letzten Feinheiten dran, vor allem […], und werde morgen mit […] fertig.“) → CTA „Wäre es in Ordnung, wenn ich dir das zusende? Völlig unverbindlich natürlich.“ Vorher stand der Feinheiten-Satz im selben Absatz wie das Offer, die Fertigstellung fehlte und der CTA trug das „morgen“.
- `marketing-offer.md` → neue Offer-Bibliothek mit den bewährten Formulierungen je Leistung (Website, Meta Ads, CRM, Voice Agent, Automatisierung, Software-Testzugang, Lead-System, Recruiting, Chatbot, Rechnungswesen) und den Detailregeln (KI bei skeptischen Zielgruppen nicht erwähnen, System framen statt Leads schicken).
- `copy-lehre.md`, `beispiel-blueprint.md`: Beispiele und CTA an den Aufbau angeglichen.

## 2026-10-05 – outreach 0.3.19

**outreach** (freigegebener Staging-Lead mit „die Preise sind fair“ im Opener)
- `outreach-copy` → Heikles ist nie Aufhänger, auch nicht als Teil eines Bewertungslobs: Preis, „günstig“, persönliche Merkmale oder Familie von Rezensierenden, Gesundheitsdetails, negative Zitatwörter. Die Regel stand schon im Server, fehlte aber im Plugin.
- `outreach-copy` → Ein Bewertungsanker beginnt mit einem Einstieg, der die Quelle nennt („ich hab mir deine Bewertungen angeschaut, und …“), nicht mit einem nackten „jemand schreibt …“.
- `verify-agent` → prüft beides und lehnt mit `art=text` ab.

## 2026-10-05 – outreach 0.3.18

**outreach** (Agent-Reviews Runde 2; lag auf `fix/sprache-buchung-routing` und war als 0.3.11 vorgesehen, jetzt in `main`)
- `outreach-campaign` → Qualifizierung: Der Ausschlussgrund „Online-Terminbuchung schon vorhanden“ ist jetzt prüfbar formuliert (eigene Website bindet ein oder verlinkt direkt; Verzeichnisprofil allein zählt nicht). Unprüfbare Zusätze wie „bei sonst modernem Auftritt“ entfallen; im Testfeld wurde der Grund dadurch je Lead gegensätzlich ausgelegt.
- `outreach-campaign` → Qualifizierung: Neue Regel zur Sprache. Bei deutscher Mail und Schweizer Leads gehört „Website ausschließlich französisch- oder italienischsprachig“ in die Ausschlussgründe; „DACH“ allein schließt die Westschweiz nicht aus.
- `routing-baustein.md`: Vermerkt die Recherche „Routing nicht sinnvoll“, gilt Fall C.
- `beispiel-blueprint.md` an beide Regeln angeglichen.

## 2026-10-05 – outreach 0.3.17

**outreach** (Gegenprüfung nach dem Nachbessern auf drei Staging-Kampagnen)
- `outreach-copy`, `verify-agent` → Zuschreibung einheitlich mit den Server-Regeln: Lob für eine andere Person ist erlaubt, wenn das Intro sie beim Namen nennt. Ein Fehler ist es, wenn es der angeschriebenen Person gilt oder eine Bewertung jemanden ohne Namen meint („die Zahnärztin“), obwohl der Betrieb mehrere hat; dann gilt das Lob dem Betrieb („in deiner Praxis“). Der `verify-agent` hatte vorher auch namentlich genanntes Lob abgelehnt.
- `lead-agent` → Nachbessern bei schwacher Recherche: Meldet die Recherche „kein starker Anker“, liest er erst die Bewertungsquellen selbst und sucht ein konkretes Lob (zwei Bewertungen oder eine aktuelle), bevor er den Fallback nimmt. Im Lauf hatten drei nachgebesserte Intros einen schwachen Fund zum Lob gemacht und die Gegenprüfung nicht bestanden; die Nachrecherche in den Bewertungen fand dann wärmere, belegte Anker.

## 2026-10-05 – outreach 0.3.16

**outreach** (Verify über 26 Leads auf drei Staging-Kampagnen: 18 frei, 7 Hinweise, 1 Ablehnung; sechs der acht Befunde waren ohne Nutzer behebbar)
- `outreach-verify` → neue Phase „Nachbessern“: Ablehnungen und Hinweise der Art `text`, `recherche` oder `adresse` gehen nicht mehr an den Nutzer, sondern an je einen `lead-agent` im Abo. Er schreibt eine neue Version, recherchiert die offene Frage gezielt nach oder stellt die Versandadresse auf die belegte um. Danach prüft ein neuer `verify-agent` gegen; wer schreibt, gibt nie selbst frei. Eine Runde je Lead, systematische Befunde (ab drei Leads) werden weiter an der Ursache behoben. An den Nutzer gehen nur `fit` und `recht` und was nach einer Runde offen bleibt.
- `verify-agent` → jedes Urteil nennt die Art des Befunds (`art=text|recherche|adresse|fit|recht`), bei `recherche` die offene Frage, bei `adresse` die belegte bessere Adresse.
- `lead-agent` → Auftrag „Nachbessern: art=…, Befund: …“ ändert nur die betroffenen Variablen, ergänzt die Recherche um einen Abschnitt „Nachrecherche“, ohne etwas zu streichen, und stellt die Versandadresse per `switch_primary_email` um. Neue Antwortzeilen `NACHGEBESSERT` und `UNVERÄNDERT`.

## 2026-10-04 – outreach 0.3.15

**outreach** (Verify-Lauf über 49 Leads auf 1081)
- `outreach-verify` → Standard ist eine Stichprobe von 10 Leads (neue Kampagne, nach Änderungen, vor dem ersten Export) statt einer Vollprüfung. Systematische Funde werden an der Ursache behoben und die betroffenen Leads neu generiert; Vollprüfung nur auf ausdrücklichen Wunsch. Der Rest wird nach bestandener Stichprobe nur auf Bestätigung freigegeben (App oder `approve_lead_variables` ohne Prüf-Agenten). Im Lauf kamen rund 80 % der Funde aus zwei systematischen Ursachen.
- `outreach-pipeline`, `outreach-generate`: empfehlen nach dem Generieren die Stichprobe statt einer Vollprüfung.
- `verify-agent`: Routing-Abwägungen (Fall B oder C, eine Alternative weniger) sind kein Hinweis mehr, solange der Text zum gewählten Fall passt.

## 2026-10-04 – outreach 0.3.14

**outreach**
- Band → neue Phase „Prüfung“ (`verify`): `outreach_progress(action="start", phase="verify")` meldet einen Verify-Lauf an; jeder `verify-agent` meldet sein Urteil mit `action="verdict"` (auch im Modus „nur Urteil“, der nichts schreibt), approve/reject zählen ebenfalls. Die Zeile zeigt „N geprüft · x frei · y abgelehnt · z Hinweis“.
- `verify-agent` → Versandadresse: maßgeblich ist `lead.sendingEmail` aus `get_lead_variables` (persönliche Adresse aus der Recherche), nicht die Importadresse `lead.email`. Braucht den ListM8-Server mit `sendingEmail` in `get_lead_variables`; ohne das Feld gilt weiter `lead.email`.
- `outreach-verify`: meldet die Phase „Prüfung“ an und schließt sie nach dem Bericht.

## 2026-10-04 – outreach 0.3.13

**outreach**
- Befehl `/outreach-runs` heißt jetzt `/outreach-status` (zeigt Server-Läufe, Abo-Läufe und Imports über dem Prompt; `zu`/`auf` wie bisher). Der alte Name funktioniert als Alias weiter.

## 2026-10-04 – outreach 0.3.12

**outreach** (Verify-Test auf Kampagne 1081, 19 Urteile)
- `lead-agent` → Anrede: Der `hallo`-Prompt der Kampagne entscheidet auch, wer bei einer Sammeladresse angesprochen wird. Verlangt er dort eine Team-Anrede, gilt sie, selbst wenn der Entscheider bekannt ist; die eingebaute Regel „bei info@ der Entscheider“ greift nur, wenn der Prompt nichts dazu sagt. Im Test hatten sechs Mails einen Vornamen an einer Sammeladresse, obwohl die Kampagne Team-Anrede vorgibt.
- `verify-agent`: hält die gespeicherte `bestEmail` gegen die Adress-Hinweise der Recherche (ungültig markierte Adresse → `hinweis`); bei einer offenen Abwägung nie `freigeben`, sondern `hinweis`, gleiche Fälle bekommen das gleiche Urteil.

## 2026-10-04 – outreach 0.3.11

**outreach**
- Neuer Agent `verify-agent` (Sonnet, ein Agent pro Lead): prüft die gespeicherten Variablen gegen Recherche (Faktenprüfung), Person, Kampagnenregeln, Copy und Versandhinweise und urteilt `freigeben`, `ablehnen` oder `hinweis`. Standard ist „Modus: nur Urteil“ (schreibt nichts); „Modus: entscheiden“ setzt approved bzw. rejected, `hinweis` bleibt beim Nutzer. Mit derselben ID-Prüfung wie der `lead-agent`.
- `outreach-verify`: Ablauf mit dem `verify-agent` (Kampagnenprüfung einmal vorab, erste Läufe nur Urteil); die `hallo`-Prüfung richtet sich nach dem Variablen-Prompt der Kampagne, wenn dieser eine eigene Form vorgibt.

## 2026-10-04 – outreach 0.3.10

**outreach**
- `lead-agent` → Datenprüfung: Nach `get_lead_data` prüft der Agent, dass `lead.id` und `campaign.id` seinem Auftrag entsprechen. Claude Code legt große Antworten als Datei mit Millisekunden-Zeitstempel im gemeinsamen Sitzungsordner ab; zwei parallele Agents können sich diese Datei überschreiben (im 50er-Lauf auf 1081 einmal passiert, der Agent hat es bemerkt und nichts geschrieben). Bei falscher ID ruft er erneut ab und schreibt im Zweifel nichts.
- `lead-agent` → Stufen: Ohne ausdrückliche Stufennennung laufen immer alle Stufen. Ein Hinweis zur Anrede („speichere alle drei Variablen“) hatte drei Agents dazu gebracht, die Qualifizierung zu überspringen.

## 2026-10-04 – outreach 0.3.9

**outreach** (Agent-Reviews Runde 1)
- `outreach-campaign` → Qualifizierung: Hat der Betrieb schon, was das Angebot liefert, gehört das in die Ausschlussgründe. Bei einem Angebot mit Online-Terminbuchung schließt „bereits eingebundene Online-Terminbuchung bei sonst modernem Auftritt“ aus; im Testfeld bekamen sonst fünf Betriebe mit funktionierender Buchung genau diese als Neuheit angeboten.

## 2026-10-04 – outreach 0.3.8

**outreach**
- `outreach-pipeline`, `outreach-qualify`, `outreach-research`, `outreach-generate` → Abo-Lauf: Nach dem Bericht werden die angemeldeten Phasen immer mit `outreach_progress(action="end")` geschlossen. Leads ohne Schreibaufruf (Recherche schon vorhanden und Mail wegen Fremdadresse übersprungen) hielten das Band sonst als laufend.
- `lead-agent` → Recherche: Vor Schritt 3 prüft der Agent `research.text` in `get_lead_data` (auch wenn die Antwort als Datei kommt). Steht dort schon ein Text, schreibt er weder Recherche noch `bestEmail`, `decisionMaker` oder `contactRecommendation`. Im 50er-Lauf auf Kampagne 2274 hatten zwei Agents eine vorhandene Recherche übersehen und überschrieben.

## 2026-10-04 – outreach 0.3.7

**outreach**
- Band → Abo-Lauf: Die Zeile zeigt nur noch, wie viel dieser Lauf vom 5-Stunden- und Wochenfenster verbraucht hat („verbraucht 5 h 3 % · Woche < 1 %“), nicht mehr den Stand des Kontos. Die Werte kommen in ganzen Prozent, ein Anstieg unter einem Punkt erscheint als „< 1 %“.
- `lead-agent` → Intro-Gegenprobe: Eine bloße Feststellung ohne das Besondere daran ist kein Aufhänger (dann gilt der Fallback der Kampagne), Erfolgsaussagen der Praxis über sich selbst werden nicht als Ergebnis wiedergegeben, das Intro bleibt bei etwa 30 Wörtern.

## 2026-10-04 – outreach 0.3.6

**outreach** (Kontrolllauf über 12 Testkampagnen)
- `marketing-offer.md` → Karte B: Begrenzte Plätze erzeugen Dringlichkeit nur, wenn die Plätze wirklich begrenzt sind; keine künstliche Knappheit.
- `outreach-copy` → Anrede: Der feste Text nennt den Empfänger nur mit einer Bezeichnung, die auf jeden Lead der Liste passt. Mischt die Zielgruppe Firmen und Einzelpersonen (Agenturen und Freelancer), heißt es „dein Business“ oder „für dich“ statt „deine Agentur“.
- `outreach-research`, `lead-agent`: Eine öffentlich belegte persönliche Adresse der empfohlenen Entscheidungsperson, auch Freemail, ersetzt eine allgemeine Importadresse (info@, kontakt@); die Importadresse bleibt Zweitadresse. Eine persönliche Importadresse bleibt Versandadresse.

## 2026-10-04 – outreach 0.3.5

**outreach** (Sequenz, Anrede und Adressregel nach den Entscheidungen des Inhabers)
- `outreach-copy` → Sequenz: Standard sind 4 Steps statt 5: Step 1 Entry (eigener Betreff, neuer Thread), Step 2 Erinnerung (Betreff leer, Thread von Mail 1), Step 3 neuer Winkel mit Social Proof (NEUER Thread mit eigenem kurzem Betreff, z. B. „kurzes Update“), Step 4 Abschied mit Routing-Hinweis (Betreff leer, Thread von Mail 3). `delayDays` 0/3/5/7, Wortlimits 120/50/80/60. „Dringlichkeit“ ist kein Standard-Step mehr, sondern nur ein zusätzlicher Step, wenn der Nutzer einen echten Zeit- oder Kapazitätsgrund nennt. Das ersetzt die Regel „alle Follow-up-Betreffs leer“ aus 0.3.4 und die 5-Step-Struktur. Begründung aus der Praxis: Eric Nowoslawski arbeitet mit 2 bis 3 Mails und nie alle im selben Thread, Jay mit 4 Steps und Routing, ohne künstliche Knappheit. Der Routing-Hinweis steht jetzt als fester Satz im Abschied; die Variable `routing` mit belegten Namen bleibt die Ausbaustufe (`routing-baustein.md`).
- `outreach-copy` → Anrede: Standard ist du im Singular. Ohne benennbaren Ansprechpartner lautet der Gruß „Hallo,“ und der Text bleibt im Singular („dein Team“, „dein Betrieb“). Der Team-Modus (ihr/euch, „Hallo <Firma> Team,“, „Hallo zusammen,“) entfällt in `outreach-copy`, `outreach-campaign`, `outreach-generate`, `outreach-verify`, `lead-agent` und den Beispielen. Die Sie-Form gilt nur als Wahl je Kampagne für sehr große Unternehmen, nie automatisch je Lead. Alle Beispiele in `copy-lehre.md` von „ihr/euch“ auf du umgestellt.
- `outreach-copy` → Betreff: „kurze Frage“ bleibt Standard für Step 1. Als Testmöglichkeit beim echten Versand in Instantly von Hand eine Variante B „Frage zu {{firma}}“ (braucht die Variable `firma`), nur als Hinweis, keine Pflicht.
- `outreach-research`, `lead-agent`: Gehört die Importadresse laut Recherche belegt einem Dritten (Kammer, Verband, Portal, Agentur, andere Firma) und gibt es keine eigene belegte Adresse, entsteht keine Mail; `bestEmail` bleibt leer, die Recherche vermerkt es. Eine eigene DNS- oder MX-Prüfung gibt es nicht. Der ListM8-Server setzt die Regel in der E-Mail-Stufe um.
- Gleichstand: `outreach-campaign`, `outreach-generate`, `outreach-verify`, `outreach-launch`, `marketing-offer.md`, `routing-baustein.md` und `beispiel-blueprint.md` (jetzt 4 Steps, Step 3 „kurzes Update“, Abschied mit Routing) auf Sequenz und Anrede angeglichen.
- Hinweis: Betreff in Step 3 und leere Betreffs in Step 2 und 4 setzen voraus, dass der ListM8-Server sie beim Blueprint-Import annimmt (Betreff ab Step 2 darf leer sein, Step 3 darf einen eigenen tragen).

## 2026-10-04 – outreach 0.3.4

**outreach** (Copy-SOPs nach dem Testfeld korrigiert)
- `outreach-copy`: Betreff nur in Step 1, keine Ankündigung oder Ergebnisansage („Website für …“), Standard „kurze Frage“ (Buchungssystem als Kern: „Frage zur Terminbuchung“). Firmenname im Betreff nur über `{{ai.firma}}`, nie über das rohe `{{lead.company}}`; ohne `firma` „kurze Frage“. Follow-ups (Step 2-5) haben keinen Betreff und laufen im Thread. Betreff-Beispiele in `SKILL.md`, `copy-lehre.md`, `marketing-offer.md` und `beispiel-blueprint.md` angeglichen (Karte C hatte zwei verschiedene Betreffs).
- `outreach-copy`: Opener. Einstiegsrahmen wie „ich hab mir … angeschaut“ sind erlaubt (Widerspruch zu „nie über den Absender“ aufgelöst); eine bloße Feststellung („du bietest X an“) ist kein Aufhänger, dann gilt der Fallback; Gründungsjahr mit Ereignis und Teamgröße sind keine verbotenen Selbstangaben-Zahlen.
- `outreach-campaign`: Variable `firma` kürzt die Rechtsform ohne Wortrest, macht aus einer Domain die Marke, übernimmt einen neueren Namen aus Impressum oder Recherche, nimmt bei langen Namen den Markenkern und schreibt Versalien normal (Abkürzungen bis 4 Buchstaben bleiben). Neu: abgeleitete oder geklonte Kampagnen gegen das neue Offer prüfen (kein Offer-Rest im Prompt).
- `outreach-campaign` → Qualifizierung: Ausschlussgründe nur, was ein Agent öffentlich prüfen kann (nie Kontaktsperre oder Bestandskunde); Konzern (fremde Muttergesellschaft, Franchise, Börse) und Größenschwelle als getrennte Punkte; Nachbarbetriebe der Branche ausdrücklich ausschließen; kein Ausschlussgrund schließt den Bedarf aus, den das Angebot löst; „Selbstzahlerleistung erkennbar“ ist ein Fit-Kriterium; keine Adress- oder Pipeline-Anweisungen im `additional_prompt`.
- Hinweis: Leere Betreffs in Step 2-5 setzen voraus, dass der ListM8-Server sie beim Blueprint-Import annimmt.

## 2026-10-04 – outreach 0.3.3

**outreach** (Live-Ansicht in Claude Code)
- Abo-Lauf im Band zeigt den Stand beider Abo-Fenster („5 h 12 % · Woche 43 %“) und die Zunahme seit Laufbeginn, sobald sie messbar ist (ab 0,1 Punkten). Vorher stand dort nur die Zunahme der Woche, die bei kleinen Läufen immer „+0,0 %“ zeigte. Die Fenster zählen das ganze Konto, parallel laufende Sitzungen erscheinen mit.

## 2026-10-04 – outreach 0.3.2

**outreach** (Live-Ansicht in Claude Code)
- Band fragt laufende Server-Läufe mit EINEM `list_lead_runs` je Server und Runde ab statt einem `get_lead_run_status` je Lauf; einzeln nur, wer in der Liste fehlt. Abfrage alle 20 statt 10 Sekunden.
- Antwortet ein ausgelasteter Server nur noch über eine Hintergrundaufgabe (der Mod sieht dann keinen Status), hört das Band nach drei Runden ohne verwertbare Antwort auf, den Lauf abzufragen, und zeigt „Stand unbekannt“; `/outreach-runs` lädt neu. Vorher fragte es fertige Läufe endlos weiter ab, und jede Antwort landete als Meldung im Chat.

## 2026-10-04 – outreach 0.3.1

**outreach** (Live-Ansicht in Claude Code)
- `/outreach-runs zu` klappt das Band auf eine Zeile ein („Outreach · 13 Läufe · 4 laufen · eingeklappt“), `/outreach-runs auf` bzw. `/outreach-runs` klappt es wieder auf und lädt die laufenden Läufe neu. Das Abfragen läuft im eingeklappten Zustand weiter. Daneben bleibt das Einklappen von Claude Code selbst (`[−]`, Strg+X Strg+A).

## 2026-10-04 – outreach 0.3.0

**outreach** (Abo-Lauf vereinfacht: ein Agent je Lead für alle Stufen)
- Neuer Plugin-Agent `outreach:lead-agent` (Sonnet, alle Werkzeuge): qualifiziert, hört bei `not_qualified` auf, recherchiert (vorhandene Recherche wird genutzt) und schreibt die Mail-Variablen – `get_lead_data` wird je Lead nur einmal gelesen, die Mail entsteht mit dem, was der Agent selbst über den Lead gelernt hat. Lädt den Copy-Skill selbst; nennt der Auftrag einen Server, nutzt er nur dessen Werkzeuge.
- Entfernt: die Agenten `qualifier`, `researcher`, `writer` und die schlanken Mod-Agenten (`*-schlank`). Ihre Werkzeug-Einschränkung führte zu Abbrüchen (große `get_lead_data`-Antwort als Datei ohne Read, Werkzeugnamen je nach Servername).
- `outreach-pipeline`: Abschnitt „Abo-Lauf“ – Leads wählen, Fortschritt anmelden, je Lead ein `lead-agent` (höchstens 10 gleichzeitig), Bericht aus den Antwortzeilen statt erneuter Lead-Liste. `outreach`: leitet „Abo-Lauf“, „im Abo“, „ohne Server“ an `outreach-pipeline --abo` weiter.
- `outreach-qualify`, `outreach-research`, `outreach-generate`: einzelne Stufe im Abo über `lead-agent` mit „nur <Stufe>“.
- Band: ein Abo-Lauf ist EINE Zeile („5 Leads · 3 fertig · 1 aussortiert · Qual 5/5 · Rech 4/4 · Mail 3/4 · im Abo“); eine schon vorhandene Recherche zählt als erledigt, sobald die Mail des Leads gespeichert ist.

## 2026-10-04 – outreach 0.2.1

**outreach**
- `outreach-pipeline`: Abo-Lauf ist direkt aufrufbar (`/outreach-pipeline 80 --abo`, „im Abo“, „ohne Server“) und steht in der Aufruf-Tabelle; ohne Angabe fragt der Skill, ob Server- oder Abo-Lauf.

## 2026-10-04 – outreach 0.2.0

**outreach** (Abo-Läufe: Leads im Claude- bzw. ChatGPT-Abo statt auf dem Server verarbeiten)
- Neue Plugin-Agenten `qualifier`, `researcher`, `writer` (Sonnet, ein Lead pro Agent) – laufen überall, auch in Cowork.
- In Claude Code meldet der Mod zusätzlich schlanke Varianten `qualifier-schlank`, `researcher-schlank`, `writer-schlank` an: nur die Outreach-Werkzeuge des verbundenen Servers (unter dem Namen, den der Kunde vergeben hat), Sonnet. Gemessen: weniger als halb so viel Kontext je Lead wie ein allgemeiner Agent.
- `outreach-qualify`, `outreach-research`, `outreach-generate`: Abschnitt „Abo-Lauf“ – ein Lead pro Agent (keine Sammel-Agenten, sonst Verwechslungen), Agent-Wahl schlank → Plugin-Agent → `general-purpose` mit Sonnet, höchstens 10 gleichzeitig, Anmeldung im Band über `outreach_progress`. Generate: der Orchestrator hängt die Copy-Regeln an, Subagents laden den Skill nicht selbst.
- `outreach-pipeline` (Manuell-Modus): Kette je Lead (Qualifizierung → Recherche → Mail) als Workflow in Claude Code, sonst Phasen nacheinander.
- Band: Abo-Phasen heißen „im Abo“; als nicht qualifiziert beurteilte Leads gelten in Recherche und Mail als aussortiert („4 fertig · 1 aussortiert“, grün); alle drei Phasen eines Laufs bleiben sichtbar; „Öffnen“ führt in die App des Servers, der geschrieben hat (vorher teils falsche Domain); Verbrauch am Wochen-Kontingent des Abos seit Phasenstart („+2,4 % Woche“).

## 2026-10-04 – outreach 0.1.9

**outreach**
- `outreach-copy`: Musterbeispiele in Skill und `marketing-offer.md` auf die Du-Form umgestellt (vorher „für euch erstellt“, „euch das morgen zusende“ – Agenten übernahmen daraus die Ihr-Form).
- `outreach-copy`: Das erste Wort nach `{{ai.hallo}}` schreibt man in jedem Step klein („du hast sicher …“).

## 2026-10-04 – outreach 0.1.8

**outreach**
- `outreach-copy` (Ansprache): `du` an den Ansprechpartner ist ausdrücklich der Standard, auch für Praxen, Finanz und generische Adressen. `team` und `sie` nur auf ausdrücklichen Wunsch – nicht, weil eine alte Vorlage oder Bestandskampagne so schreibt. Mischform „Hallo Max,“ vor „euch“ als Fehler benannt.

## 2026-10-04 – outreach 0.1.7

**outreach**
- Neuer Baustein Routing-Follow-up („bin ich bei dir richtig oder eher bei Anna oder Tom?“): `outreach-copy/references/routing-baustein.md` mit Einsatzfällen, Platz in der Sequenz (Step 4 statt „Dringlichkeit“), Recherche-Ziel, Prompt-Vorlage der Variable `routing` (Fälle mit Namen, Team, Solo) und Erfahrungswerten. `outreach-copy` und `outreach-campaign` verweisen darauf und bieten ihn bei Zielgruppen mit Teams an.

## 2026-10-04 – outreach 0.1.6, datenbeschaffung 0.1.2

**outreach**
- `outreach-import`: Job-Ergebnis richtig beschrieben – `duplicates`, `internalDuplicates`, `do_not_contact_hits` und `errors` sind Listen, berichtet wird ihre Anzahl; `consolidated` erklärt. Import meldet keinen Prozentwert, nur den Status.
- `outreach-import`: realistische Paketgröße im Chat (etwa 100–300 Leads je Aufruf, jeder Lead kostet Kontext); bei mehreren Tausend Zeilen den CSV-Import der App empfehlen und hier nur vorbereiten.

**datenbeschaffung**
- Übergabe an Outreach (`outreach-uebergabe.md`, `listm8-mcp.md`, `listen-qualitaet`): dieselbe Korrektur der Job-Ergebnis-Felder.

## 2026-10-04 – outreach 0.1.5

**outreach** (Live-Ansicht in Claude Code)
- Import-Ergebnis zählt Duplikate wieder: Der Server liefert sie als Liste der betroffenen Zeilen, nicht als Zahl; vorher fiel die Angabe weg.

## 2026-10-04 – outreach 0.1.4

**outreach** (Live-Ansicht in Claude Code)
- Import im Chat als eine Zeile ohne Fortschrittsbalken („Import gestartet · 500 Leads · Fortschritt über dem Prompt“); mehrere auf einmal gestartete Importe werden zu einer Zeile zusammengefasst. Der alte Balken blieb bei 0 %, weil der Import keinen Prozentwert meldet.
- Der Fortschritt steht jetzt im Band über dem Prompt: Status „wartet“/„läuft“ (Prozent nur, wenn der Server einen meldet), danach Ergebnis mit importierten Leads und Duplikaten oder der Fehlergrund; bei Abschluss ein Hinweis. Das Band fragt `get_job_status` alle 10 s, nur solange ein Import läuft.
- `get_job_status` zu anderen Job-Arten (z. B. Recherche) wird nicht als Import gezeigt.

## 2026-10-04 – outreach 0.1.3

**outreach**
- `outreach-copy` (Anrede): Du-Form grüßt mit „Hallo Vorname,“ der Person, der die Versandadresse gehört; bei generischen Adressen (info@, kontakt@ …) mit dem Vornamen des Entscheiders aus der Recherche; ohne klar erkennbare Person nur „Hallo,“ (nie „Hallo zusammen,“ vor du-Text). Sie-Form analog, Fallback „Guten Tag,“.
- `outreach-copy` (Opener): Lob oder anerkennende Beobachtung, getragen von einem konkreten Detail. Bewertungsanker ist eine Paraphrase des Lobs, Anzahl und Sterne nie allein und nie als erste Worte; Stellenanzeige als Erkenntnis über den Betrieb statt „ihr sucht“; zweiter Satz konkret und ohne Vorwegnahme des festen Texts; Fallback ohne unbelegte Behauptung; keine Zuschreibung fremder Leistungen an die angeschriebene Person.
- Beispiele ohne „finde ich spannend“ und Zahl-zuerst-Bewertungsopener; die Aussage „AI-Personalisierung verdoppelt bis verdreifacht die Reply Rate“ ist als Erfahrungswert mit Empfehlung zur Kontrollgruppe formuliert.
- `outreach-copy` (Anrede): Bei mehreren gleichrangigen Inhabern oder Geschäftsführern gilt der empfohlene Ansprechpartner, sonst die erstgenannte Person im Impressum.
- `outreach-copy` (Opener): Ohne Kundenlob sind Projekt/Referenz/Spezialisierung mit einem Detail, Firmengeschichte, Auszeichnungen (ohne Altersgrenze) sowie Lage und Ausstattung erlaubt; ohne konkreten Aufhänger steht der Fallback-Satz statt einer Leistungsliste; Substantive bleiben am Anfang groß.
- `outreach-campaign` (Research-Fokus), `outreach-generate` und `outreach-verify` an die neuen Regeln angepasst.

## 2026-10-04 – datenbeschaffung 0.1.1, outreach 0.1.2

**datenbeschaffung**
- Neu: `datenbeschaffung-setup` (Outreach-Verbindung, Apify-Zugang mit kostenlosem Selbsttest, optional Outscraper, alte Kopien aufräumen) und `datenbeschaffung-update`.

**outreach**
- `outreach-setup` verweist nach der Installation der Datenbeschaffung auf `datenbeschaffung-setup`.

## 0.1.1 – 2026-10-04

**outreach**
- Skills wiederholen Lead-Listen nicht mehr als Tabelle, wenn die Live-Ansicht in Claude Code sie schon als Karte zeigt.

## 0.1.0 – 2026-10-03

Erste Fassung als Marketplace `outreach-plugins` (vorher Skills-Repo `listm8-skills`).

**outreach**
- Plugin mit allen Outreach-Skills, MCP-Verbindung `akquise` (`outreach.akquise.de`) und
  Live-Ansicht für Claude Code (Lead-Vorschau, Band mit laufenden Lead-Runs, `/outreach-runs`).
- Neu: `outreach` (Einstieg), `outreach-setup` (Einrichtung, Aufräumen alter Kopien),
  `outreach-update`.
- `outreach-copy`: Cold-Mail-Copy-Regeln aus der Cold-Mailing-SOP; `outreach-launch`:
  Versand-Vorbereitung und Optimierung.
- Skills passen zum MCP mit 32 Tools; kein Scraping über den MCP, kein Probelauf.

**datenbeschaffung**
- Plugin mit dem Einstieg `datenbeschaffung`, allen Beschaffungswegen (Apify/Outscraper im
  eigenen Konto), Anreicherung, Listen-Qualität und den geteilten Referenzen.
