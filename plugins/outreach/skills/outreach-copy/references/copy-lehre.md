# Cold-Mail-Copy — warum die Regeln so sind

> Hintergrund zu `outreach-copy`, **ohne eigene Regeln**. Die Copy-Regeln (Betreff, Intro, Mail 1 bis 4,
> Anrede, Ausgabe, Formales, Verbote) stehen nur in der App und kommen über
> `get_copy_rules(campaign_id, parts=[…])`, je Teil mit Prüfliste (`outreach-copy`, Abschnitt „Die Regeln
> aus der App“). Diese Datei erklärt, warum sie so sind. Weicht ein Satz hier von der App ab, gilt die App.
> Fehlt die Verbindung zur App, fehlen die Regeln: das sagen, nicht aus dieser Datei schreiben.

## Wo die Regeln stehen

| Früher hier | Heute in der App (`parts`) |
|---|---|
| Opener: Abhebung und Austauschtest, optionaler Schluss, Bewertungen als Anker, Einstiege, Sperrliste, Angle-Hierarchie, Prüftabelle | `["intro"]` (`intro_anchor`, `intro_close`, `intro_rules`, `intro_variants`, `intro_examples`); Chance-Winkel `["chance"]` |
| Entry Mail: Goldene Formel, was raus ist, Überleitung, zweiter Satz, CTA | `["mail_1"]` |
| Betreffzeilen und Betreff-Test | `["subject"]` |
| Signatur, Links, Abmeldezeile, Plain Text | `["formal"]` |
| Follow-ups, Wortlimits, Wartezeiten, Threads, Dringlichkeit, CTA von Mail zu Mail | `["sequence"]`, einzeln `["mail_2"]`, `["mail_3"]`, `["mail_4"]` |
| Anrede, du und ihr | `["salutation"]` |
| Zweite Person derselben Firma | `["second_person"]` |
| 12 Gebote, Anti-Patterns, formale Anforderungen, Spam-Trigger, „kostenlos“, Proof-Reading-Checkliste, Prüfdurchlauf | verteilt auf `["output"]`, `["mail_1"]`, `["subject"]`, `["formal"]`, `["precedence"]` und die Prüfliste (`checklist`) jedes Teils |

Was die App nicht liefert, steht in `outreach-copy` selbst (Offer-Karten, feste Sätze je Karte, Prompts der
Variablen, Platzhalter, Prüfung des Blueprints) und in `marketing-offer.md`, `beispiel-blueprint.md`,
`beispiel-sequenz.md`, `fuer-erfahrene.md` und `routing-baustein.md`.

## Grundhaltung

Eine Cold Mail ist keine kurze Version deiner Website. Sie ist eine Nachricht an einen Menschen, der dich nicht kennt und dessen Tag voll ist. Deshalb gilt: drei Bausteine, ein CTA, und kein Satz über die eigene Firma.

Der häufigste Reflex ist, sich erst vorzustellen. Genau der killt die Mail. Wer sich vorstellt, bevor er einen Grund geliefert hat, weiterzulesen, hat die Mail an die Stelle geschrieben, wo der Empfänger sie löscht.

Und eine Mail reicht nicht. Der größte Teil der Antworten kommt nicht auf die Entry Mail, sondern auf die Nachfass-Mails. Wer nach Mail 1 aufgibt, hat die ganze Arbeit gemacht und die Ernte verschenkt.

## Warum der Opener zählt

Der individuelle Bezug ist der eine Satz, der entscheidet, ob die Mail als persönliche Nachricht oder als Massenmail gelesen wird. Nach unserer Erfahrung hebt gut gemachte AI-Personalisierung die Reply Rate spürbar; ein belegter Faktor ist das nicht, und falsche Personalisierung schadet. Teste deshalb einen Teil der Leads ohne Intro als Kontrollgruppe gegen die Variante mit Intro, bevor du die Personalisierung als gesetzt behandelst.

Aber der Opener ist kein Kompliment-Generator, sondern ein Beweis. Er beweist, dass jemand hingeschaut hat. Deshalb entscheidet nicht die Formulierung, sondern das Detail - und wo es kein Detail gibt, ist eine ehrliche Standardzeile besser als eine erfundene Beobachtung.

**Vorher (ohne AI-Personalisierung):**

„Hallo Max, wir bieten kostenloses Google Ads Setup an..."

**Nachher (mit AI-Personalisierung):**

„Hallo Max, ich hab mir deine Bewertungen angeschaut, und jemand schreibt, dass deine Lieferung schneller da war als bei Amazon..."

## Sonderfall: Storytelling und Bier-Masche

**Wann:** NUR bei regionaler Zielgruppe + Dialekt-Tonalität. Nicht als Standard-Angle verwenden. Funktioniert nur, wenn der Absender selbst aus der Region kommt und Dialekt authentisch rüberkommt. Das Grußwort („Servus“) ist dann eine Einstellung der Kampagne (`update_campaign_setting` mit `greeting_word`, ab MCP 4.100.0; vorher steht es im `hallo`-Prompt), nie ein Platzhalter.

| Echtes Beispiel |
|:----------------|
| „Servus Max, i hab mi' vor kurzem mit einem Unternehmer aus unserer Region über Marketing unterhalten. Er hat mir erzählt, dass es immer schwieriger wird, online aufzufallen. I dad mi' interessieren, wie läuft die Neukundengewinnung bei dir?" |

## Warum die Überleitung funktioniert

Sie leitet direkt vom Lob zum Offer über, ohne einen Pitch-Block dazwischen. „Damit das noch mehr Gäste mitbekommen, ...“ greift dabei das Detail aus dem Intro auf. „Deswegen“ und „Genau deshalb“ behaupten einen Grund, den das Detail selten liefert. Deshalb wählt die KI den Anfang ab MCP 4.96.0 je Lead passend zum Intro (`outreach-copy`, „Anfang der Überleitung“). „Genau solche Praxen ...“ (Pilot, Partner) passt hinter jeden Bezug und steht fest.

## Der Fehler, der jede Sequenz killt

Das Offer steht NUR in der Entry Mail. Follow-Ups wiederholen es NICHT.
Erlaubt ist ein kurzer Bezug: Die Schlussfrage von Mail 3 nennt das Geschenk aus Mail 1 konkret, und der Routing-Absatz im Abschied darf danach fragen.

```
SCHLECHT (FUP1):
"Hallo Max, ich hatte dir letzte Woche geschrieben wegen unserem
kostenlosen Google Ads Setup wo wir dir 3 Kampagnen einrichten..."

GUT (FUP1):
"Hallo Max, du hast sicher viel um die Ohren, ich wollte nur
sichergehen, dass meine Mail angekommen ist."
```

Warum: Wer das Offer wiederholt, sagt dem Empfänger „du hast meine Mail nicht verstanden". Wer nur nachhakt, sagt „ich weiß, dass dein Tag voll ist". Das Zweite bekommt Antworten.

## Wenn Antworten kommen, aber keine Termine

Zuerst nachsehen, ob eine konkrete Frage oder Lieferung offen ist. Nur bei passendem Anlass einen Rückruf empfehlen. Kein Termin allein belegt keine Ursache. Für den nächsten Schritt `outreach-inbox` und `outreach-optimierung` nutzen.

## Prüfen heißt streichen

Die meisten Cold Mails scheitern nicht an einem fehlenden Trick, sondern an einem zu viel: ein Satz über die eigene Firma, ein zweiter CTA, ein Link, zwanzig Wörter mehr. Prüfen heißt hier fast immer streichen.

Und: Prüfen ist kein Geschmacksurteil. Fast alles, was eine Mail killt, ist messbar - Wortzahl, Anzahl der CTAs, verbotene Formulierungen, Sonderzeichen. Wer nach Gefühl freigibt, gibt irgendwann alles frei.

## Die Zahl, an der die Zustellung hängt

Neben Bounce und Reply gibt es einen dritten Wert, der über die Zustellbarkeit entscheidet: die **Spam-Beschwerdequote**. Sie muss unter **0,3 %** bleiben - das ist der Schwellenwert der großen Anbieter, kein Erfahrungswert.

Was die Quote treibt, ist fast immer Copy: irreführende Betreffzeilen, ein Offer, das die Mail nicht hält, kein erkennbarer Abmeldeweg, oder eine Zielgruppe, für die die Mail keinen Sinn ergibt. Deshalb ist sie hier und nicht nur in der Kampagnensteuerung ein Thema.

## Das Wichtigste

Ohne Detail kein Beweis - eine echte Bewertung, ein echtes Feature, eine echte Stellenanzeige ist der Unterschied zwischen einer Mail, die persönlich wirkt, und einer, die es nur behauptet.

Schreib über den Empfänger, nie über den Absender. Vier kurze Mails mit je einem Gedanken schlagen zwei lange mit je fünf. Und beim Prüfen gilt: zwei Drittel sind Streichungen, ein Drittel ist Zeichen zählen. Nur der erste Schritt - „würde ich antworten?" - ist Ermessen, und der entscheidet am Ende trotzdem alles.
