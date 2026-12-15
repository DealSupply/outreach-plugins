---
name: kontaktseiten-fallback
description: Fallback-Baustein des Datenbeschaffungs-Pakets: fills the remaining email and phone gaps by crawling contact pages (/kontakt, /contact, /impressum, /pages/kontakt …) for rows an Impressum run could not resolve; typical cases are non-DACH domains and modern onepagers. With DealSupply optional since MCP 4.0.0 (leads with an own website may be imported without email and the platform's research looks for the address); without DealSupply the last way to give a row an address. Invoked by weg-* skills or after impressum-enrichment; never triggered directly by the user.
---

# Kontaktseiten-Fallback — die zweite Runde

Ein Impressum-Actor liest die Impressumsseite. Viele Websites führen E-Mail und Telefon aber nur
auf einer separaten Kontaktseite — oder haben gar kein Impressum, weil sie nicht der deutschen
Impressumspflicht unterliegen. Dieser Baustein crawlt gezielt die typischen Kontaktseiten-Pfade
und füllt **ausschließlich leere Zellen**. Alles, was schon in der CSV steht, bleibt unberührt.
Bei Geschenk oder persönlicher Demo an `demo-leadliste` zurückgeben, kein Import. Sonst zuerst mit `datenbeschaffung-quellenstrategie` prüfen, ob die Recherche in DealSupply die Kontaktseite bereits abdeckt. Extern nur bei belegter Lücke, ausdrücklichem Wunsch oder ohne Konto. Vor der Menge in `datenbeschaffung-pilot` offene, nicht gesperrte Domains testen. Zusätzliche geschäftliche E-Mails und Rufnummern getrennt zählen. Eine Telefonzentrale ersetzt keine E-Mail. Die ergänzte CSV geht an `listen-qualitaet`.

Was zu erwarten ist: Nach einem Impressum-Lauf bringt die zweite Runde laut Kurshandbuch
typischerweise 5 bis 15 % zusätzliche Treffer (Kap. 10). Hinter einem Maps-Lauf mit
Kontaktanreicherung war es im eigenen Test deutlich weniger (1 von 28, `apify-actors.md`).

## Wann dieser Baustein NICHT genommen wird

Die wichtigste Regel steht am Anfang, weil sie am häufigsten verletzt wird:

- **Nicht für die Erstanreicherung in DACH.** Eine frische DACH-Domain-Liste läuft immer zuerst durch
  `impressum-enrichment` — direkt, in einem Batch. Der Umweg über den Kontaktseiten-Fallback
  kostet Zeit (jeder Poll ist ein zusätzlicher Schritt) und liefert weniger Felder: keine
  Entscheider, keine Rollen, kein HRB, keine USt-Id.
- **Nicht für DACH-Domains, die noch keinen Impressum-Lauf hatten.** Erst Impressum, dann die Lücke.
- **Nicht bei kleinen Restmengen.** Bleiben nach dem Impressum-Lauf nur eine Handvoll Zeilen
  offen, ist ein Apify-Lauf zu teuer: mit DealSupply die Lücke akzeptieren (Trichter-Prinzip), ohne
  DealSupply die Seiten kostenlos selbst öffnen (Schritt 1).
- **Mit DealSupply meist nicht nötig ab MCP 4.0.0, wenn die Liste klein ist:** Zeilen mit eigener
  Website dürfen ohne E-Mail importiert werden, die Recherche liest dann selbst Kontakt- und
  Impressumsseite. Entscheidung nach `../datenbeschaffung-referenzen/references/datenumfang.md`,
  Abschnitt „Die Kontaktlücke“. Ohne DealSupply gibt es diese Recherche nicht: Was hier keine
  Adresse bekommt, fällt aus der Liste.

Passend ist er genau dann: **Internationale Websites ohne Impressum** (nach Inhalt und Firmensitz prüfen, nicht anhand der Domainendung; Grenzen in `../datenbeschaffung-referenzen/references/ausserhalb-dach.md`),
**moderne Onepager und Baukasten-Seiten**, deren Kontaktdaten nur im Kontaktbereich stehen, und
Zeilen, die der Impressum-Actor ohne Ergebnis zurückgegeben hat.

## Schritt 1 — Lücke messen

Die angereicherte CSV auswerten, bevor Geld ausgegeben wird: Wie viele Zeilen haben keine E-Mail,
wie viele keine Telefonnummer? Beide Zahlen dem Nutzer nennen. Sind es weniger als ~20 Zeilen,
lohnt kein Apify-Lauf (Mindestdeckel des Actors, `apify-actors.md`):

- Mit DealSupply ab Server 4.0.0: die Lücke ohne Anreicherung an die Recherche geben (Zeilen mit
  eigener Website), sonst Lücke akzeptieren.
- Ohne DealSupply: die Seiten selbst öffnen (Pfade aus Schritt 2), sofern der Abruf nachweislich kostenlos ist. Sonst erst Schritt 3 anwenden. Funde wie in Schritt 5 zurückschreiben, `quelle` um
  `+kontaktseiten-selbst` ergänzen; sie sind ungeprüft und laufen durch die Prüfung der Adressen.

Danach zurück an den rufenden Weg-Skill.

## Schritt 2 — Kontaktseiten-URLs bauen

Je Lücken-Zeile die üblichen Pfade auf der Root-Domain erzeugen:

```
/kontakt  /kontakt/  /contact  /impressum  /pages/kontakt  /ueber-uns
```

Sechs Pfade je Zeile ist der bewährte Schnitt — mehr Pfade erhöhen die Kosten linear und die
Ausbeute kaum. Für Shopify-Shops lohnt `/pages/contact` zusätzlich, für englischsprachige Seiten
`/contact-us`.

## Schritt 3 — Kosten nennen, Deckel setzen

Kalkulation je Test und Folgelauf: maximale Zahl verschiedener URLs × aktueller Seitenpreis plus Startgebühr und Extras. Tarif und harte Begrenzung beim Anbieter prüfen (`../datenbeschaffung-referenzen/references/zugriff.md`).
Betrag nennen, ausdrückliche Bestätigung genau dieses Umfangs abwarten, harten Deckel setzen. Ohne
diesen Schritt kein Lauf.

## Schritt 4 — Crawlen (ein Batch)

Actor: **Primär aus `../datenbeschaffung-referenzen/references/apify-actors.md`** — für die reine E-Mail- und
Telefon-Lücke ist der Kontaktdaten-Extraktor aus der Impressum-Kategorie (Fallback B) der
passende Eintrag. Fehlt ein passender Actor, den konkreten Sonderfall an `datenbeschaffung-individuell` geben.

Alle URLs in EINEM Lauf, Crawl-Tiefe 0 (nur die genannten Seiten, kein Weiterlaufen), Seitenlimit
gleich der Anzahl der URLs. Der schnelle HTML-Modus reicht; der JS-Rendering-Modus ist teurer und
kommt erst in Schritt 6 zum Zug.

## Schritt 5 — Zurückschreiben

Treffer über die Root-Domain zurück in die vorhandene Roh-CSV mergen. Zwei Regeln:

1. **Nur leere Zellen füllen.** Ein Wert aus dem Impressum schlägt einen Regex-Fund von einer
   Kontaktseite immer.
2. **Herkunft mitschreiben.** `quelle` um `+kontaktseiten` ergänzen und `hinweis` um
   `kontaktseiten-fallback` — die Qualitätsstufe behandelt diese Adressen strenger, weil sie
   nicht validiert sind.

Das CSV-Format bleibt exakt `../datenbeschaffung-referenzen/references/csv-spalten.md`; neue Spalten entstehen hier keine.
Gewinn berichten: wie viele E-Mails und Telefonnummern dazugekommen sind, wie viele Zeilen weiter
leer bleiben, und das mit den 5 bis 15 % aus dem Kurs vergleichen. Ohne DealSupply fallen die
Zeilen, die leer bleiben, aus der Liste: die Zahl nennen.

## Schritt 6 — Cloudflare-geschützte Adressen (optional)

Meldet der Lauf verschleierte E-Mail-Adressen, für diese URLs einen separaten Test mit regulärer Browserdarstellung anbieten. Erst nach ausdrücklicher Bestätigung von Umfang, Preis und eigenem Deckel ausführen. Bleibt der Zugriff gesperrt, die Lücke offen ausweisen.

## Schritt 7 — Übergabe

Zurück an den rufenden Weg-Skill und von dort an `listen-qualitaet` — immer, ohne Ausnahme.
Diesem Baustein gehört kein Qualitäts-Urteil und keine Übergabe; er verifiziert auch keine
Adressen, das passiert in der Qualitätsstufe.

## Bekannte Fallen

- **Regex-Funde sind ungeprüft.** Von Kontaktseiten kommen auch Datenschutzbeauftragte,
  Agentur- und Webmaster-Adressen mit. Markieren statt aussortieren — die Qualitätsstufe entscheidet.
- **404 ist kein Fehler.** Nicht jede Domain hat `/kontakt`; die Zeile bleibt einfach leer.
  Kein Neustart, keine zusätzlichen Pfade hinterherschieben.
- **Tröpfeln kostet.** Ein Lauf mit allen URLs, nicht zehn Läufe mit je fünf.
- **Datenschutz einmal erwähnen:** Impressums- und Kontaktdaten sind öffentlich, für die
  Marketing-Nutzung gilt trotzdem die DSGVO.
