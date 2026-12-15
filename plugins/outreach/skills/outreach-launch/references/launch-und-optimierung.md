# Launch, Nachtelefonieren und Optimierung

> Referenz zu `outreach-launch`. Versand, Antworten und Telefonate laufen beim Kunden in
> Instantly bzw. im eigenen Postfach, nicht in DealSupply. Bei einem Widerspruch zu `outreach-copy`
> gilt `outreach-copy`, bei einem Widerspruch zur `SKILL.md` von `outreach-launch` gilt diese.

## Grundhaltung

Versandbereitschaft und Interesse getrennt bewerten. Diese Hinweise sind kein Auftrag zur Änderung oder Kontaktaufnahme. Für den aktuellen Stand und die App-Werkzeuge gilt `outreach-launch`.

## Kampagne einrichten (in Instantly)

1. [ ] Neue Kampagne erstellen, oder aus DealSupply heraus anlegen und verknüpfen (Reiter „Instantly" der DealSupply-Kampagne)
2. [ ] Leads übernehmen: Push der freigegebenen Leads aus DealSupply (manuell oder per Auto-Push) oder CSV-Export aus DealSupply hochladen
3. [ ] Sequenz einrichten (Entry Mail + 3 FUPs — die vier Steps aus der Kampagne; alle im Thread von Step 1, nur Step 1 mit Betreff): per Sequenz-Übertragung aus DealSupply oder von Hand
4. [ ] Nur wenn Tests gewählt sind (für Erfahrene, standardmäßig aus): Die Varianten von Mail 1 kommen mit der Sequenz-Übertragung aus DealSupply mit (Betreff-Test als B, Intro-Test als nächste Variante). Ohne gewählte Tests entfällt der Punkt, eine einzige Fassung von Mail 1 ist richtig. Eine erneute Sequenz-Übertragung ersetzt die Sequenz in Instantly nach Bestätigung, von Hand angelegte Varianten also mit
5. [ ] Alle 10 Sender-Accounts der Kampagne zuweisen
6. [ ] Schedule: Mo-Fr, 09:00-17:00 mitteleuropäische Zeit (so legt DealSupply die Kampagne an, bleibt so)
7. [ ] Daily limit der Kampagne: Postfächer mal 30 (300 bei 10 Inboxen); am Postfach Daily campaign limit 30 und Campaign slow ramp an
8. [ ] Open Tracking und Link Tracking aus, keine Links in den Mails

## Langsam hochfahren

Hochgefahren wird über **Campaign slow ramp** am Postfach, nicht über das Tageslimit der Kampagne
(Email Accounts → Postfach → **Settings** → **Campaign Settings**, für alle über **Edit Accounts**):
jedes Postfach startet mit 2 Kampagnenmails am Tag und legt jeden Tag 2 drauf, bis es an Tag 15 bei
seinem Daily campaign limit von 30 ist. Bei 10 Postfächern:

- **Tag 1:** 20 Mails
- **Tag 5:** 100 Mails
- **Tag 10:** 200 Mails
- **Tag 15:** 300 Mails (Zielgeschwindigkeit)

Die Kampagne bekommt deshalb gleich 300 als Tageslimit; die Treppe macht Instantly. Auch nach dem Warmup ist ein Postfach nicht auf 30 Mails am Tag eingestellt. Der Sprung von 0 auf Volllast ist genau das Muster, das Provider als Massenversand erkennen. Ob die Treppe ab dem Einschalten oder ab der ersten Kampagnenmail zählt, sagt Instantly nicht ausdrücklich; im Zweifel in der Spalte „Daily Sent“ der ersten Tage nachsehen.

## Launch-Check

- [ ] Warmup läuft seit mind. 14 Tagen, Health Score über 90 %, am besten 98 bis 100 %
- [ ] Campaign slow ramp an allen Postfächern an, Daily campaign limit 30, Tracking aus
- [ ] E-Mails verifiziert (Bounce Rate Prognose unter 3 %)
- [ ] AI-Opener der ersten 40 Mails manuell geprüft (rund 20 Minuten Lesezeit; in DealSupply im Review bzw. mit `outreach-verify`)
- [ ] Betreff nach `outreach-copy`: Step 1 mit 2-5 Wörtern, kein Spam-Wort, Firmenname nur als `{{ai.firma}}` (nie `{{lead.company}}`, nie `{{firstName}}`), Step 2, 3 und 4 ohne Betreff (Thread von Step 1)
- [ ] Variablen korrekt gemappt (Variablen-Zuordnung im Reiter „Instantly" vollständig, sonst blockiert der Push; Vorschau mit einem freigegebenen Lead angesehen)
- [ ] Sperrliste geladen: Kontaktstatus in DealSupply aktuell (`do_not_contact`, bereits Kontaktierte) und Blockliste in Instantly gepflegt
- [ ] Feste Abmeldezeile unter der Signatur von Step 1 und 3 (Wortlaut in `outreach-copy`, Abschnitt „Anatomie der Entry-Mail“), kein „STOPP“ und keine Opt-out-Fachsprache, List-Unsubscribe-Header aktiv

Der wichtigste Punkt ist die Stichprobe der AI-Opener. Wenn dort mehr als 8 von 40 durchfallen, wird nicht gestartet, sondern der Prompt nachgeschärft: Ablehnungen mit Begründung (`reject_lead_variables`, dazu `set_lead_email_feedback`), Prompt-Änderung über `outreach-campaign` (`update_ai_variable`; erzeugte Werte bleiben stehen, die betroffenen Leads neu zu generieren kostet erneut und nur mit ausdrücklicher Zustimmung).

## Nächster Schritt nach Interesse

Bei „Zeig mir die Antworten“ immer zuerst `outreach-inbox`. Erst nach Auswahl die echte Frage beantworten und das Versprochene ohne Gesprächshürde liefern. Telefonische Rücksprache nur bei passendem Anlass, nicht auf Grundlage eines Öffnungssignals. Eine CRM-Aufgabe ist kein Nachweis für eine erfolgte Lieferung. Bei Kontaktstopp keine weitere Ansprache.

## Diagnose und Messung

`outreach-analytics` trennt Erstkontakte von Nachrichten und menschliche Antworten von Abwesenheiten. `outreach-optimierung` priorisiert einen Engpass. Prüfe zunächst das richtige Konto, Versandzeitraum und Warnungen zu Zustellung und Beschwerden. Bei Problemen eine Pause empfehlen und eine Entscheidung abwarten. Keine pauschale Ursache aus einer einzelnen Kennzahl ableiten.

## A/B-Test Reihenfolge

Tests sind eine Option für Erfahrene, kein Pflichtpunkt beim Launch. Wer testen will, testet in
dieser Reihenfolge:

1. **Offer** (größter Hebel) - komplett anderes Angebot testen
2. **Betreffzeile** - 2-3 Varianten parallel
3. **AI-Opener Angle** - Bewertungen vs. Website vs. Regional (der Angle steht im `intro`-Prompt; für einen Test die Leads auf zwei Kampagnen mit je eigenem Prompt aufteilen)
4. **CTA** - „Antworte kurz" vs. „Darf ich zusenden?" (kein Kalenderlink in der Entry Mail; ein Link frühestens ab Step 3, siehe `outreach-copy`)
5. **FUP-Timing** - 3 vs. 5 vs. 7 Tage Abstand (Standard bleibt 0/3/5/7/7 aus `outreach-copy`, Abweichung nur als bewusster Test)

### Regeln für saubere Tests

Nur einen Faktor pro Vergleich ändern. Gleiche Gruppe, gleich lange Antwortchance und tatsächlich gesendete Varianten prüfen. Für die Testentscheidung `get_instantly_analytics` mit `part="variants"` verwenden, falls verfügbar. Eine Textänderung in DealSupply ist noch keine Übertragung. Vor jeder Übertragung die gesonderte Vorschau nach `outreach-launch` beachten. Keine Variante ungefragt ausschalten.
