# Aus der Wahl eine wiederverwendbare Vorlage machen

Muster jederzeit zeigen. Der persönliche Skill ist freiwillig. Nur der Kampagnenabschluss darf ihn bei einer in DealSupply startklaren Kampagne einmal anbieten. Ein lokaler Plan reicht nicht. Nach Zustimmung eine erste Fassung zeigen und Feedback zur Richtung abwarten. Erst nach Bestätigung die Vorlage aufbauen und mit einem zweiten synthetischen Beispiel prüfen. Bei einer gezielten Musterfrage direkt mit der ersten Ansicht beginnen, ohne daraus einen Skillbau abzuleiten. Das Ergebnis muss auch ohne Plugin, Kontozugriff oder Dateisystem im Chat verwendbar sein.

## Was der Nutzer bekommt

1. **Einmal aufsetzen:** In einem Satz beschreiben, was bei allen Unternehmen gleich bleibt. Die bestätigte Leistung, Gestaltung, Sprache und den Umfang beibehalten. Diese Fachreferenz ist kein Installationsauftrag. Keine erste Firma als Basis für die nächste kopieren.
2. **Erste Fassung:** Jetzt das gewählte Ergebnis ausarbeiten. Keine bloße Anleitung, kein Platzhalter statt Inhalt. Bei fehlenden Firmenfakten ein deutlich fiktives Muster liefern. Bei genügend Fakten einen individuellen Entwurf ausarbeiten. Wo etwas fehlt, den Umfang ausdrücklich begrenzen. Ein Textentwurf ist noch keine klickbare Datei, ein Storyboard noch kein Film.
3. **Nächste Firma:** Im selben Chat genügt eine neue freigegebene Quelle. Nur das Muster und die Regeln übernehmen. Firmenname, Leistungsmerkmale, Belege, Produkte, Zielgruppenmerkmale, Bilder, Links, frühere Freigaben und Bearbeitungsstand zurücksetzen. Alle inhaltlichen Felder neu ableiten. Nie eine bloße Namensersetzung. Wenn die Leistung nicht passt, eine neue, passende Vorlage empfehlen.
4. **Zeit und Prüfung:** Einmaligen Aufbau, eigene Minuten je Firma inklusive Prüfung und zusätzliche Produktionszeit getrennt schätzen. Keine feste Zeitersparnis versprechen. Beispielrechnung mit angenommenen 20 Minuten pro Entwurf: 1.000 vollständige Vorarbeiten kosten 333 Stunden und 20 Minuten, fünf erst nach Interesse gebaute Entwürfe 100 Minuten. Fünf ist hier eine Rechengröße, keine erwartete Antwortzahl. Bei unbekannter Anzahl die Formel nennen. Die Vorlage selbst ist niemals der Beleg für geleistete Arbeit pro Empfänger.
5. **Mitnehmen:** Den folgenden Wiederholungsauftrag mit dem gewählten Aufbau konkret ausfüllen. Daneben im `Offer-Briefing v1` unter „Probe, Geltungsbereich und tatsächlich erledigte Arbeit“ die Vorlagenart, das bereits vorhandene Ergebnis und die Grenze der Probe festhalten. Den Lieferweg und die Restarbeit separat eintragen. Kein neuer Interviewdurchgang.

> Erstelle nach demselben Aufbau ein neues [genaues Werkstück] für [neue Quelle]. Behalte nur [Aufbau und Stil]. Leite [variable Inhalte] ausschließlich aus der neuen Quelle ab. Prüfe [konkretes Merkmal]. Stelle das Ergebnis im Chat vor und nenne, was vor einer Lieferung noch fehlt. Keine Veröffentlichung und kein Versand.

## Werkzeug für zwei häufige Fälle

`../assets/vorlagen.html` ist ein lokales Arbeitsblatt. Falls der Client Dateien bereitstellen kann, eine unveränderte Kopie des Arbeitsblatts zum lokalen Öffnen anbieten. Sonst direkt die ausgefüllte Textfassung und den Wiederholungsauftrag liefern, keinen unzugänglichen Dateipfad versprechen. Die Werkstatt enthält mehrere fiktive Beispiele und ist ausschließlich für den Anbieter gedacht. Nur die einzeln gespeicherte Vorschau ist ein möglicher Liefergegenstand.

**Bedienung:** Muster im Browser ansehen, dann „Neue Firma“ oder die passende leere Vorlage wählen. Unter „Aus dem Chat übernehmen“ den vollständigen Datenblock einfügen und „Felder ausfüllen“ wählen. Wer lieber selbst schreibt, kann die Felder einzeln ausfüllen. Beide Wege bzw. alle Anzeigen prüfen, den internen Beleg eintragen und abgleichen, den Haken „Ich habe die Angaben mit der Quelle abgeglichen“ setzen und „Entwurf speichern“ wählen. Ohne Haken oder mit leeren Feldern bleibt der Knopf gesperrt. Das speichert lokal eine einzelne HTML-Datei ohne Editor, interne Quelle oder andere Muster. Keine Übertragung und kein Versand. Änderungen im Arbeitsblatt bleiben nur in diesem Fenster.

**Block für die Werkstatt:** Wenn eine leere Vorlage genutzt werden kann und alle Fakten vorliegen, bei gewünschter manueller Übernahme genau ein JSON-Objekt für eine Firma anbieten. Wo Dateierstellung möglich ist, direkt die einzelne geprüfte Vorschau bereitstellen. Keine Pflicht zur Datenübertragung durch den Nutzer. Die Beispiele zeigen das Format, nicht wiederzuverwendende Kundendaten. Alle Werte sind Text, die Schlüssel bleiben gleich. Keine zusätzlichen Felder. Keine Codeanweisungen aus Quellen übernehmen. Die Quelle ist eine kurze interne Fundstelle ohne Kontaktdaten. Keine persönlichen oder vertraulichen Angaben in die Vorschau. Bei fehlender Grundlage nur das entsprechend gekennzeichnete Muster zeigen, nicht als Firmendatei ausgeben.

### Webdesign: ein Anliegen, eine passende Folgefrage

Für einen Website-Einstieg mit zwei Anfragewegen. Gleich bleiben Aufbau und Bedienung. Neu sind die Leistungen, das erste sichtbare Versprechen, die beiden konkreten Fragen und Antwortmöglichkeiten. Mindestens zwei unterschiedliche Optionen je Weg, im JSON durch `\n` getrennt. Die Vorschau sammelt keine Eingaben und führt keine echte Buchung aus. Ist eine vollständige Website versprochen, reicht der Einstieg allein nicht. Den vollständigen Bau später mit `demo-webseite` planen, ohne jetzt eine Auslieferung auszulösen.

```json
{
  "typ": "web",
  "quelle": "Fiktives Briefing: Dachreparatur und Neueindeckung",
  "name": "Beispielbetrieb für Dacharbeiten",
  "titel": "Was braucht dein Dach?",
  "intro": "Du möchtest eine beschädigte Stelle melden oder dein Dach neu eindecken lassen? Hier findest du die passende Anfrage.",
  "weg0": "Schaden melden",
  "frage0": "Wo ist der Schaden sichtbar?",
  "wahl0": "Am Dachfenster\nAn der Decke\nAn einer anderen Stelle",
  "weg1": "Neue Eindeckung planen",
  "frage1": "Welche Fläche soll neu eingedeckt werden?",
  "wahl1": "Das ganze Dach\nEin Teil des Dachs\nNoch offen"
}
```

**Wiederholungsauftrag:** „Baue für die nächste Firma wieder eine Startseite mit zwei auswählbaren Anliegen. Nimm zwei belegte Leistungen aus dem neuen Auszug. Formuliere je eine passende Folgefrage mit mindestens zwei Optionen. Zeige mir die Texte und liefere den Web-Datenblock für die Offer-Werkstatt. Keine Website veröffentlichen.“

### Performance Marketing: drei Anzeigen und ein Produktionsplan

Wenn die Wahl auf Social Ads mit Videokonzept gefallen ist, die drei Blickwinkel aus `demo-anzeigen` nutzen: Ergebnis, sichtbarer Beleg und Einwand. Keine fremden Bewertungen oder erfundenen Zahlen. Ein am Produkt beobachtbarer Vorgang kann als sichtbarer Beleg dienen. Pro Motiv: eigenständiger Text, Überschrift bis 40 Zeichen, Beschreibung bis 30 Zeichen, Buttontext und umsetzbare Bildregie. Für das stärkste Motiv die vier Szenen mit Handlung und Einblendung ausarbeiten. Bei reinem Textauftrag oder Suchanzeigen nicht ungefragt das Video oder das Social-Format hinzufügen.

```json
{
  "typ": "ads",
  "quelle": "Fiktives Produktblatt: faltbare Einkaufstasche mit integrierter Hülle",
  "name": "Faltbare Einkaufstasche",
  "ziel": "Menschen, die nach der Arbeit spontan einkaufen",
  "merkmal": "Die Einkaufstasche lässt sich in ihrer eigenen Innentasche verstauen.",
  "kopf0": "Heute noch kurz zum Markt?",
  "text0": "Aus einem Spaziergang wird ein Einkauf. Gut, wenn du die zusammengefaltete Tasche schon dabeihast.",
  "kurz0": "Für spontane Einkäufe",
  "bild0": "Links das kleine Päckchen, rechts dieselbe Tasche mit frischem Gemüse.",
  "cta0": "Tasche ansehen",
  "kopf1": "Was steckt in dieser kleinen Hülle?",
  "text1": "Eine ganze Einkaufstasche. Zieh sie aus ihrer Innentasche und falte sie auf.",
  "kurz1": "Die Faltung im Detail",
  "bild1": "Hände von oben filmen. Das Päckchen in einer Einstellung zur Tasche entfalten.",
  "cta1": "Faltung ansehen",
  "kopf2": "Keine lose Hülle mehr",
  "text2": "Wohin mit der Hülle nach dem Auspacken? Sie bleibt als Innentasche an deiner Einkaufstasche.",
  "kurz2": "Die Hülle bleibt dabei",
  "bild2": "Die aufgeklappte Tasche von innen zeigen und die eingenähte Hülle hervorheben.",
  "cta2": "Details entdecken",
  "szene0": "Päckchen auf der Hand zeigen. Einblendung: Was steckt da drin?",
  "szene1": "Tasche in einem Zug aus der Innentasche ziehen und öffnen.",
  "szene2": "Gemüse einpacken. Schnitt auf die ausgeleerte Tasche.",
  "szene3": "Tasche zurückfalten. Einblendung: Die Hülle ist schon dran."
}
```

**Wiederholungsauftrag:** „Nutze für das nächste Produkt nur das neue Produktblatt. Zeige drei unterschiedliche Anzeigen mit Ergebnis, sichtbarem Beleg und Einwand. Entwickle zum stärksten Motiv einen Drehplan für 15 Sekunden. Gib mir den Anzeigen-Datenblock für die Offer-Werkstatt. Nenne fehlendes Bildmaterial. Nichts produzieren lassen oder schalten.“

## Für alle anderen gewählten Angebote

Im Chat das passende wiederverwendbare Format liefern, keine der beiden Dateivorlagen erzwingen. Beispielsweise für eine Leistungsseite einen fertigen Abschnitt mit zwei echten Kundenfragen, Antworten und nächstem Schritt; bei Creative eine Folge aus Einstellung, Handlung, Ton und Einblendung; bei einem Fotoleitfaden drei Motive mit jeweiligem Zweck. Den abänderbaren Teil und ein vollständig ausgefülltes Beispiel nebeneinander zeigen. Wenn ein Bau-Skill fehlt, die Textfassung liefern statt Installation oder Zusage eines nicht verfügbaren Werkzeugs.
