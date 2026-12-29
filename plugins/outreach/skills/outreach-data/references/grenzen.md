# Ehrliche Grenzen: was DealSupply heute nicht liefert

Stand der Messungen vom Dezember 2026. Den Stand von heute nennt `get_data_catalog_guide` unter `gaps`. Sag eine Grenze, bevor Geld fließt, und biete den nächsten brauchbaren Ausschnitt an. Will der Nutzer genau das, was fehlt, biete nach der Melde-Regel aus `outreach` an, es als Wunsch an DealSupply zu melden.

| Der Nutzer will … | Stand | Was du anbietest |
|---|---|---|
| **Alle Shops mit einem bestimmten Shop-System** | Keine vollständige Liste belegt. Für Shopify, Shopware und WooCommerce gibt es eine begrenzte Kandidatensuche. | Siehe „Shop-System“ in `rezepte.md`. Bei Deutschland den Länderfilter nutzen. Ob der Shop passt, prüft die Kampagne. Alternativ nach Sortiment suchen oder eine mitgebrachte Liste importieren (`outreach-import`). |
| **Technik einer bekannten Website als Spalte** (Tracking, CRM, Baukasten) | Die Einzelabfrage war teuer und unzuverlässig. Die Suche nach Domains zu einer Technik belegt nicht die Abdeckung einer vorhandenen Liste. | Erst vorhandene Belege prüfen, dann bei Bedarf an einer Domain proben. Trägt es nicht, ein Merkmal nehmen, das auf der Seite steht. |
| **Firmen ohne Tracking, Shop oder Karriereseite** | Leer nach „Websites prüfen“ heißt „nicht erkannt“, nie „hat die Firma nicht“. Am häufigsten beim Tracking: Viele Websites laden es erst später, etwa nach der Zustimmung zu Cookies. | Nur gefundene Werte als Beleg nehmen. Leere Zellen nie als „ohne Pixel“ oder „ohne Shop“ ausgeben, aussortieren oder so ansprechen. |
| **Betriebe mit alter Website** | Selten und nur zum Teil erkennbar. In einer Stichprobe war es etwa jede fünfzehnte Website, für 60 Treffer bräuchte es also rund 900 Betriebe | Vor der Bestellung sagen. Filter „alte Website“ der Kartensuche (`outreach-leads-finden`, „Alte Websites“), er ist sehr eng und kostet nur bei Treffern. Eine Tempo-Note sagt nichts über das Alter: Die ältesten Seiten hatten die besten Noten |
| **Käufer auf Amazon** | Weder Produkt noch Rezension oder Rang belegen, wer gekauft hat. | Keine Käufer erfinden. Vielleicht genügt ein anderes Merkmal, etwa Händler derselben Produkte: den Wechsel vorher abstimmen. |
| **Verkäufer auf eBay** | Produktdetails können Hinweise zum Verkäufer geben. Keine vollständige Händlerliste belegt. | Erst eine kleine Produktprobe anbieten. Händler von Marke trennen und über Betreiberseite und Impressum bestätigen. |
| **Verkäufer auf Etsy mit Verkaufszahl** | Nur über einen Umweg: Die Produktsuche nennt Shops, die Verkaufszahl steht nicht im Treffer und muss je Shop-Seite geprüft werden. Vollständig ist das nicht | Shops über die Produktsuche, dann eine kleine Auswahl einzeln prüfen. Vor der Menge sagen, was eine Zeile kostet |
| **Händler und Marken auf Amazon mit der Firma dahinter** | Nur, wenn die Marktplatzquellen für das Konto offen sind. Ein Teil lässt sich keiner Firma zuordnen. | Nennt `search_data_tools` keine Quelle: absagen, einen Ersatz vorschlagen (Marken mit eigenem Onlineshop) und fragen, bevor du etwas suchst oder anlegst. Sonst Weg „Amazon-Händler“ in `rezepte.md`: Produkt, Händler, Profil, eigene Website, Impressum. Mit fünf Händlern beginnen. |
| **Alle Firmen einer Art in einer Region, vollständig** (etwa alle Softwarefirmen einer Stadt) | Keine Quelle erhebt eine Region vollständig. Filter nach Stadt taugen in Firmendaten kaum | Eine gute Liste ohne Anspruch auf Vollständigkeit: mehrere Wege kombinieren (`find_companies`, Firmensuche des Katalogs, Stellensuche), Sitz über das Impressum prüfen. Sagen, dass Firmen fehlen können |
| **Verlässliche Mitarbeiterzahl kleiner Betriebe** | Fehlt oft oder ist geschätzt. In einer Messung hatten 30 von 100 kleinen Betrieben überhaupt eine Angabe | Die Suche „Firmendaten“ füllt, was es gibt. Fehlt sie, bleibt sie „unbekannt“, aussortiert wird deshalb nicht |
| **Handynummer einer Person** | Nur, wenn die Tabelle die Spalte „Direkte Nummer“ hat und das Angebot sie nennt. Auch dann findet sich oft keine. Die Suche „Telefon“ findet die Nummer der Firma, oft eine Zentrale | Ablauf: „Direkte Nummer“ in `listenqualitaet.md`. Fehlt die Spalte: vor dem Preis sagen, dass es die Suche in diesem Konto nicht gibt, keinen Termin nennen. Eine Mobilnummer im Impressum ist die Nummer der Firma |
| **Shops nach Umsatz, Besucherzahl oder installierter App** | Geht nicht. Keine Quelle filtert danach | Nach Sortiment, Land oder Shop-System suchen. Vorher sagen, dass Größe und Reichweite offen bleiben |
| **Zimmerzahl, Umsatz, Zahl der Standorte und ähnliche Kennzahlen** | Nur belegbar, wenn sie auf der Website stehen | Seite lesen und mit Quelle in eine eigene Spalte schreiben. Sonst leer lassen und sagen |
| **Berater und Coaches über LinkedIn-Profile** | Die Profilsuche des Katalogs trug in der Messung kaum | Personensuche von „Leads finden“, ergänzend Google-Suche und Impressum |
| **Coaches mit engem Followerband** | Geht, aber unwirtschaftlich: Die meisten Profile fallen aus dem Band | Das Band weiter fassen oder die Menge senken. Kosten je passendem Profil vorher nennen |
| **Werbung bei Google, LinkedIn oder TikTok mit Anzeigentext** | Nur Einzelquellen, teils ohne Text. Für Meta gibt es einen Sammelweg | Meta-Werbebibliothek nehmen, wo sie passt. Sonst an einer Firma proben |
| **Kartensuche mit freiem Suchbegriff** | „Leads finden“ sucht nach Branchen, nicht nach freien Wörtern | Zuerst drei bis fünf verwandte Branchen, je Gewerk eine eigene Suche, und aussortieren. Passt keine Branche, gibt es im Katalog eine Kartensuche mit freiem Begriff: `serpapi.google-maps`. Ein Abruf kostet rund 3 Credits, mehr als ohne Angabe erlaubt ist, deshalb `max_credits` 3 setzen. Den heutigen Preis nennt `get_data_tool`, vor dem Ja je Abruf und für alle Orte zusammen sagen. Andere Kartensuchen des Katalogs reservieren teils ein Vielfaches davon. Ergänzend Google-Suche mit Begriff und Ort |
| **Name des Chefs bei jedem Handwerksbetrieb** | Bei örtlichen Betrieben steht seltener ein Name bereit als bei Agenturen oder Softwarefirmen | Die Suche „Ansprechpartner“ liest zuerst das Impressum und kostet nur bei einem Fund. Vorher sagen, dass Lücken bleiben |
| **Ziele außerhalb des deutschsprachigen Raums** | Die Abdeckung hängt von der Suche ab | Länderfilter des Standardwegs prüfen. Sonst Katalog, kleine Probe, Kontaktseite statt Impressum (`suchbegriffe.md`) |

## Quellen, die antworten, aber selten zu einer deutschen Firmenliste führen

Test vom 26.12.2026 mit kleinen Stichproben. Diese Quellen sind nutzbar. Sag den Satz, bevor du den Preis nennst, und biete den besseren Weg an. Will der Nutzer die Quelle trotzdem, nimm sie.

| Quelle | Was du dem Nutzer sagst | Was du anbietest |
|---|---|---|
| **TikTok Shop** | „Ich finde dort Produkte und Shopnamen, aber oft nicht die Firma dahinter. In unserem Test ließ sich nur einer von fünf Shops einer deutschen Firma zuordnen.“ | Händler auf Amazon (`rezepte.md`) oder Marken mit eigenem Onlineshop |
| **Etsy** | „Ich finde dort Angebote und Shopnamen, aber kein Land. In unserem Test wirkten 12 von 93 Shops deutschsprachig, und bei keinem der fünf geprüften fanden wir die Firma.“ | Werkstätten und Läden über die Kartensuche, wenn es nicht Etsy sein muss |
| **Glassdoor** | „Das hilft bei Firmen, die du schon hast, nicht beim Finden neuer. In unserem Test kam bei 6 von 20 deutschen Firmen eine Bewertung aus den letzten zwei Jahren.“ | Offene Stellen als Anlass. Keine gelieferte Bewertung heißt „unbekannt“, nicht „keine vorhanden“ |
| **Creator-Suche** | „Ich kann nach Thema, Land und Followern suchen, aber der Sitz ist damit nicht belegt. In unserem Test passten 6 von 14 Profilen, sicher war der Sitz bei keinem.“ | Profilsuche auf Instagram, danach Website und Impressum. Zuerst wenige Profile holen, jedes kostet |
| **G2** | „Damit finde ich Softwareanbieter, mit deutschen Suchwörtern auch viele deutschsprachige. Texte von Nutzern gibt es nur bei einem Teil der Programme.“ | Mit deutschen Wörtern suchen („Zeiterfassung“). Die Kategorien zeigten fast nur Anbieter aus den USA. Sitz am Impressum prüfen |

**Shopname zu Firma nie ohne zweiten Beleg übernehmen.** Das gilt für jeden Marktplatz, für Programmnamen und Profile. Ein gleicher oder ähnlicher Name reicht nicht: Im Test stimmten bei 20 Shops und Programmen nur 8 Zuordnungen, 6 führten zu einer fremden Firma. Als zweiter Beleg zählt eines davon:

- Anschrift oder Ort aus dem Profil steht auch im Impressum.
- Dasselbe Produkt oder dieselbe Marke steht auf der Website.
- Das Profil verlinkt die Website, oder die Website verlinkt das Profil.

Fehlt er, heißt die Firma „offen“: Namen und Link getrennt nennen, keine Website eintragen, nichts ergänzen lassen.

## Konto mit eigenem KI-Schlüssel

Ein Konto mit `billing_mode: byok` zahlt die KI mit eigenem Schlüssel und hat keine Credits. Dort gehen weder „Leads finden“ noch der Datenkatalog (`byok_account`). Den Wegweiser `get_data_catalog_guide` kann es lesen, aber nichts abrufen.

Was du anbietest:

- Eine eigene Datei importieren (`outreach-import`), vorher bereinigen nach `listenqualitaet.md`. Der Import kostet nichts.
- Mit der gemeinsamen Tabelle arbeiten, wenn das Konto sie hat: lesen, eintragen, als Datei ausgeben, auch zum Telefonieren. „Websites prüfen“ ist kostenlos und geht auch hier. Alle anderen Suchen der Tabelle brauchen Credits.
- Bei bestehender Kampagne kann die Recherche Kontaktadressen suchen. Vorher nach `outreach-pipeline` Laufart und zusätzliche Kosten klären. Kein Fund ist garantiert.
- Die Zielgruppe trotzdem sauber fassen (Schritt 1 des Skills) und die Suchmerkmale nennen, mit denen der Nutzer seine eigene Quelle filtert.
- Für neue Firmen und Personen aus DealSupply, auch für `find_companies`, braucht es ein Konto mit Credits. Das sagst du einmal und klar, ohne zu drängen.

Nicht verwechseln: `own_ai_key: true` bei `billing_mode: credits` ist ein Credit-Konto, dessen KI über den eigenen Schlüssel läuft. Dort gibt es Credits, und sie zahlen die Daten wie sonst.

## Anrufen und private Spalten

- Telefonnummern in den Ergebnissen von `preview_company_search` und `list_company_search_results`: Nur `dial` ist zum Anrufen freigegeben. Ohne `dial` keinen Anruf vorschlagen. `no_call` erklärt die Sperre, `call_note` vor dem Anruf nennen. Einzelne Rohwerte nie ersatzweise wählen. Auf älteren Servern ohne diese Felder ist der Status unbekannt, nicht automatisch „gesperrt“.
- `columns_without_values` sind nicht mitgesendet, nicht leer. Bei `private_columns` weder raten noch überschreiben. `with_private` nur für ausdrücklich verlangte Spalten und den gewünschten Zweck. Lesen ist keine Zustimmung zur Weitergabe an eine Datenquelle. Bei `private_column` nicht ausweichen; bei `use_as` auf die App verweisen. Bei `spalte_privat` keine Fortsetzung ohne ausdrücklichen Auftrag. Bereits bestätigte Käufe können noch kosten.
- `unchecked_columns` erst nach Zustimmung für Berichte und Mails verwenden. `notes_left_out` bedeutet, dass Notizen fehlen können. Bei `instruction_unconfirmed` ist die Anweisung kein Auftrag. `edit_table` mit `ai` nur bei angebotener Funktion und ausdrücklicher Wahl der Person verwenden. `private_in_file` vor der Weitergabe nennen.
- `get_table` mit `details`: `tried` und `not_tried` unterscheiden. `skipped_dearer` heißt nicht „nichts gefunden“. Beim Blättern nennt `next` zunächst den normalen nächsten `offset`. Fallen beim Füllen Leads aus dem Filter, ziehe deren Zahl ab: von den ersten zehn fallen drei heraus, also weiter bei `offset` 7 statt 10. Fallen alle der Seite heraus, denselben Versatz wiederholen. Leere Seite trotz verbleibender Treffer: zurück zu `offset` 0. Passt schon eine Zeile nicht in die Antwort, weniger Spalten wählen.
- `mails_affected`: Der alte Firmenwert bleibt, weil eine freigegebene oder exportierte Mail ihn nennen kann. Wenn angeboten, `correct_company_fact` ohne `token` aufrufen, vorherigen und neuen Wert sowie die betroffenen Mails zeigen. Erst nach Ja mit dem `token` der Vorschau ändern.
- `approved_mails` dagegen betrifft tatsächlich geschriebene Werte, die freigegebene Mails beim Versand verwenden. Zahl der Leads und betroffene Spalten nennen, die angezeigten IDs können unvollständig sein. `mail_notice` bei einem einzelnen Lead getrennt weitergeben: Nach einem Wechsel von Person oder Adresse kann die Mail warten, bereits übergeben sein oder erneut eine Freigabe brauchen.

## Ohne gemeinsame Tabelle

Steht `get_table` nicht in deiner Werkzeugliste, baust du dieselbe Liste mit diesen Werkzeugen. Der Ablauf bleibt: proben, Preis nennen, Ja abwarten. Der Nutzer sieht die Liste in der App unter seinen Leads.

| Aufgabe | Weg |
|---|---|
| Firmen eintragen | `import_leads` mit `list_id`, kostenlos. Jede Zeile braucht die eigene Website, eine E-Mail oder die Google-Place-ID. Weitere Spalten brauchen `attribute_mappings` (`outreach-import`) |
| Liste lesen | `get_list` blättert durch die Leads, `export_leads` mit `list_id` bringt auch Telefon und Name |
| Werte nachtragen | Am besten gleich beim Import als Spalte. Danach `bulk_set_lead_attributes` mit den `lead_ids`, die denselben Wert bekommen. Es kann vorhandene Werte ersetzen: vorher lesen. `write_lead_details` geht nur für Leads einer Kampagne. In Mails den Schlüssel nehmen, den die Antwort nennt, nie einen erratenen |
| Telefon | Die Kartensuche bringt es meist mit. Wenn beide Werkzeuge da sind: In einer Kampagne `quote_phone_search` für die Firmennummer, nicht die Durchwahl. Beim neuen Tarif kostet nur eine neue Nummer von Google, nicht Website, Bestand oder Fehlversuch. Preis und Höchstbetrag nennen, nach dem Ja `start_phone_search` mit `quote_hash` und derselben Auswahl. Bei `quote_changed` neu fragen |
| Ansprechpartner | Personensuche mit den Domains der Firmen (`outreach-personensuche`), oder die Recherche der Kampagne |
| E-Mail zu einer Person | Personen aus der Personensuche: `quote_people_email_search`. Alle anderen: das E-Mail-Power-up der Kampagne (`outreach-pipeline`) |
| Unpassende Firma herausnehmen | Geht hier nicht. Im Bericht mit Grund nennen, nie dafür `delete_leads` nehmen |
| Datei, auch zum Telefonieren | `export_leads` mit `list_id`. Nur `dial` in die Anrufspalte, nie `phoneNumber` oder `phoneE164` als Ersatz. Den Grund aus `noCall` erklären, `callNote` mitgeben. Fehlt `dial`, keinen Rohwert übernehmen. Auf älteren Servern zusätzlich im selben Workspace ohne `list_id` alle Seiten mit `contact_status` `do_not_contact` abgleichen: Diese Leads und jeden anderen weglassen, bei dem irgendeine Nummer gleich ist, auch die von Ansprechpartnern. 040 1234567 und +49 40 1234567 sind dieselbe. Ohne gesicherte Freigabe gib keine Datei zum Telefonieren heraus und sag warum |

Eine Spalte wie Follower oder Zimmerzahl gibt es auf diesem Weg nur, wenn du den Wert belegen und eintragen kannst. Mit Datenkatalog geht mehr: nächster Abschnitt.

## Datenkatalog ohne gemeinsame Tabelle

`apply_data_tool` holt auch hier eine Angabe je Lead einer Liste, etwa Follower (`datenkatalog.md`, letzter Abschnitt). Passende Treffer einer Websuche trägst du mit `import_leads` und `list_id` ein.

## Datenkatalog nicht freigeschaltet

Steht `search_data_tools` nicht in deiner Werkzeugliste, biete keine Katalogabrufe an. Es bleiben die Wege von „Leads finden“, die Suchen der Tabelle (wenn `quote_table_fill` da ist) und der Import. Ohne Katalog fehlen: Websuche, Seiten und Verzeichnisse lesen, Werbebibliothek, bundesweite Stellensuche, Profile in Netzwerken, Marktplätze und die Prüfung einzelner Adressen. Adressen prüft dann nur eine Kampagne (`quote_address_check`).

Was trotzdem geht: Die Recherche der Kampagne liest die Website jedes Leads und sucht die Kontaktadresse. Die E-Mail-Suche der Personensuche findet Adressen zu Personen. Die Kartensuche bringt auf Wunsch Rezensionstexte mit. Sag dem Nutzer, was sein Konto heute kann, und versprich nicht, wann der Katalog kommt.

## Export aus der Tabelle

```json
{"tool": "export_table", "arguments": {"table": "list:12", "selection": {"all": true}, "purpose": "calling"}}
```

- **So heißen sie:** „Export zum Telefonieren“, „Tabelle als Datei“, „Zum Anschreiben“, „Für dein CRM“. „Anrufliste“ meint den ersten.
- Der Export zum Telefonieren enthält Firma, Ansprechpartner, Position, Telefon, Art der Nummer und einen Satz, wie man anruft. Leads ohne Nummer und gesperrte fehlen: Nenne die Zahlen aus `left_out`.
- `get_lead_export(export_id)` nur bei `pending` nach einigen Sekunden wieder abfragen. Bei `ready` die `download_url` aus dem Start zeigen (24 Stunden ab Start). Bei `failed` anhalten und den Grund aus `error` nennen. Bei `expired` oder `export_not_found` nicht weiter abfragen. Neuen Export nur anbieten, nicht automatisch starten.
- Er kommt als Excel, `writing` und `for_crm` als CSV. Ohne `purpose` kommt die Tabelle, wie sie zu sehen ist. `writing` ist für ein Versandwerkzeug, `for_crm` für ein CRM, beide nicht für eine Kampagne.
- Bei `writing` frühere Empfänger (`in_earlier_file`) nur auf Wunsch per `include_earlier` einschließen. Mailtexte: `outreach-export`.

## Fremde Dateien

Eine Liste aus einer eigenen Quelle (alter Export, Messeverzeichnis, gekaufte Liste) bleibt ein Import: `outreach-import`, vorher bereinigen nach `listenqualitaet.md`. Der Skill beschafft solche Dateien nicht selbst und bedient keine fremden Konten des Nutzers.
