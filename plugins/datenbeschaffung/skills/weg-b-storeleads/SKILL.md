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
danach übernimmt der Skill den Export und bringt ihn in das Listenformat. Für die
Shop-Liste selbst entstehen keine Apify-Kosten, der Export braucht aber einen bezahlten Tarif bei
StoreLeads. Fehlende Adressen suchen (Schritt 6) und Adressen prüfen (`listen-qualitaet`) kostet extra.

## Schritt 0: Was liefert der Shop-Export zusätzlich?

Für Geschenk oder persönliche Demo an `demo-leadliste` abgeben, kein Import. Sonst über `datenbeschaffung-quellenstrategie` zuerst passende Händler in DealSupply prüfen. Nur bei belegter Merkmalslücke (etwa Plattformwechsel), ausdrücklichem Exportwunsch oder ohne DealSupply-Konto diesen Weg nutzen. Vorhandene Exporte vor einem Neukauf prüfen.

`datenbeschaffung-pilot` vergleicht einen kleinen Ausschnitt mit dem Bestand: neue Betreiber getrennt von ergänzten App-Installationen oder Wechseln zählen. Die echte Unterkategorie, Plattform und Beobachtungsdatum erhalten. Eine fehlende App im Export belegt nicht, dass der Shop sie nicht nutzt.

Tarifbeispiele aus dem Kurs: Pro mit CSV-Export 250 $ monatlich, reiner Oberflächenzugang 75 $. Heutige Exportrechte, Plattformgrenzen, Laufzeit und Folgekosten prüfen. Vor jedem kostenpflichtigen Export oder Zusatzschritt exakten Umfang und harten Gesamtdeckel ausdrücklich bestätigen lassen. Kein Abo abschließen, kein automatischer Folgeexport. Bei einem einzelnen Projekt alternativ `weg-b-ecom-google` für die Sortimentssuche erwägen.

## Schritt 1: Filter für den vereinbarten Shop-Typ

Die folgenden Werte sind Beispiele aus dem Kurs, keine pauschalen Budget- oder Ausschlussregeln.

| Filter | Einstellung | Warum |
|---|---|---|
| Status | **aktiv** | Passwortgeschützte Shops sind im Aufbau und geben ohnehin keine Kontaktdaten her |
| Plattform | im Pro-Plan zwei wählbare (meist Shopify + WooCommerce; Custom Cart möglich) | Vor der Buchung festlegen — der Slot ist begrenzt |
| Land | eine Region je Durchlauf | wie in allen Wegen |
| Geschätzter Monatsumsatz | z. B. ab 50.000 $ | Größenklasse nur bei passendem ICP eingrenzen |
| Domain-Typ | eigene Domain, falls erforderlich | Subdomain und Betreiber prüfen |
| Tags Dropshipping und Print-on-Demand | nach Anti-ICP | z. B. wenn nur Eigenmarken gesucht sind |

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
| Anti-ICP | Kategorien, Technologien oder Geschäftsmodelle nur nach vereinbarten Ausschlüssen filtern |
| Freitext | Volltextsuche nach Begriffen auf der Shop-Website (z. B. Hundezubehör, nachhaltige Mode), wenn die Kategorie zu grob ist |

**UND/ODER im Advanced-Modus** (Button oben links): Mehrere Filter lassen sich dort mit UND und
ODER verknüpfen. Beispiel aus dem Kurs (Kap. 5): Status = Aktiv UND Plattform = Shopify UND
geschätzte monatliche Besuche > 10.000. So entstehen getrennte Listen je Segment, etwa eine je
Anknüpfungspunkt aus Schritt 3, die später in eigene Kampagnen gehen.

## Schritt 3 — Die vier Anknüpfungspunkte, die diesen Weg rechtfertigen

1. **Plattform-Migration** — über „Last Platform Change" Shops finden, die kürzlich gewechselt sind
   (etwa Magento → Shopify). Sie haben offene Baustellen und oft keinen Dienstleister mehr.
2. **Competitor-Takedown** — nach der installierten Konkurrenztechnologie filtern und die eigene
   Lösung dagegenstellen.
3. **Review-Callout** — Shops mit einer Mindestzahl an Bewertungen filtern und die wiederkehrende
   Schwachstelle (Lieferzeit, Retouren) als Aufhänger nutzen.
4. **Tech-Use-Callout** — auf eine fehlende Technologie zielen, etwa Shops ohne TikTok-Ads in einer
   Kategorie, in der alle anderen sie schalten.

Diese Signale sind hier zunächst **Filter**. Ob sie in der Mail auch genannt werden, entscheidet
die Copy und nicht die Datenbeschaffung — `icp.md` warnt aus gutem Grund davor, Trigger unreflektiert
im Text auszubreiten.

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
nachhaltige Hundesnacks“), Plattform („ihr seid auf Shopify“), fehlende Technologie („Google Ads,
aber noch keine TikTok Ads“), eine Kundenbewertung zitieren und Saisonalität (vor Black Friday,
Weihnachtsgeschäft, Sommersaison). Dem Nutzer sagen, welche davon als Spalte mitkommen und welche
er beim Ansehen der Shops selbst notiert.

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

- **Exportrechte fehlen:** vor der Filterarbeit prüfen, ob der aktuelle Tarif die gewünschte Auswahl und die nötigen Felder exportieren kann.
- **Status-Filter vergessen:** Shops im Aufbau getrennt behandeln.
- **Budget unterstellt:** Aus Geschäftsmodell, Subdomain oder Umsatzschätzung kein verfügbares Budget ableiten.
- **Umsatz und Traffic sind Schätzwerte.** Sie taugen zum Sortieren und Filtern, nicht als
  Tatsachenbehauptung in der Mail.
- **Zwei Plattform-Slots** im Pro-Plan: vor der Buchung festlegen, welche zwei es sein sollen.
