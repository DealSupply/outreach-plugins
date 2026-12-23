---
name: outscraper-bulk
description: Stufe 2 des Datenbeschaffungs-Pakets — Google-Maps-Massenabruf über Outscraper (eigenes Konto, manueller Weg mit CSV und Import) für sehr große Volumina (>10.000 Leads, ganze Länder), bei denen 12–24 Stunden Laufzeit akzeptabel sind. Nie die erste Wahl; die Apify-Wege liefern in Minuten. Wird vom Datenbeschaffungs-Master geladen, nie direkt vom Nutzer ausgelöst.
---

# Outscraper-Bulk — die zweite Stufe für sehr große Volumina

> ## ⚠️ Laufzeit: 12–24 Stunden je Job
> Das ist keine Ausnahme, das ist der Normalfall. Deshalb ist dieser Weg **nie die erste Wahl**:
> `weg-c-local-maps` liefert dieselbe Datenart über Apify in Minuten. Outscraper lohnt erst, wenn
> ein Lauf mehrere Bundesländer oder Kantone in einem Rutsch abräumen soll und der Nutzer die
> Wartezeit ausdrücklich akzeptiert. Diese Warnung gehört ungefragt in den ersten Satz, bevor irgendein Job startet.

**Volumen allein ist kein Grund für einen Anbieterwechsel.** Bei Geschenk oder persönlicher Demo sofort an `demo-leadliste` abgeben, kein Import. Sonst zuerst mit `datenbeschaffung-quellenstrategie` in DealSupply die erreichbaren Gebiete und einzelnen Maps-Kategorien prüfen. Outscraper nur bei belegter Abdeckungslücke, ausdrücklichem Wunsch oder ohne DealSupply-Konto. Über 10.000 Leads sind eine Größenordnung zum Vergleichen, kein Startsignal.

## Pilot vor dem Flächenjob

1. `datenbeschaffung-pilot` erhält je tatsächlicher Kategorie eine repräsentative Teilregion. Vorhandene DealSupply- oder Apify-Proben nutzen, nicht eigens einen zweiten Anbieter beauftragen. Sie ersetzen keinen Nachweis für Outscrapers Kategorien und Datenqualität.
2. Erst einen kleinen, gedeckelten Ausschnitt beim gewählten Anbieter testen. Vor jedem bezahlten Schritt einschließlich Test den aktuellen Tarif, Region, Kategorie, Zahl der Orte, Extras und harten Gesamtdeckel samt Teilbeträgen ausdrücklich bestätigen lassen. Ohne durchsetzbare Obergrenze kein Job.
3. Standorte über `place_id` abgleichen, dann zusätzliche passende Firmen, E-Mail-Quote und Kosten pro neuer Firma ausweisen. Bei schwacher Passung oder hoher Überschneidung stoppen. Erst nach separater Mengenentscheidung den Flächenjob für genau diese Kategorie planen.

## Zugang (nicht Apify)

Outscraper ist ein eigener Anbieter mit eigenem Konto und eigenem Schlüssel. Aus `../datenbeschaffung-referenzen/references/zugriff.md` gelten die Kostenregeln, nicht die Apify-Parameter. Gebraucht wird ein `OUTSCRAPER_API_KEY`; Jobs laufen gegen `POST /tasks` mit dem Header
`X-API-KEY`, der Status über `GET /requests/{id}`.

Drei Regeln, die sonst Arbeit kosten:

1. **`"ui": true` in jedem Job.** Ohne dieses Feld erscheint der Job nicht im Web-Dashboard
   (app.outscraper.com/tasks) — und das Dashboard ist bei 12–24 h die einzige brauchbare
   Kontrollfläche.
2. **Nicht durchgehend pollen.** Kurz nach dem Start einmal den Status prüfen, dann das Dashboard.
3. **Ergebnisse sind nur ~2 Stunden nach Abschluss über die API abrufbar**, im Dashboard länger.
   Wer nachts fertig wird, holt die Datei morgens aus dem Dashboard — nicht per API.

## Schritt 1 — Kategorien statt Freitext

Wie bei Weg C gilt: **eine geprüfte Google-Maps-Kategorie, nie Freitext.** Englische Kategorien treffen nicht immer,
dann das deutsche Wort testen (`weg-c-local-maps`, Schritt 1). Freitext liefert
erfahrungsgemäß rund 85 % Müll. `language: "de"` sorgt trotzdem für deutsche Ergebnisfelder.

Erfahrungswerte aus echten Läufen (E-Mail-Rate = Anteil mit Adresse im Rohergebnis):

| Kategorie | Menge | E-Mail-Rate | Bewertung |
|---|---|---|---|
| `medical spa` | hoch | ~70 % | Kern-Kategorie Beauty/Medical |
| `skin care clinic` | mittel | ~75 % | spezialisiert, sehr gute Qualität |
| `plastic surgeon` / `cosmetic surgeon` | niedrig | ~80 % | Premium-Leads, untereinander stark überlappend |
| `beauty salon` | sehr hoch | ~65 % | breit, gute Ausbeute |
| `medical clinic` | hoch | ~60 % | viele Allgemeinmediziner — nur mit Anti-ICP |
| `internet marketing service` | hoch | ~70 % | Marketing/SEO |
| `financial consultant` | hoch | ~65 % | breite Finanz-Kategorie |
| `doctor` | sehr hoch | ~50 % | **vermeiden** — zu breit, frisst das Limit |
| `restaurant` | extrem hoch | — | nur mit enger Region, sonst Massen-Beifang |
| `plumber` | hoch | niedrig | Handwerk hat oft keine E-Mail hinterlegt |

Faustregeln: 3–5 verwandte Kategorien liefern bessere Listen als 20; sich stark überlappende
Kategorien (`plastic surgeon` + `cosmetic surgeon`) erzeugen vor allem Duplikate; `exactMatch: true`
reduziert Müll, funktioniert aber nur mit offiziellen Google-Kategorien. Neue gemessene
Kategorie-Werte gehören mit Datum nach `../datenbeschaffung-referenzen/references/erfahrungswerte.md`.

## Schritt 2 — Job bauen

Der Job ist eine JSON-Konfiguration für `google_maps_service_v2`. Die Regeln, die den Unterschied
machen:

- **Eine beim Anbieter bestätigte Kategorie je Job.** Beispiele oben vorab prüfen. Die zurückgegebene `category` getrennt vom Suchbegriff erhalten.
- **Ein Land je Job.** `region` und die `locations` müssen zusammenpassen; Länder mischen macht
  Dedup und CSV-Split kaputt.
- **`ui: true`** (siehe oben).
- `locations` im Format `"<Land>><Region>"`, z. B. `CH>Kanton Zürich`, `DE>Bayern`, `AT>Wien` —
  Regionen des Ziellandes, nicht Städte.
- `enrichments: ["contacts_n_leads", "emails_validator_service"]` nur wenn beide Extras ausdrücklich enthalten sind. Ohne Validator Schritt 4 überspringen, Adressen als ungeprüft an `listen-qualitaet` geben.
- `limit` und `organizationsPerQueryLimit` begrenzen die Treffermenge. Nur wenn daraus auch für alle Extras ein garantierter Höchstpreis folgt oder der Anbieter ein hartes Geldlimit durchsetzt, ist das Budget gesichert.
- `dropDuplicates: "true"`, `useZipCodes: true` für tiefere Abdeckung.
- `ignoreWithoutEmails: false` lassen: aussortiert wird später mechanisch, nicht beim Scrape
  (Trichter-Prinzip).

Kosten je Lauf vorab beim Anbieter kalkulieren und dem Nutzer nennen — die Kostenfreigabe des
Masters gilt auch hier, obwohl `kosten.md` nur Apify-Preise belegt. Der Job läuft im eigenen
Outscraper-Konto des Kunden; gestartet wird nur nach ausdrücklicher Freigabe genau dieses Umfangs. Ohne DealSupply (Modus vom Master) ersetzt die eigene Sperrliste den Vorab-Abgleich, jede Zeile braucht am Ende eine Adresse, und wo hier steht, dass die Recherche die Adresse sucht, schließen `impressum-enrichment` bzw. `kontaktseiten-fallback` die Lücke (`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

## Schritt 3 — Ergebnis holen

Nach Abschluss die Datei aus dem Dashboard laden (XLSX oder CSV). **Keine Ablage-Struktur im Repo, kein
Scrape-Log, keine Tracking-Datei pflegen** — die Herkunft und der Bestand leben in der App
(`../datenbeschaffung-referenzen/references/outreach-uebergabe.md`, `create_list` mit `source`). Wer wissen will, was schon
gescrapt wurde, fragt die Listen der App ab (`list_lists`, `get_list`, `export_leads(format="index")`), nicht eine Markdown-Datei.

## Schritt 4 — SMTP-Status filtern (der eine harte Filter)

Die Spalte `email.emails_validator.status` entscheidet:

| Status | Aktion |
|---|---|
| `RECEIVING` | **behalten** — Server nimmt Mail an |
| `UNKNOWN` | Adresse entfernen (Catch-All, Timeout) |
| `INVALID` | Adresse entfernen |
| `BLACKLISTED` | Adresse entfernen |
| leer | keine Adresse |

Ab MCP 4.0.0 bleibt eine Zeile ohne (brauchbare) Adresse erhalten, wenn sie eine eigene
Website hat: Die Recherche sucht dann die Adresse; nur Zeilen ohne eigene Website fliegen raus.
Auf älteren Servern fällt jede Zeile ohne `RECEIVING`-Adresse weg.

Erfahrungswert der Verteilung: **~71 % RECEIVING, ~15 % INVALID, ~13 % UNKNOWN.** Auf älteren
Servern fällt hier also gut ein Viertel des Rohergebnisses weg; ab 4.0.0 entsprechend weniger
(nur Zeilen ohne eigene Website). Die Zahl vorher nennen, sonst wirkt die fertige Liste überraschend
klein. `UNKNOWN` ist bewusst kein Grenzfall: Catch-All-Adressen treiben die Bounce-Rate, und die
Zustellbarkeit der Domain ist wertvoller als der einzelne Lead.

Wo Alt-Dateien noch `email_1`/`email_2`/`email_3` statt `email` enthalten (Format vor März 2025):
`email_1` in `email` überführen, den zugehörigen Validator-Status mitnehmen, Rest verwerfen.

## Schritt 5 — Roh-CSV bauen

Spalten-Zuordnung: `name` → `company`, `email` → `email`, `site` → `website`, `phone` →
`phoneNumber`, `city` → `city`, `category` → `kategorie`. `rating`, `reviews` (bei Outscraper die
Anzahl) und `place_id` übernimmt `build_csv.py` selbst als Google-Spalten. Rezensionstexte liefert
der Maps-Job nicht; Outscraper lädt sie nur getrennt über die `place_id` nach (eigene Kosten). Bei
Massenläufen deshalb ohne Texte importieren. Mit DealSupply die Texte nicht extra kaufen: Ein
Server-Lauf mit Recherche liest die Google-Bewertungen selbst. Das ist im Preis enthalten, solange
das Power-up Google-Bewertungen in der Kampagne an ist. Im Abo-Lauf und ohne DealSupply passiert das
nicht. Das im Bericht sagen. Danach in das
eine Format bringen:

```
python3 ../datenbeschaffung-referenzen/scripts/build_csv.py --in outscraper.json \
  --quelle "outscraper:google_maps_service_v2 <datum>" --land <de|at|ch> --keep email_status \
  --out leads-<nische>-<region>-<datum>.csv
```

Vorher `email.emails_validator.status` als `email_status` in die JSON übernehmen und nach Schritt 4 filtern. `RECEIVING` gilt als
geprüft. Ohne die Spalte weiß `listen-qualitaet` nichts von der Prüfung und lässt dieselben Adressen noch einmal bezahlt prüfen.

Den Abgleich mit dem Bestand macht `../datenbeschaffung-referenzen/scripts/dedup.py`, nicht von Hand. Doppelte zwischen
noch nicht importierten Läufen findet es nicht: Dateien zusammenführen und noch einmal durch `build_csv.py` schicken.
Der Index bringt höchstens 10.000 Leads je Abruf. Steht `remaining` über 0, mit `offset` weiterladen
und alle Seiten in eine Indexdatei zusammenführen. Sonst fehlen im Abgleich bekannte Leads und Sperren.

**Personalisierungs-Hebel** wie bei Weg C: Bewertung, Rezension, Region (`../datenbeschaffung-referenzen/references/personalisierung.md`).

## Schritt 6 — Übergabe

An `listen-qualitaet` — immer, ohne Ausnahme: Qualitätsstufe und Import (Oberfläche oder
`import_leads` mit `create_list`/`list_id`, höchstens 10.000 Leads je Aufruf, bei Flächen-Läufen
also in mehreren Blöcken). Diesem Skill gehört kein Qualitäts-Urteil und keine Übergabe.

## Bekannte Fallen

- **Job gestartet, aber unsichtbar** → `ui: true` vergessen. Der Job läuft trotzdem; die Request-ID
  aus der Startantwort ist dann der einzige Zugriff.
- **Ergebnis weg** → die 2-Stunden-Frist der API verstrichen. Immer aus dem Dashboard laden.
- **Riesige Rohdatei, kleine Liste** → normal: SMTP-Filter (~29 %) und Bestand-Abgleich ziehen
  zusammen deutlich ab. Beide Stufen im Bericht getrennt ausweisen.
- **Spaltenzahl schwankt** je nach Job-Alter (94–158 Spalten) — nie auf Spaltenpositionen verlassen.
