# Kosten — belegte Größenordnungen

> zuletzt geprüft: **2026-10-11** (Google Maps) bzw. **2026-08-19** (übrige) · GOLD-Tier · Quelle: echte Läufe (SHK Köln/Düsseldorf, Elektro Stuttgart).
> Die Kosten fallen beim Anbieter (Apify/Outscraper) auf dem Konto des Kunden an, nicht in DealSupply.
> Regel: Vor JEDEM kostenpflichtigen Lauf die erwarteten Kosten aus dieser Tabelle kalkulieren
> und dem Nutzer nennen. Jeder Lauf bekommt einen harten Deckel (`maxTotalChargeUsd`) und die ausdrückliche Freigabe des Nutzers.
>
> **Was „GOLD-Tier" heißt:** Apify staffelt die Pay-per-Event-Preise nach Konto-Tier
> (FREE/BRONZE/SILVER/GOLD — abhängig vom Monatsumsatz). Diese Tabelle nennt GOLD-Preise;
> **Im kostenlosen Plan kostet Google Maps etwa das Doppelte bis knapp Dreifache, das Prüfen von Adressen ein
> Vielfaches** (Tabellen unten). Bei der Pflicht-Kostennennung für einen Neukunden deshalb dazusagen:
> „Die Zahlen gelten für die höchste Preisstufe. Dein Konto zahlt mehr, im kostenlosen Plan deutlich mehr.
> Deine Stufe steht in der Apify-Konsole unter Billing.“ Dann mit der Stufe des Kunden rechnen.

## Belegte Ist-Kosten

| Schritt | Kosten real | Beleg |
|---|---|---|
| 440 Maps-Places (Köln) inkl. Kontakt-Anreicherung + 2 Filter | ~1,60 $ (≈ 0,0036 $/Place) | Lauf 19.08.2026 |
| 50 Maps-Places (vortex, Düsseldorf) inkl. Kontakte | 0,084 $ (≈ 0,0017 $/Place) | Lauf 19.08.2026 |
| 15 Maps-Places (Elektro Stuttgart) inkl. Kontakte + 2 Filter, ohne Rezensionen | 0,054 $ (0,0036 $/Place) | Lauf 11.10.2026 |
| dieselben mit den 10 neuesten Rezensionen (85 geliefert) | 0,092 $ (0,0061 $/Place): + 0,00105 $/Place Ortsdetails, + 0,00026 $/Rezension | Lauf 11.10.2026 |
| 1.000 SERP-Treffer (scraperlink) | 0,05 $ | Lauf 19.08.2026 |
| Impressum je erfolgreicher Domain (winningsolutions) | 0,0076 $ + 0,04 $ Startgebühr je Lauf | Lauf 19.08.2026 |
| Impressum je Domain (haketa, Fallback) | 0,0017 $ | Lauf 19.08.2026 |
| E-Mail-Verifizierung | 0,0006 $/Adresse | Metadaten 19.08.2026 |
| LinkedIn Short-Profil | 0,002 $ (bei voller Suchseite) | Lauf 19.08.2026 |

## Daumenregeln für die Vorab-Kalkulation

| Vorhaben | Größenordnung |
|---|---|
| Pilot (eine Stadt, ~30 bis 50 Ergebnisse, Weg C mit Rezensionen) | **0,20 bis 0,30 $** (kostenloser Plan: bis ~0,65 $) |
| Eine Großstadt komplett, Weg C (300–500 Places, Kontakte, Filter) | **1–2 $**, mit Rezensionen **2–3 $** |
| 1.000 versandfertige Leads Weg C (Scrape + Impressum-Lücke + Verify) | **5–8 $** |
| SERP-Discovery für eine Nische DACH-weit (Wege A/B) | **unter 1 $** |
| 500 LinkedIn-Profile Full | **~1,60 $** |
| SaaS einer Großstadt, alle Größen (Weg F) | **2,50 bis 4 $** |
| SaaS DACH, 11 bis 200 Mitarbeiter (Weg F) | **etwa 20 $** |

## Was Kosten unnötig treibt (vermeiden)

1. **Bekannte Leads erneut anreichern** → Vorab-Abgleich fahren (`outreach-uebergabe.md`, dedup.py) —
   der Bestand wird VOR der Anreicherung abgezogen, nicht danach.
2. **Portale im Impressum-Lauf** → `domainBlacklist` aus `noise-domains.md` setzen; Portale werden
   sonst voll berechnet.
3. **Tröpfel-Läufe beim Impressum-Actor** → 0,04 $ Startgebühr je Lauf: Batches fahren.
4. **Filter stapeln ohne Not** (Maps) → jeder Filter kostet je Place extra; nur `withWebsite` +
   `skipClosedPlaces` sind fast immer ihr Geld wert.
5. **Freie LinkedIn-Queries** → ⅔ Noise = ⅔ verbranntes Geld; strukturierte Filter nutzen.
6. **Zusätze des Maps-Actors, die die Plattform übernimmt** → Business-Leads-Anreicherung
   (Entscheider, 0,004 $/Lead) und E-Mail-Verifizierung im Actor (0,002 $/Adresse) aus lassen;
   Ansprechpartner findet die Recherche, verifiziert wird günstiger in `listen-qualitaet`
   (`datenumfang.md`).

## Preisstufen am Beispiel Google Maps (Stand 2026-10-11)

| Ereignis | FREE | BRONZE | SILVER | GOLD |
|---|---|---|---|---|
| Place | 0,004 $ | 0,003 $ | 0,002 $ | 0,0015 $ |
| Filter je Place | 0,001 $ | 0,001 $ | 0,00075 $ | 0,000525 $ |
| Kontaktanreicherung je Place | 0,002 $ | 0,002 $ | 0,0015 $ | 0,00105 $ |
| Ortsdetails je Place (fällt mit Rezensionen an) | 0,002 $ | 0,002 $ | 0,0015 $ | 0,00105 $ |
| Rezension | 0,0005 $ | 0,0005 $ | 0,00037 $ | 0,00026 $ |

Im kostenlosen Plan kostet ein Place mit zwei Filtern, Kontakten und rund sechs Rezensionen etwa
0,013 $, also gut doppelt so viel wie bei GOLD. Bewertung und Anzahl sind in jeder Stufe im
Place-Preis enthalten; Rezensions-Stichworte nur mit den Ortsdetails (fallen mit Rezensionen an).

## Weitere belegte Kosten (11.10.2026, GOLD)

| Schritt | Kosten | Beleg |
|---|---|---|
| Maps mit Rezensionen, 50 Places, ohne Datumsgrenze | 0,333 $ (0,0067 $/Place, 387 Rezensionen) | SHK Karlsruhe |
| Maps mit Rezensionen der letzten 18 Monate, 50 Places | 0,275 $ (0,0055 $/Place, 167 Rezensionen) | Dach Freiburg |
| Maps ohne Rezensionen, 40 Places | 0,143 $ (0,0036 $/Place) | Maschinenbau BW |
| LinkedIn-Firmensuche Full, 40 Firmen | 0,12 $ | Maschinenbau BW |
| LinkedIn-Personensuche Short, 50 Profile | 0,10 $ (2 Suchseiten) | Coaches BW |
| B2B-Datenbank `peakydev`, 100 Leads (Minimum) | 0,22 $ | Maschinenbau BW |
| LinkedIn-Firmensuche Short, Hamburg Branche Software komplett (1.427 Firmen, 4 Größenklassen) | 1,36 $ | SaaS Hamburg, 14.10.2026 |
| LinkedIn-Firmendetails, 387 bzw. 514 Firmen | 1,16 $ bzw. 1,54 $ | SaaS Hamburg, Berlin/München |
| LinkedIn-Zählung eines Segments (`maxItems: 1`) | 0,0015 $ | 14.10.2026 |
| Website-Suche über SERP, 116 Firmen | 0,057 $ | Startbase-Stichprobe |
| OMR Reviews (alle 14.023 Produkte), Startbase, `sitz_check.py` | 0 $ | lokal, ohne Apify |
| Impressum haketa, 40 Domains | 0,068 $ | LinkedIn-Firmen |
| Instagram Hashtag-Beiträge 50 / Profile 27 | 0,075 $ / 0,043 $ | Coaches |
| E-Mail-Verifizierung 200 Adressen | 0,12 $ | GOLD; **im kostenlosen Plan 20 $** |

**Preisfalle im kostenlosen Apify-Plan:** Einige Zusätze kosten dort ein Vielfaches: der Verifier
0,10 $ je Adresse (GOLD 0,0006 $), Business-Leads und E-Mail-Verifizierung im Maps- und
Kontakt-Actor 0,10 $ je Treffer. Bei Kunden im kostenlosen Plan diese Schritte nur mit genanntem
Preis und kleiner Menge; die Preisstufe steht in der Apify-Konsole unter Billing.
`datenbeschaffung-setup` sagt das gleich zu Beginn.

## Richtwerte aus dem Kurshandbuch (Stand 19.08.2026)

Aus dem Kurshandbuch „Datenbeschaffung“. Es sind Kurs-Richtwerte, keine eigenen Messungen dieses
Plugins: Wo oben ein belegter Ist-Wert steht, gilt der. Vor jedem Lauf mit dem Actor-Preis rechnen.

| Vorhaben | Richtwert | Kapitel |
|---|---|---|
| B2B über Google, eine Branche DACH-weit (800 bis 1.200 Leads) mit Impressum | 3 bis 6 $ | 4 |
| Shops über Google: eine Nischen-Suche / DACH komplett / 500 Shops mit Impressum | ca. 0,02 $ / ca. 1,60 $ / 4 bis 5 $ | 5 |
| Coaches je 1.000 Leads: Google B2B / LinkedIn / Google-Website B2C / Google-Instagram / Hashtag | 10 bis 15 $ / 5 bis 10 $ / 10 bis 15 $ / 5 bis 8 $ / 3 bis 5 $ | 7 |
| Plattform-Verkäufer je 100 / 500 / 1.000 Seller: Amazon | ca. 0,40 $ / 2 $ / 4 $ | 8 |
| dieselben: Etsy | ca. 0,50 $ / 2,50 $ / 5 $ | 8 |
| dieselben: eBay | ca. 0,60 $ / 3 $ / 6 $ | 8 |
| Impressum je 100 / 200 / 500 URLs | 0,50 bis 0,70 $ / 1 bis 1,50 $ / 2,50 bis 3,50 $ | 10 |
| Kontaktseiten-Fallback je URL ohne E-Mail oder Telefon | 0,001 bis 0,002 $ | 10 |
| Waterfall bei 2.000 Leads im Monat: nur E-Mails / mit Mobilnummern | ca. 104 $ / 500 bis über 1.000 $ | 10 |
