# Ehrliche Grenzen: was DealSupply heute nicht liefert

Stand der Messungen vom Dezember 2026. Den Stand von heute nennt `get_data_catalog_guide` unter `gaps`. Sag eine Grenze, bevor Geld fließt, und biete den nächsten brauchbaren Ausschnitt an. Will der Nutzer genau das, was fehlt, biete nach der Melde-Regel aus `outreach` an, es als Wunsch an DealSupply zu melden.

| Der Nutzer will … | Stand | Was du anbietest |
|---|---|---|
| **Alle Shops mit einem bestimmten Shop-System** | Keine vollständige Liste belegt. Der Katalog liefert keine Liste nach Shop-System, und die Abfrage der Technik einer Website war in den Messungen teuer und unzuverlässig | Kostenloser Versuch, nicht gemessen: `find_companies` ohne Satz, mit den Filtern `technologies` (zum Beispiel `shopify`) und `countries`, und die Treffer an wenigen Shop-Seiten nachprüfen. Sonst Shops nach ihrem Angebot suchen (Google-Suche des Katalogs) und auf der Seite nachsehen, ob das System erkennbar ist. Hat der Nutzer eine Liste aus eigener Quelle: importieren (`outreach-import`) |
| **Technik einer Website als Spalte** (Tracking, CRM, Baukasten) | Nur über Einzelquellen, teuer und unzuverlässig. Kein Weg für eine ganze Liste | Erst an einer Domain proben. Trägt es nicht, ein Merkmal nehmen, das auf der Seite steht |
| **Verkäufer auf eBay** | Kein Weg zu einer Liste von Verkäufern | Kennt der Nutzer Firmennamen, die Websites dazu suchen. Sonst Händler über ihr Angebot und ihre eigene Website finden |
| **Verkäufer auf Etsy mit Verkaufszahl** | Nur über einen Umweg: Die Produktsuche nennt Shops, die Verkaufszahl steht nicht im Treffer und muss je Shop-Seite geprüft werden. Vollständig ist das nicht | Shops über die Produktsuche, dann eine kleine Auswahl einzeln prüfen. Vor der Menge sagen, was eine Zeile kostet |
| **Marken auf Amazon mit der Firma dahinter** | Geht, eingeschränkt. Der Treffer nennt weder Verkäufer noch Firma; rund ein Drittel der Marken ließ sich zuordnen, für ein Mehrfaches der üblichen Kosten | Produktsuche, Marke aus dem Titel, Firma über Firmenprofil und Impressum, in kleiner Menge. Die Signal-Suche über die Verbindung kennt heute nur Stellenanzeigen und Werbung; nennt der Wegweiser der App einen Signal-Weg für Marktplätze, den zuerst prüfen |
| **Alle Firmen einer Art in einer Region, vollständig** (etwa alle Softwarefirmen einer Stadt) | Keine Quelle erhebt eine Region vollständig. Filter nach Stadt taugen in Firmendaten kaum | Eine gute Liste ohne Anspruch auf Vollständigkeit: mehrere Wege kombinieren (`find_companies`, Firmensuche des Katalogs, Stellensuche), Sitz über das Impressum prüfen. Sagen, dass Firmen fehlen können |
| **Verlässliche Mitarbeiterzahl kleiner Betriebe** | Größen kommen als Band und fehlen für Kleinbetriebe meist. Zwei Quellen widersprechen sich oft | Als Hinweis nutzen, nicht als Filter. Näherung über die Zahl der Bewertungen oder die Teamseite der Website, mit dem Vermerk „nicht belegt“ |
| **Zimmerzahl, Umsatz, Zahl der Standorte und ähnliche Kennzahlen** | Nicht belegbar, außer sie stehen auf der Website | Die Seite lesen, wenn es wenige Firmen sind. Sonst als „unbekannt“ führen |
| **Berater und Coaches über LinkedIn-Profile** | Die Profilsuche des Katalogs trug in der Messung kaum | Personensuche von „Leads finden“, ergänzend Google-Suche und Impressum |
| **Coaches mit engem Followerband** | Geht, aber unwirtschaftlich: Die meisten Profile fallen aus dem Band | Das Band weiter fassen oder die Menge senken. Kosten je passendem Profil vorher nennen |
| **Werbung bei Google, LinkedIn oder TikTok mit Anzeigentext** | Nur Einzelquellen, teils ohne Text. Für Meta gibt es einen Sammelweg | Meta-Werbebibliothek nehmen, wo sie passt. Sonst an einer Firma proben |
| **Sehr große Kartenmengen in einem Zug** | Der Katalog liefert bis zu 100 Betriebe je Suchbegriff, ohne Blättern | Kartensuche von „Leads finden“ Gebiet für Gebiet, mit Budget je Gebiet |
| **Ziele außerhalb des deutschsprachigen Raums** | Die Wege von „Leads finden“ sind für Deutschland, Österreich und die Schweiz gebaut. Für andere Länder gibt es den Katalog, aber keine eigenen Messwerte | Katalog, kleine Probe, Kontaktseite statt Impressum (`suchbegriffe.md`) |

## Konto mit eigenem KI-Schlüssel

Ein Konto mit `billing_mode: byok` zahlt die KI mit eigenem Schlüssel und hat keine Credits. Dort gehen weder „Leads finden“ noch der Datenkatalog (`byok_account`). Den Wegweiser `get_data_catalog_guide` kann es lesen, aber nichts abrufen.

Was du anbietest:

- Eine eigene Datei importieren (`outreach-import`), vorher bereinigen nach `listenqualitaet.md`. Der Import kostet nichts.
- Leads mit Website brauchen keine Adresse aus einer Suche: Die Recherche der Kampagne sucht die Kontaktadresse auf der Website, im Abo-Lauf ohne Credits.
- Die Zielgruppe trotzdem sauber fassen (Schritt 1 des Skills) und die Suchmerkmale nennen, mit denen der Nutzer seine eigene Quelle filtert.
- Für alles andere braucht es ein Konto mit Credits. Das sagst du einmal und klar, ohne zu drängen.

Nicht verwechseln: `own_ai_key: true` bei `billing_mode: credits` ist ein Credit-Konto, dessen KI über den eigenen Schlüssel läuft. Dort gibt es Credits, und sie zahlen die Daten wie sonst.

## Datenkatalog nicht freigeschaltet

Steht `search_data_tools` nicht in der Tool-Liste, hat das Konto den Datenkatalog nicht. Dann gibt es die Wege von „Leads finden“ und den Import. Es entfallen die Datenquellen des Katalogs: Spalten über ein Katalog-Werkzeug ergänzen, Seiten und Impressen über den Katalog lesen, Werbebibliothek und Stellensuche des Katalogs, Profile in Netzwerken, Marktplätze, die Kartensuche mit freiem Suchbegriff. Es bleiben: die Signal-Suche von „Leads finden“ für Firmen, die werben oder einstellen (wenn das Konto sie hat), und eigene Spalten über den Import oder `bulk_set_lead_attributes`.

Was trotzdem geht: Die Recherche der Kampagne liest die Website jedes Leads und sucht die Kontaktadresse. Die E-Mail-Suche der Personensuche findet Adressen zu Personen. Die Kartensuche bringt auf Wunsch Rezensionstexte mit. Sag dem Nutzer, was sein Konto heute kann, und versprich nicht, wann der Katalog kommt.

## Fremde Dateien

Eine Liste aus einer eigenen Quelle (alter Export, Messeverzeichnis, gekaufte Liste) bleibt ein Import: `outreach-import`, vorher bereinigen nach `listenqualitaet.md`. Der Skill beschafft solche Dateien nicht selbst und bedient keine fremden Konten des Nutzers.
