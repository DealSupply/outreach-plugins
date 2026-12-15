# Ein vollständiger Probelauf ohne Installation

Alle Angaben sind erfunden. Die fachliche Auswahl und das Briefing funktionieren ohne Kampagne und ohne Konto. Der Einstieg zum Kopieren steht in `start.md`.

**Eingabe:** „Wir entwickeln Websites für Handwerksbetriebe. Auf unserer Leistungsseite stehen individuelle Anfrageformulare und Projektgalerien. Was kann ich vor dem ersten Gespräch schon anbieten?“

**Einzige offene Frage:** „Ich würde mit Dachbetrieben starten, die Reparaturen und Neueindeckungen anbieten. Da können wir schon auf der ersten Seite zwei ganz unterschiedliche Anliegen trennen. Passt diese Zielgruppe für euch?“

**Antwort im Beispiel:** „Ja, beide Leistungen sind wichtig.“

Stehen diese Angaben bereits im `Kundengespräch v1`, direkt mit der Empfehlung beginnen. Eine dort bestätigte Wahl ebenfalls übernehmen.

## Das sieht der Nutzer direkt danach

Ich würde euch den **neuen Einstieg für die Startseite** empfehlen. Wer Wasser an der Decke entdeckt, braucht eine andere erste Frage als jemand, der sein Dach neu eindecken lassen möchte. Der Betrieb kann beide Wege ausprobieren und sieht sofort, wie ihr seine Anfragen sortieren würdet.

**Probe für einen erfundenen Dachbetrieb:**

> **Was braucht dein Dach?**
>
> **Schaden melden** öffnet die Frage „Wo hast du den Schaden bemerkt?“
>
> **Neues Dach planen** öffnet die Frage „Welche Fläche soll neu eingedeckt werden?“

1. **Favorit: Zwei Wege auf der Startseite.** Eine lokale HTML-Datei mit zwei auswählbaren Anliegen und je einer passenden Folgefrage. Das zeigt die Besucherführung des Relaunchs. Rund 20 Minuten je Entwurf, beide Wege durchklicken, als Datei im bestehenden Gespräch liefern.
2. **Fotoleitfaden für die Anfrage.** Drei Bildhinweise zum Kopieren, damit das Büro eine Meldung einordnen kann. Die Hinweise passen später ins Formular. Rund acht Minuten einschließlich Gegenlesen, direkt im Antworttext.
3. **Neue Projektseite.** Ein Seitenentwurf, der eine Neueindeckung vom alten Belag bis zum fertigen Dach in drei Bildern erklärt. Der Betrieb kann damit Interessenten den Ablauf zeigen. Das ist die erste Seite einer möglichen Projektgalerie. Rund 15 Minuten einschließlich Prüfung der Bildfolge, als editierbares Dokument.

**Entscheidungsfrage:** „Ich würde Nummer eins nehmen, weil der Betrieb beide Anfragewege direkt vergleichen kann. Welche Variante möchtest du nehmen?“

**Wahl im Beispiel:** „Die erste. Mach die bitte konkreter.“

**Die gewählte Zusage:** Ein klickbarer Startseitenentwurf mit zwei Wegen. Wer einen Schaden meldet, wählt im nächsten Schritt zum Beispiel „Am Dachfenster“ oder „An der Decke“. Wer eine Neueindeckung plant, wählt „Das ganze Dach“ oder „Eine Teilfläche“. Über „Anderes Anliegen wählen“ lassen sich beide Wege vergleichen.

Ohne `outreach-copy` oder aktuelle Regeln aus `get_copy_rules` endet die Beratung hier mit der fachlichen Auswahl und dem Briefing. Keine fertige Copy und keine automatische Vorlage.

## Übergabe nach einer ausdrücklichen Wahl im Beispiel

```text
Offer-Briefing v1
Leistung und Quelle: Websites mit Anfrageformular und Galerie laut Angebotsauszug.
Zielgruppe und Ausschlüsse: Dachbetriebe mit Reparatur und Neueindeckung, keine reinen Materialhändler (Ausschluss vorgeschlagen).
Anknüpfungspunkt und Beleg: Beide Leistungen laut fiktivem Branchenbeispiel. Bei einer konkreten Firma deren Leistungsseite heranziehen.
Drei Optionen und Empfehlung: 1 Startseite, 2 Fotoleitfaden, 3 Projektseite. Empfehlung 1 wegen der direkt vergleichbaren Anfragewege.
Wahl (bestätigt oder offen): 1 Startseite bestätigt.
Werkstück, Detail und Brücke: Klickbarer Startseitenentwurf mit zwei Wegen und je einer Folgefrage als Ausschnitt eines Relaunchs.
Probe, Geltungsbereich und tatsächlich erledigte Arbeit: Fiktive Branchenprobe „Was braucht dein Dach?“ Schaden melden: „Wo hast du den Schaden bemerkt?“ (Dachfenster oder Decke). Neues Dach planen: „Welche Fläche soll neu eingedeckt werden?“ (ganzes Dach oder Teilfläche).
Restarbeit, Lieferzeit, Aufwand und Lieferweg: Gestaltung und Prüfung beider Wege mit rund 20 Minuten je Entwurf kalkuliert, lokale HTML-Datei im bestehenden Gespräch, Lieferfrist offen.
Sprache, Anrede und bereits bestätigte Vorgaben: Deutsch, du vorgeschlagen, kein Fixtext.
Annahmen und nächste offene Entscheidung: Formulierung für die beiden Anfragewege auswählen, sobald aktuelle Copy-Regeln verfügbar sind.
```

## Mit Plugin: von der Wahl zur Kampagne

**Folgeauftrag im neuen Chat:** „Übernimm dieses Briefing. Ich möchte die erste Variante für die Kampagne nutzen.“ Im selben Gespräch entfällt dieser Schritt. Die Wahl genügt für die Muster, ohne erneute Frage nach Dienstleistung, Zielgruppe oder Textwunsch.

`outreach-copy` zeigt mit den aktuellen Regeln aus `get_copy_rules` standardmäßig mehrere **Formulierungsmuster**. Alle versprechen denselben Startseitenentwurf. Die beiden Absätze folgen dem Muster „Deswegen … erstellt“ und „Ich bin gerade noch an den letzten Feinheiten …“ mit je einem konkreten Detail. Zum Vergleich kann eine Variante die Auswahl der beiden Anliegen aufgreifen, eine andere die passende Folgefrage zur Dachfläche. Das sind sprachliche Alternativen, keine Auskunft über den Produktionsstand. Dazu weder nachfragen noch warnen.

**Beispielentscheidung:** „Die Fassung mit der Dachfläche. Bereite damit die Kampagne vor.“ Erst jetzt mit der gewählten Zusage und Formulierung an `outreach-campaign` übergeben. Bei einer bestehenden Kampagne dort den Bestand im passenden Workspace prüfen. Aus der Wahl allein folgen weder Speicherung noch Versand.

## Erst nach der Kampagnenvorbereitung: die persönliche Demo

**Optionales Angebot:** „Möchtest du einen persönlichen Skill, mit dem du für interessierte Dachbetriebe jeweils einen eigenen Startseitenentwurf erstellen kannst?“ Bei Nein hier enden.

**Nach Ja:** Mit `outreach-template` eine erste Fassung für einen erfundenen Betrieb mit Dachfensterreparatur und Neueindeckung zeigen. Beispiel für die erste Ansicht und ihre Bedienung:

> **Wasser am Dachfenster oder eine neue Eindeckung?**
>
> **Dachfenster reparieren:** Wo bemerkst du die Feuchtigkeit? „Am Rahmen“, „Unter dem Fenster“ oder „Nicht sicher“. Weiter mit „Schaden beschreiben“.
>
> **Dach neu eindecken:** Welche Fläche soll neu eingedeckt werden? „Das ganze Dach“, „Eine Teilfläche“ oder „Noch offen“. Weiter mit „Vorhaben beschreiben“.
>
> Auf beiden Wegen führt „Anderes Anliegen wählen“ zurück zur Auswahl.

**Richtungsfrage:** „Sollen wir den konkreten Schaden schon in der Überschrift nennen oder oben bei den beiden Leistungen bleiben?“

**Rückmeldung:** „Oben nur die Leistungen. Die Details erst nach dem Klick.“

Jetzt die Überschrift auf „Dachfenster reparieren oder Dach neu eindecken?“ ändern. Erst nach Bestätigung dieser Richtung die wiederverwendbare Vorlage und ein zweites Beispiel bauen. In der optionalen Werkstatt mit „Neue Firma“ beginnen. Für den zweiten erfundenen Betrieb nennt der eigene Auszug Ziegelreparatur und Neueindeckung. Der erste Weg fragt dort „Wo ist der Ziegel beschädigt?“ statt nach Feuchtigkeit am Fenster. Nur Aufbau und bestätigte Richtung bleiben gleich. Keine Angaben der ersten Firma übertragen.

## Was bei anderer Wahl passiert

**Stattdessen:** „Lieber Nummer zwei, ohne neue Seite.“ Nicht erneut nach Zielgruppe oder Angebotsdokument fragen. Jetzt die passende Probe zeigen:

> **Drei Fotos für deine Schadensmeldung**
>
> 1. **Übersicht:** Fotografiere den betroffenen Bereich aus etwas Abstand, damit wir erkennen, wo die Stelle liegt.
> 2. **Detail:** Zeig die sichtbare Beschädigung aus der Nähe, soweit das sicher möglich ist.
> 3. **Umgebung:** Nimm auch das nächste Fenster oder die angrenzende Wand mit ins Bild, damit wir die Stelle einordnen können.
>
> Bitte bleib auf sicherem Boden. Steig für die Fotos nicht aufs Dach. Wenn du die Stelle nicht gefahrlos erreichst, reicht eine kurze Beschreibung.

Im Briefing die ursprünglichen Nummern und die Empfehlung erhalten. Wahl, Zusage, Probe, Aufwand und Lieferweg auf den Fotoleitfaden umstellen: drei Bildhinweise fürs Anfrageformular, rund acht Minuten einschließlich Gegenlesen, als Text im Gespräch. Mit aktuellen Regeln über `outreach-copy` mehrere zweiteilige Muster nur für diese Zusage zeigen. Ohne Regeln beim aktualisierten Briefing bleiben.
