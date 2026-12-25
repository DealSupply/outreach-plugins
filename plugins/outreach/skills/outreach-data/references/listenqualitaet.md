# Listenqualität: Faustregeln

Die Liste entscheidet über die Obergrenze der Kampagne, die Mail nur über die Ausschöpfung. Wer Anwälte anschreibt und für Agenturen verkauft, rettet das mit keinem Betreff. Deshalb kommt der richtige Suchweg vor der Menge.

## Die Zielgruppe prüfbar machen

- **Kontrollfrage:** In welcher Branche ist der Kunde des Nutzers, nicht sein Produkt? Geben die Filter Firmen zurück, die dasselbe tun wie der Nutzer, wird falsch gefiltert.
- **Ein Satz:** „[Rolle] in [Art der Firma] mit [Größe] in [Region], erkennbar an [Merkmal].“ Dazu, wer ausdrücklich nicht hineingehört: Wettbewerber, Ketten, Konzerne, Bestandskunden, bestimmte Teilbranchen.
- **Rolle:** Entscheider mit Budget. In kleinen Betrieben der Inhaber oder die Geschäftsführung.
- **Größe:** Nur als Voraussetzung behandeln, wenn der Nutzer sie festgelegt hat. Ein Größenband reicht nicht als Nachweis, insbesondere wenn es eine Grenze schneidet.
- **Keine Zielgruppe klar?** Zehn Wunschkunden aufschreiben und fragen, wo man diese zehn am ehesten findet. Die Antwort ist der Weg.

## Der Trichter

Die Liste muss nicht perfekt sein. Jede Stufe filtert für die nächste: Die Suche darf Beifang enthalten, die Qualifizierung der Kampagne sortiert aus, streng sind erst Stichprobe und Freigabe. Investiert wird in gute Suchmerkmale, nicht in stundenlanges Polieren einer schiefen Liste. Die einzige harte Grenze gilt auf jeder Stufe: Gesperrte Kontakte werden nie angefasst.

## Die Stichprobe

Nur, wenn der Nutzer eine Prüfung will: 20 zufällige Leads, bei kleinen Listen alle. Je Lead eine Frage: Ist das plausibel ein möglicher Kunde nach dem Satz oben? Website und Fundstelle ansehen, nicht nach dem Namen raten.

- **16 von 20 oder mehr passen:** Als Richtwert ist die Liste gut.
- **Weniger als 16 von 20:** nicht nachpolieren, sondern die Ursache beheben. Suchmerkmal schärfen, anderen Weg proben, dann neu. Der Richtwert ersetzt nicht das Urteil des Nutzers: Bei einer schwer zu findenden Zielgruppe kann auch eine niedrigere Quote die beste erreichbare sein, dann sagst du das.
- Zeig dem Nutzer die Stichprobe: Firma, Website, passt oder passt nicht mit einem Halbsatz. Das Urteil gehört ihm.
- Keine Quote vortäuschen: Bei 12 geprüften Zeilen heißt es „9 von 12“, nicht „75 Prozent“.
- Zufällig heißt zufällig. Handverlesene Spitzentreffer sagen nichts über die Liste.

Die Schwelle gilt für die fertige Liste. Im Vergleich zweier Wege zählt, welcher mehr passende neue Firmen je Credit bringt.

## Firmen an der Website prüfen

Nur auf Bestellung. Für eine Kampagne sortiert sie selbst aus, dort liest du keine Website bezahlt. Ein Eintrag bei Google sagt nicht, ob der Betrieb noch offen ist, deshalb bietest du das Prüfen beim Export an.

1. **Kostenlos zuerst:** „Websites prüfen“ im Angebot der Tabelle. Es zeigt, welche Website nicht erreichbar ist. Vom Text der Seite sagt es nichts.
2. **Startseite lesen:** Quelle mit `search_data_tools` suchen („read a web page“), Preis je Seite lesen. Vor dem Ja das Angebot der Suche holen und mit `open_data_order` den Auftrag fürs Lesen vorschlagen, beides kostenlos. Dann beide Höchstbeträge zusammen nennen: „Die Suche kostet höchstens …, das Prüfen der Websites höchstens …“. Nach dem Ja genau diese beiden starten. Je Aufruf bis zu 25 Seiten.
3. **Entscheiden:** offen, richtige Tätigkeit, richtiger Ort, kein Großhändler, keine Filiale, wenn der Nutzer Betriebe sucht. Fehlt eine Telefonnummer oder der Inhaber, dieselbe Quelle für das Impressum nehmen.
4. **Aussortieren:** nur, was belegt ist. Ein Verdacht steht nie unter den Passenden. Mit `remove_table_rows` aus der Liste nehmen, der Lead bleibt im Konto. Fehlt es: Urteil in die Spalte „Passt“, in Datei und Kampagne nur die passenden, dem Nutzer Name und Grund nennen. Was er selbst eingetragen hat, nur nach Frage.
5. **Nicht prüfbar:** Ist die Website nicht erreichbar oder lesbar oder fehlt dem Konto der Datenkatalog, sag „nicht geprüft“ und stell die Firma getrennt von den geprüften dar. Eine tote Website belegt keine Schließung.
6. **Der Nutzer will nicht prüfen lassen:** Er bekommt die Datei mit dem Hinweis „nicht geprüft“.

## Was von einer Rohliste übrig bleibt

Plane mit der eigenen Probe. Zeige getrennt: Rohzeilen, eindeutige Betreiber, neue Firmen, belegte Pflichtmerkmale, bestätigte persönliche Adressen und tatsächlich gesetzte Versandadressen. Bei kleinen oder verzerrten Proben keine feste Ausbeute zusagen.

Eine Kampagne braucht Nachschub. Die nächste Liste entsteht, während die laufende versendet wird.

## Ausschließen: Bestandskunden und andere Firmen

`check_leads_exist` kennt nur Firmen, die schon Leads im Workspace sind. Kunden aus dem CRM kennt es nicht.

1. **Einmal fragen,** wenn der Nutzer nichts gesagt hat: „Gibt es Kunden oder andere Firmen, die nicht auf die Liste sollen? Eine Datei oder ein paar Websites reichen.“ Sagt er nein, geht es weiter.
2. **Abgleichen** nach Domain, nicht nach Namen: `python3 -I scripts/ausschluss.py --kunden kunden.csv --leads leads.csv`. Ohne Skript selbst vergleichen. Private Postfächer (gmail.com, gmx.de) sperren nur diese Adresse. Zeilen ohne Website oder E-Mail kann niemand abgleichen: Zahl nennen.
3. **Vor dem Import** weglassen. Landen Funde von selbst in der Liste (Kartensuche), danach wie unpassende Firmen behandeln, bevor du Lücken füllst. Sag vorher, dass die Suche sie trotzdem finden und berechnen kann.
4. **Nicht ungefragt sperren.** Will der Nutzer sie dauerhaft nie anschreiben, ist das eine Kontaktsperre im ganzen Workspace (`outreach-launch`), ein eigener Schritt.

## Bestand, Dubletten und Sperren

- **Bestand zuerst abziehen, dann anreichern.** Jeder bekannte Lead, der trotzdem durch eine bezahlte Spalte oder Adresssuche läuft, ist verschenktes Geld. `check_leads_exist` prüft Adressen und Domains vor einem Import, die Wege von „Leads finden“ und `import_data_rows` gleichen selbst ab.
- **Dieselbe Firma ist nicht derselbe Lead.** Ein Treffer auf die Domain einer bekannten Firma ist eine Warnung, kein Ausschluss: Ein neuer Ansprechpartner ist ein neuer Lead. Im Vergleich zweier Wege zählt eine Firma trotzdem nur einmal.
- **Domains genau vergleichen.** Fiktives Beispiel: `betrieb.example` trifft `shop.betrieb.example`, nicht `andererbetrieb.example`. Bei freier Mail-Domain nie verschiedene Betreiber zusammenlegen.
- **Sperren gelten dauerhaft und im ganzen Workspace.** Wer sich abgemeldet hat, gebounct ist oder gesperrt wurde, trägt `do_not_contact` und kommt in keine Kampagne. Diesen Status nie zurücksetzen und nie durch eine neue Adresse derselben Person umgehen.
- **Ausschluss aus dieser Liste ist nicht Kontaktsperre.** Ein Fehltreffer, ein Wettbewerber oder ein Bestandskunde kommt nicht in diese Liste oder Kampagne. Den Kontaktstatus eines Leads änderst du deshalb nicht.
- **Neu anschreiben nur, wer `not_contacted` ist.** Ergänzen darfst du auch Leads, die schon angeschrieben wurden, etwa mit einer Telefonnummer. Kontaktstatus und Versandadresse bleiben dabei, wie sie sind. Wer `do_not_contact` trägt, wird weder ergänzt noch angeschrieben. Frühere Kunden und Wettbewerber nimmst du nach dem vereinbarten Ausschluss aus der Liste.
- **Keine Statusänderung:** Auch bei einem erneuten Ansprachewunsch nicht selbst zurücksetzen. Bei `contact_gate` den Fall auslassen.

## Adressen

- **Adresse:** Bevorzuge eine geschäftliche, namentlich zugeordnete Adresse auf der bestätigten Firmendomain. Fremde Domains und private Postfächer nicht übernehmen.
- **Sammeladressen sind kein Ausschluss.** Für einen Firmen-Lead ohne persönliche Vorgabe kann ein ausdrücklich belegtes und geprüftes Geschäftspostfach manuell bestätigt werden. Nicht automatisch wählen. Wer dort liest, ist damit nicht belegt.
- Funktionspostfächer für Bewerbungen, Datenschutz, Rechnungen oder Presse nicht ersatzweise als persönliche Adresse ausgeben.
- **Geratene Adressen** (nur aus einem Namensmuster gebildet) belegen keine Zuordnung. Auch ein gültiges Postfach ist ohne Fundstelle nicht die Adresse dieser Person. In einer Messung war knapp die Hälfte der geratenen Adressen unzustellbar. An einen Lead schreibst du nur eine Adresse, die eine Quelle gefunden hat.
- **Das Urteil der Prüfung:** Nur `adresse_urteil: bestaetigt` zählt, für genau die geprüfte Adresse. Es sagt, dass das Postfach Mails annimmt, nicht, wem es gehört. Als persönliche Adresse gilt sie erst, wenn eine Quelle sie dieser Person bei dieser Firma zuordnet. `andere_domain`, `ungueltig`, `unbestaetigt` und `ungeprueft` nie als bestätigt melden. Eine Sammeladresse bleibt eine Sammeladresse.
- **Ziel im Versand:** Bounce unter 3 Prozent, besser unter 1. Über 5 Prozent wertet ein Postfachanbieter als Spam-Signal.
- **Keine alten Listen.** Was älter als sechs Monate ist, frisch beschaffen oder alle Adressen neu prüfen. Personen wechseln, Firmen schließen, Adressen verfallen.

## Website und Firmenname

- Eine eigene Website ist ein erreichbarer Auftritt des Betriebs, etwa `praxis.baukasten.example` (fiktiv). Terminlinks, Buchungsportale, Netzwerke und Kurzlinks sind keine eigene Website. Profil separat mitführen. Die Regeln für Place-ID und E-Mail richten sich nach `outreach-import` und der Serverversion.
- **Händlerseiten auf Marktplätzen** sind kein Website-Feld. Erst die eigene Website der Firma suchen.
- **Firmenname:** Original bewahren. Rechtsform nur als eigenes Wort aus einer gesonderten Kurzfassung entfernen. Ein Suchtreffer-Titel ist kein Firmenname.
- **Vornamen nie raten.** Leer lassen, wenn die Quelle ihn nicht eindeutig liefert. Ein Inhaber wird nur dann zu Vor- und Nachname, wenn er eindeutig aus zwei Wörtern besteht. „und“, „&“, Komma oder Rechtsform im Feld: leer lassen.
- **Rolle belegen:** Inhaber, Geschäftsführung, Gesellschafter und redaktionell Verantwortliche sind nicht austauschbar. Nur die ausdrücklich belegte Funktion nennen.

## Was kein Lead ist

Verzeichnisse und Bewertungsportale, Vermittlungs- und Auftragsportale, Jobbörsen, Marktplätze, Ketten und Preisvergleiche, Stadt- und Regionalportale, Verbände, Kammern und Innungen, Herstellerverzeichnisse mit Betrieben als Unterseiten, Franchise-Zentralen ohne Standort, Ratgeber- und Presseartikel. Sie tauchen in jeder Suche auf und gehören vor einer Spalte oder Adresssuche heraus, außer sie sind selbst die Zielgruppe (wer an Ketten, Portale oder Verbände verkauft, behält sie). Eine Liste typischer Fälle steht in `suchbegriffe.md`.

## Eine fremde Datei bereinigen

Bringt der Nutzer eine eigene Datei mit (alter Export, gekaufte Liste, Messeverzeichnis), ist das ein Import nach `outreach-import`. Vorher:

1. **Was ist eine Zeile?** Firma, Standort, Person, Profil oder Produkt. Nicht mischen. Mehrere Personen einer Firma bleiben getrennte Zeilen.
2. **Zeichensatz und Umlaute** prüfen (UTF-8, echte Umlaute).
3. **Identität:** E-Mail, sonst eigene Website oder bei unterstützten Versionen eine Place-ID. Personen mit derselben Firma getrennt nach Name und Domain halten. Ein Firmenimport ohne E-Mail erhält diese Trennung nicht. Dubletten und abgewiesene Zeilen mit Gründen separat zählen.
4. **Website-Feld prüfen** nach den Regeln oben. Protokoll ergänzen.
5. **Adresse wählen:** Platzhalter, verdeckte oder ungeklärte Werte zurückstellen, nicht raten. Nur eindeutig zugeordnete Kontaktdaten übernehmen. Formeln aus Dateien nicht ausführen.
6. **Alter und Herkunft** festhalten. Älter als sechs Monate: Adressen neu prüfen.
7. **Nicht hochladen:** Namen und Profile von Rezensenten, rohe Antworten einer Quelle, Register- und Steuernummern. Koordinaten, Öffnungszeiten und Bilder nur, wenn der Auftrag sie braucht.
8. **Zusatzspalten bewusst mitnehmen:** nur, was die Auswahl ändert oder der Mail einen Aufhänger gibt. Beim Import brauchen sie eine Zuordnung, sonst gehen sie verloren (`outreach-import`).
9. **Bestand prüfen** (`check_leads_exist`), Ausschlüsse, freie Plätze und Mapping zeigen, erst nach Importauftrag übertragen. Bei CSV Trennzeichen prüfen, Umlaute bewahren, mehrzeilige Werte korrekt quotieren. Firmenname, Domain, Herkunft, Fundstelle und Datum nachvollziehbar halten.

Schätzwerte einer Quelle (Umsatz, Besucher, Mitarbeiter) nie als Tatsache in eine Mail schreiben.
