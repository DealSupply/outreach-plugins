---
name: weg-b-storeleads
description: Weg B des Datenbeschaffungs-Pakets, consulting-only path — StoreLeads filter strategy for e-commerce target lists (technology, revenue and traffic filters, CSV export). This skill advises and processes the user's export; it never scrapes. Invoked by the datenbeschaffung master; never triggered directly by the user.
---

# Weg B (StoreLeads) — Beratung statt Scrape

StoreLeads ist eine fertige Datenbank für Onlineshops (Shopify, WooCommerce, Shopware, Magento und
weitere) mit über 13 Millionen aktiven Stores. Was sie liefert, bekommt kein Scrape zusammen:
installierte Apps, eingesetzte Technologien, geschätzter Umsatz und Traffic, Plattform-Wechsel-
Historie, Social-Profile, Kontaktdaten.

**Dieser Skill scrapt nicht.** Er berät zur Filterstrategie, der Nutzer exportiert selbst, und
danach übernimmt der Skill den Export und bringt ihn in das Listenformat. Es entstehen keine
Apify-Kosten.

## Schritt 0 — Die Geldfrage zuerst, vor jeder Filterarbeit

Der Export als CSV ist **nur im Pro-Plan zu 250 $/Monat** enthalten. Der günstigere Plan (75 $)
erlaubt ausschließlich die Nutzung der Oberfläche — er ist ein Nachschlagewerk, für Leadlisten
wertlos. Deshalb:

- **Empfehlen nur, wenn E-Commerce die dauerhafte Zielgruppe des Kunden ist.** Ein einmaliges
  E-Com-Projekt rechtfertigt die 250 $ nicht — dann `weg-b-ecom-google` nehmen.
- Zwei Sparvarianten aus dem Kurs: (a) Abo einen Monat laufen lassen, alles exportieren, kündigen
  und alle drei bis vier Monate wiederholen; (b) jemanden mit eigenem Zugang beauftragen, rund
  50 $ je Liste — günstiger, aber unflexibel, weil das Nachschärfen der Filter jedes Mal über
  Dritte läuft.
- Die Entscheidung ausdrücklich bestätigen lassen. Erst danach beginnt die Filterarbeit.

## Schritt 1 — Pflichtfilter (ohne die ist jede Liste unbrauchbar)

| Filter | Einstellung | Warum |
|---|---|---|
| Status | **aktiv** | Passwortgeschützte Shops sind im Aufbau und geben ohnehin keine Kontaktdaten her |
| Plattform | im Pro-Plan zwei wählbare (meist Shopify + WooCommerce; Custom Cart möglich) | Vor der Buchung festlegen — der Slot ist begrenzt |
| Land | eine Region je Durchlauf | wie in allen Wegen |
| Geschätzter Monatsumsatz | **mindestens 50.000 $** | sortiert Hobby-Shops aus |
| Domain-Typ | **eigene Domain** | Eine Shopify-Subdomain deutet auf geringes Budget hin (Kurshandbuch Kap. 5) |
| Tags Dropshipping und Print-on-Demand | **ausschließen** | Diese Shops haben meistens kein Budget für zusätzliche Dienstleistungen (Kap. 5) |

Größenkorridor je nach Angebot: 50.000–200.000 $ trifft kleinere, gut erreichbare Shops;
100.000–5 Mio. $ die etablierten Marken mit längerem Entscheidungsweg. Für den Erstkontakt ist der
kleinere Korridor meist der bessere.

## Schritt 2 — ICP in die Datenbank-Dimensionen übersetzen

Nach `../datenbeschaffung-referenzen/references/icp.md`, hier mit den Feldern, die es nur in dieser Datenbank gibt:

| ICP-Dimension | Filter in StoreLeads |
|---|---|
| Branche | Kategorie und Unterkategorie (hunderte, z. B. Sporting Goods, Health/Nutrition/Supplements) |
| Größe | geschätzter Monatsumsatz, Traffic, Mitarbeiterzahl, Produktanzahl |
| Region | Land, Stadt |
| Trigger | installierte Apps, eingesetzte Technologien, Plattform-Wechsel-Historie, Review-Zahlen |
| Anti-ICP | Kategorien und Technologien ausschließen, Dropshipping und Print-on-Demand immer |
| Freitext | Volltextsuche nach Begriffen auf der Shop-Website (z. B. Hundezubehör, nachhaltige Mode), wenn die Kategorie zu grob ist |

**UND/ODER im Advanced-Modus** (Button oben links): Mehrere Filter lassen sich dort mit UND und
ODER verknüpfen. Beispiel aus dem Kurs (Kap. 5): Status = Aktiv UND Plattform = Shopify UND
geschätzte monatliche Besuche > 10.000. So entstehen getrennte Listen je Segment, etwa eine je
Anknüpfungspunkt aus Schritt 3, die später in eigene Kampagnen gehen.

## Schritt 3 — Die vier Anknüpfungspunkte, die diesen Weg rechtfertigen

1. **Plattform-Migration** — über „Last Platform Change" Shops finden, die kürzlich gewechselt sind
   (etwa Magento → Shopify). Sie haben offene Baustellen und oft keinen Dienstleister mehr.
2. **Competitor-Takedown** — nach der installierten Konkurrenztechnologie filtern, um Shops zu
   finden, für die die eigene Lösung passt.
3. **Review-Callout** — Shops mit einer Mindestzahl an Bewertungen filtern.
4. **Tech-Use-Callout** — Shops ohne eine bestimmte Technologie filtern, etwa ohne TikTok-Ads in
   einer Kategorie, in der alle anderen sie schalten.

Diese Signale sind **Filter**, kein Aufhänger für die Mail. Eine Schwachstelle des Shops (fehlende
Technologie, Lieferzeit, Retouren aus den Bewertungen) oder die Technik eines Konkurrenten wird in
der Mail nicht genannt: Kritik am Betrieb ist kein Türöffner, und die Copy-Regeln der App
(`get_copy_rules`) gelten. Was in die Mail kommt, entscheidet die Copy, nicht die
Datenbeschaffung (`icp.md`).

## Schritt 4 — Export

Im Export-Dialog die Felder auswählen, die die Liste wirklich braucht: Domain, Kategorie, Stadt,
Land, E-Mail, Telefon, Mitarbeiterzahl, geschätzter Monatsumsatz, Plattform, installierte Apps,
Social-Profile. Vorher ein Sample ziehen und ansehen.

Ehrlich einordnen: Die gelieferten Adressen sind überwiegend Service- und Info-Adressen des Shops.
**Persönliche Entscheider-Adressen sind nicht dabei.** Für den Import reicht die Info-Adresse; die
persönliche Adresse sucht mit DealSupply die Recherche der Plattform.

## Schritt 5 — Roh-CSV bauen

Den Export in das eine Format aus `csv-spalten.md` überführen: Zeilen als JSON mit den generischen
Schlüsseln (`email`, `company`, `website`/`domain`, `phone`, `city`, `kategorie`) ablegen, dann

```
python3 ../datenbeschaffung-referenzen/scripts/build_csv.py --in storeleads.json \
  --quelle "storeleads <datum>" --land <de|at|ch> --out leads-<nische>-<region>-<datum>.csv
```

Zusatzspalten behalten: `plattform`, `umsatz_geschaetzt`, `apps`, `instagram_url`, `linkedin_url` —
sie sind der Personalisierungs-Stoff dieses Wegs. Stehen eingesetzte Technologien und der letzte
Plattformwechsel im Export, per `--keep technologien,plattform_wechsel` mitnehmen: Sie tragen den
Tech-Use-Callout und die Plattform-Migration aus Schritt 3.

**Personalisierungs-Hebel** (Kap. 5, Übersicht in
`../datenbeschaffung-referenzen/references/personalisierung.md`): Sortiment („spezialisiert auf
nachhaltige Hundesnacks“), Plattform („ihr seid auf Shopify“), eine Kundenbewertung zitieren und
Saisonalität (vor Black Friday, Weihnachtsgeschäft, Sommersaison). Eine fehlende Technologie ist
ein Filter für die Liste, kein Satz in der Mail (Schritt 3). Dem Nutzer sagen, welche davon als
Spalte mitkommen und welche er beim Ansehen der Shops selbst notiert.

## Schritt 6 — Anreicherung

Rollen-Adressen sind erlaubt (Trichter-Prinzip); Geschäftsführer und persönliche Adresse findet
mit DealSupply die Recherche der Plattform. `impressum-enrichment` optional, nur für Shops ganz
ohne Adresse und nur für die Adresse; ab MCP 4.0.0 kann die Recherche auch diese Adresse auf der
Shop-Website suchen (Entscheidung nach `datenumfang.md`, „Die Kontaktlücke“).
`enrichment-waterfall` erst nach der Recherche und nur für die Spitze der Liste.

**Ohne DealSupply:** Den Namen des Geschäftsführers liefert StoreLeads selten (Kap. 5).
`impressum-enrichment` deshalb für alle Shops ohne Adresse (Pflicht) und, auf Wunsch und mit
genannten Kosten, auch für Shops mit Info-Adresse, damit der Name für die Anrede dazukommt
(`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

## Schritt 7 — Übergabe

An `listen-qualitaet` — immer, ohne Ausnahme.

## Bekannte Fallen

- **Filterarbeit vor der Plan-Entscheidung.** Ohne Pro-Plan gibt es keinen Export; die schönste
  Trefferliste bleibt dann in der Oberfläche stehen.
- **Status-Filter vergessen** → Shops im Aufbau ohne Kontaktdaten in der Liste.
- **Dropshipping und Print-on-Demand nicht ausgeschlossen** → Shops ohne Budget für Dienstleister.
- **Umsatzuntergrenze vergessen** → Hobby-Shops ohne Budget.
- **Umsatz und Traffic sind Schätzwerte.** Sie taugen zum Sortieren und Filtern, nicht als
  Tatsachenbehauptung in der Mail.
- **Zwei Plattform-Slots** im Pro-Plan: vor der Buchung festlegen, welche zwei es sein sollen.
