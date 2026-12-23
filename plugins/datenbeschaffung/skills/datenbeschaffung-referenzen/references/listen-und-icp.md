# Listen und ICP — von der Zielgruppe zur versandfähigen Liste

> Ergänzung zu `icp.md`. Dort stehen Kontrollfrage, ICP-Satz, Anti-ICP, Filter-Dimensionen und
> Trichter-Prinzip; hier steht, was die Liste darüber hinaus versandfähig macht: Grundhaltung,
> Quellen außerhalb der Weg-Skills, Qualitäts-Check, Datenqualität vor dem Import, Sperrliste und
> Volumenplanung. Die Ausführung (Dedup, Verifizierung, 20er-Stichprobe, Import) liegt in
> `listen-qualitaet`.

## Grundhaltung

Die Liste entscheidet über die Obergrenze der Kampagne, die Copy nur über die Ausschöpfung. Wenn du an Anwälte schreibst und dein Produkt ist für Marketingagenturen, hilft keine Optimierung an Betreff, Offer und Opener. Falsche Liste = tote Kampagne.

Deshalb steht der ICP-Filter vor dem Scraping, nicht danach. Und 3.000 saubere Kontakte in der richtigen Branche schlagen 20.000 gescrapte Zeilen ohne Prüfung - jedes Mal.

Hier geht es nicht um „wer ist meine Zielgruppe" - das ist Positionierungsarbeit. Hier geht es um den Schritt danach: aus einer definierten Zielgruppe eine filterbare, verifizierte, qualifizierte Liste machen.

**Ziel:** die vereinbarte Zahl neuer, passender Firmen oder Personen. 3.000 Kontakte sind ein Rechenbeispiel, kein Mindestziel. Für ein Geschenk oder eine persönliche Demo gilt allein `demo-leadliste`: keine Kontoabfrage, kein Import, kein Versand.

## Quellen außerhalb der Weg-Skills

Google Maps (Apify), B2B über Google, Apollo, Store Leads, Plattform-Verkäufer und Outscraper sind
als Weg-Skills abgedeckt (Auswahl: Master, Phase 2). Daneben gibt es Quellen, die der Kunde selbst
bedient:

| Quelle | Am besten für | Kosten |
|:-------|:-------------|:-------|
| **LinkedIn Sales Navigator** | B2B Dienstleister, Agenturen | ab 80 EUR/Monat |
| **myip.ms** | Shopify Shops (kostenlos) | Kostenlos |
| **Fiverr Dienstleister** | Wenn Kunde keine Zeit hat | 50-200 EUR pro Liste |
| **Branchenverzeichnisse** | Spezifische Nischen | Variiert |

**Die Tabelle ist keine Rangfolge.** `datenbeschaffung-quellenstrategie` prüft zuerst in DealSupply, ob die tatsächliche Maps-Kategorie, ein Firmenmerkmal, eine Rolle, ein Anlass oder ähnliche Firmen die Zielgruppe treffen. Nur bei belegter Lücke, ausdrücklichem Quellenwunsch oder ohne DealSupply-Konto extern ergänzen. Beispiel: Der Nachweis einer Shop-Technik ergänzt bekannte Firmen, er macht sie nicht zu neuen Leads. Für Fachverzeichnisse ohne eigenen Weg `datenbeschaffung-individuell` nutzen.

Preise sind ungeprüfte Richtwerte. Vor Kosten den aktuellen Tarif klären, genaue Leistung und harten Gesamtdeckel ausdrücklich bestätigen lassen (`zugriff.md`). Erst mit `datenbeschaffung-pilot` neue passende Firmen, Personen und ergänzte Merkmale getrennt bewerten, dann Menge planen. Herkunft, Datum und Beleg ins CSV bzw. den Begleitnachweis übernehmen (`csv-spalten.md`), keine pauschalen Zusicherungen aus einem Anbieternamen ableiten. Übergabe über `listen-qualitaet`.

## Listen-Qualitäts-Check

- [ ] **Spalten vorhanden:** E-Mail oder eigene Website je Zeile (ab MCP 4.0.0; ältere Server: E-Mail), Firma, Website, Vorname, Nachname (optional: Branche, MA-Größe, Region); Format nach `csv-spalten.md`
- [ ] **E-Mails verifiziert:** Verifier-Schritt in `listen-qualitaet` oder in Instantly (Bounce Rate unter 3 % halten). Adressen, die erst die Recherche der Plattform findet, laufen nicht durch den Verifier. Sie vor der Übertragung nach Instantly prüfen, bei automatischer Übertragung also vor der Freigabe. In DealSupply zeigt `quote_address_check` mit `campaign_id` und den `lead_ids` Menge und Credits, `start_address_check` startet erst nach ausdrücklichem Ja. In der Testphase mit Karte und bei `billing_mode: byok` gibt es diese Prüfung nicht, dann in Instantly prüfen. Ein eigener KI-Schlüssel in einem Credit-Konto sperrt sie nicht
- [ ] **Sperrliste abgeglichen:** Bestandskunden, bereits kontaktierte Leads, Wettbewerber entfernt
- [ ] **ICP-Check:** Stichprobe von 20 Leads manuell prüfen - sind das wirklich potenzielle Kunden? (Schwelle: `listen-qualitaet`, Schritt 4)
- [ ] **Nur geschäftliche Adressen:** keine privaten Postfächer in der Liste

Die Stichprobe ist der wichtigste Punkt. 20 Leads durchklicken kostet 10 Minuten und verhindert, dass 3.000 Mails an die falsche Zielgruppe gehen.

## Datenqualität vor dem Import

| Prüfung | Warum |
|:--------|:------|
| Firmennamen normalisieren (GmbH, e. K., Zusätze entfernen; `companyClean` aus `build_csv.py`) | Sonst steht „Müller Bau GmbH & Co. KG" mitten im Satz. Die Copy nutzt standardmäßig `{{lead.company}}`; wo der Rohname bleibt, hilft der optionale Kurzname `firma` (`outreach-copy`) |
| Vornamen prüfen | Leere, abgekürzte oder vertauschte Vornamen brechen die Anrede (`{{ai.hallo}}` nutzt den Vornamen als Quelle). Leer lassen statt raten |
| Dubletten entfernen | Zwei Mails an dieselbe Firma aus zwei Postfächern wirken wie Spam |
| Rollen-Adressen bewusst behandeln | Bei kleinen Betrieben erreicht info@ oft die Leitung. Den Adresstyp kennzeichnen, nicht als persönliche Adresse ausgeben. |
| Website-Feld prüfen | Eine eigene Website hilft bei der Recherche. Einen Plattformlink separat führen. |

Fehlt eine Website, konkrete Belege aus der Quelle prüfen, etwa eine Rezension oder ein Produkt. Ein solcher Beleg ersetzt weder die nötige Kontaktidentität noch eine geprüfte E-Mail-Adresse.

## Die zentrale Sperrliste

Gleiche jede Liste vor dem Import mit einer zentralen Sperrliste ab. Das passiert nicht von selbst: Der Import in DealSupply erkennt nur Leads, die im Workspace schon gesperrt sind, und je nach Stand des Servers nur an derselben Adresse, Place ID oder genau derselben Website. Eine zweite Person einer gesperrten Firma kann als neuer Lead durchkommen. Was in die Sperrliste gehört:

- Bestandskunden und ehemalige Kunden
- Wettbewerber
- Bereits kontaktierte Leads aus früheren Kampagnen
- **Jeder, der um Abmeldung gebeten hat**

Der letzte Punkt gilt dauerhaft und über alle Kampagnen und Postfächer hinweg, nicht nur für die laufende Aussendung. Wer nach einer Abmeldung weiter angeschrieben wird, klickt auf Spam - und die Beschwerdequote ist der Wert, an dem die Zustellung aller Domains hängt. Ein Lead aus der Kampagne zu nehmen reicht dafür nicht, er muss in die zentrale Liste.
**Eine Sperre in DealSupply stoppt keine laufende Sequenz in Instantly.** Wer dort schon eine Mail bekommen hat, bekommt weitere, bis er in Instantly gestoppt oder entfernt ist. Meldet sich jemand am Telefon oder über ein anderes Postfach ab, deshalb beides sofort erledigen: in Instantly stoppen und in DealSupply auf `do_not_contact` setzen.

Ohne DealSupply ist das die eigene Sperrliste aus dem CRM-Export (`sperrliste.py`) plus die
Blocklist in Instantly, mit Domains statt Adressen bei Firmen (`ohne-dealsupply.md`).

In DealSupply den bestehenden Kontaktstatus im ausgewählten Workspace lesen: `do_not_contact` hart ausschließen, `contacted` nicht erneut einplanen. Bei der Beschaffung keine Status setzen, zurücksetzen oder durch eine neue Adresse umgehen. Vor kostenpflichtiger Anreicherung und vor dem beauftragten Import gegen `export_leads(format="index")` und `check_leads_exist` prüfen (`outreach-uebergabe.md`). Bestandskunden und Wettbewerber, die nie als Lead in DealSupply standen, kennt DealSupply nicht. Sie vor Anreicherung und Import mit `sperrliste.py --crm kunden.csv --in leads.csv --out leads-ohne-sperre.csv` aus der Liste nehmen, das geht auch mit DealSupply-Konto. Query-Ausschlüsse und Anti-ICP helfen zusätzlich, ersetzen den Abgleich aber nicht.

## Volumen richtig planen

Aus 100 Rohzeilen bleiben nach Sperrliste, Prüfung der Adressen und Stichprobe etwa 55
versandbereit (Kaskade aus dem Kurshandbuch, Kap. 9, in `listen-qualitaet`). Und keine Liste nutzen,
die älter als sechs Monate ist (Kap. 2): Nachschub frisch beschaffen.

Bei 300 Mails pro Tag und einer Sequenz mit Entry Mail plus Follow-Ups braucht eine Kampagne dauerhaft Nachschub. Die Liste für die nächste Runde entsteht während der laufenden Kampagne, nicht erst wenn die aktuelle leer ist - sonst entsteht eine Lücke in der Pipeline.

## Das Wichtigste

Filtere aus der Perspektive deines Kunden, nicht deines Produkts. Verifiziere jede Adresse. Prüfe 20 Leads von Hand, bevor 3.000 rausgehen. Und führe eine Sperrliste, die nichts vergisst.
