# Listenqualität: Faustregeln

Die Liste entscheidet über die Obergrenze der Kampagne, die Mail nur über die Ausschöpfung. Wer Anwälte anschreibt und für Agenturen verkauft, rettet das mit keinem Betreff. Deshalb steht die Auswahl vor der Menge, und 3.000 saubere Kontakte schlagen 20.000 ungeprüfte Zeilen.

## Die Zielgruppe prüfbar machen

- **Kontrollfrage:** In welcher Branche ist der Kunde des Nutzers, nicht sein Produkt? Geben die Filter Firmen zurück, die dasselbe tun wie der Nutzer, wird falsch gefiltert.
- **Ein Satz:** „[Rolle] in [Art der Firma] mit [Größe] in [Region], erkennbar an [Merkmal].“ Dazu, wer ausdrücklich nicht hineingehört: Wettbewerber, Ketten, Konzerne, Bestandskunden, bestimmte Teilbranchen.
- **Rolle:** Entscheider mit Budget. In kleinen Betrieben der Inhaber oder die Geschäftsführung.
- **Größe als Faustregel:** 3 bis 100 Mitarbeiter. Darunter fehlt oft das Budget, über 500 gibt es feste Lieferanten. Die Größe ist ein Band und für kleine Betriebe selten belegbar.
- **Keine Zielgruppe klar?** Zehn Wunschkunden aufschreiben und fragen, wo man diese zehn am ehesten findet. Die Antwort ist der Weg.

## Der Trichter

Die Liste muss nicht perfekt sein. Jede Stufe filtert für die nächste: Die Suche darf Beifang enthalten, die Qualifizierung der Kampagne sortiert aus, streng sind erst Stichprobe und Freigabe. Investiert wird in gute Suchmerkmale, nicht in stundenlanges Polieren einer schiefen Liste. Die einzige harte Grenze gilt auf jeder Stufe: Gesperrte Kontakte werden nie angefasst.

## Die Stichprobe

Vor der Übergabe 20 zufällige Leads von Hand prüfen, bei kleinen Listen alle. Je Lead eine Frage: Ist das plausibel ein möglicher Kunde nach dem Satz oben? Website und Fundstelle ansehen, nicht nach dem Namen raten.

- **16 von 20 oder mehr passen:** Als Richtwert ist die Liste gut.
- **Weniger als 16 von 20:** nicht nachpolieren, sondern die Ursache beheben. Suchmerkmal schärfen, anderen Weg proben, dann neu. Der Richtwert ersetzt nicht das Urteil des Nutzers: Bei einer schwer zu findenden Zielgruppe kann auch eine niedrigere Quote die beste erreichbare sein, dann sagst du das.
- Zeig dem Nutzer die Stichprobe: Firma, Website, passt oder passt nicht mit einem Halbsatz. Das Urteil gehört ihm.
- Keine Quote vortäuschen: Bei 12 geprüften Zeilen heißt es „9 von 12“, nicht „75 Prozent“.
- Zufällig heißt zufällig. Handverlesene Spitzentreffer sagen nichts über die Liste.

Die Schwelle gilt für die fertige Liste. Im Vergleich zweier Wege zählt, welcher mehr passende neue Firmen je Credit bringt.

## Was von einer Rohliste übrig bleibt

Richtwerte zum Planen, keine Zusage: Von 100 Rohzeilen bleiben nach Bestand und Sperren etwa 92, nach der Prüfung der Adressen etwa 78, nach der Stichprobe etwa 70, versandbereit etwa 55. Aus 5.500 Rohzeilen werden so rund 3.000 versandbereite Leads. Das ist normal. Die Rohmenge danach planen.

Eine Kampagne braucht Nachschub. Die nächste Liste entsteht, während die laufende versendet wird.

## Bestand, Dubletten und Sperren

- **Bestand zuerst abziehen, dann anreichern.** Jeder bekannte Lead, der trotzdem durch eine bezahlte Spalte oder Adresssuche läuft, ist verschenktes Geld. `check_leads_exist` prüft Adressen und Domains vor einem Import, die Wege von „Leads finden“ und `import_data_rows` gleichen selbst ab.
- **Dieselbe Firma ist nicht derselbe Lead.** Ein Treffer auf die Domain einer bekannten Firma ist eine Warnung, kein Ausschluss: Ein neuer Ansprechpartner ist ein neuer Lead. Im Vergleich zweier Wege zählt eine Firma trotzdem nur einmal.
- **Domains genau vergleichen.** `mueller.de` trifft `shop.mueller.de`, nie `baeckerei-mueller.de`.
- **Sperren gelten dauerhaft und im ganzen Workspace.** Wer sich abgemeldet hat, gebounct ist oder gesperrt wurde, trägt `do_not_contact` und kommt in keine Kampagne. Diesen Status nie zurücksetzen und nie durch eine neue Adresse derselben Person umgehen.
- **Ausschluss aus dieser Liste ist nicht Kontaktsperre.** Ein Fehltreffer, ein Wettbewerber oder ein Bestandskunde kommt nicht in diese Liste oder Kampagne. Den Kontaktstatus eines Leads änderst du deshalb nicht.
- **Was dauerhaft gesperrt gehört:** Bestandskunden und frühere Kunden, Wettbewerber, bereits Angeschriebene, jede Abmeldung. Bestandskunden, die nie ein Lead in DealSupply waren, kennt der Abgleich nicht: Der Nutzer nennt sie, und du nimmst ihre Domains aus der Liste, bevor sie in eine Kampagne geht. Abmeldungen außerhalb des Versands (Telefon, Brief, Antwort) trägt `mark_leads_contacted` mit `status="do_not_contact"` ein.
- **Nicht zu früh wieder anschreiben.** Dieselben Kontakte frühestens nach sechs bis zwölf Monaten erneut, und nur ohne Reaktion.

## Adressen

- **Persönliche Adresse vor Sammeladresse**, eigene Domain der Firma vor Freemail vor fremder Domain. Eine fremde Firmendomain im Impressum gehört meist der Webagentur.
- **Sammeladressen sind kein Ausschluss.** In Betrieben unter 20 bis 30 Mitarbeitern liest die Leitung `info@` oft selbst. Kennzeichne sie als Sammeladresse, gib sie nicht als persönliche aus.
- **Nie als Versandadresse**, wenn es eine andere gibt: Bewerbung, Jobs, Karriere, Datenschutz, Rechnung, Presse, Webmaster, Noreply.
- **Geratene Adressen** (nur aus einem Namensmuster gebildet) belegen keine Zuordnung. Auch ein gültiges Postfach ist ohne Fundstelle nicht die Adresse dieser Person. In einer Messung war knapp die Hälfte der geratenen Adressen unzustellbar. An einen Lead schreibst du nur eine Adresse, die eine Quelle gefunden hat.
- **Das Urteil der Prüfung:** „valid“ ist bestätigt. „catch_all“ heißt, die Domain nimmt alles an, das belegt kein einzelnes Postfach: getrennt als unsicher führen. „risky“ und „unknown“ sind unbestätigt. „invalid“ fällt weg.
- **Ziel im Versand:** Bounce unter 3 Prozent, besser unter 1. Über 5 Prozent wertet ein Postfachanbieter als Spam-Signal.
- **Keine alten Listen.** Was älter als sechs Monate ist, frisch beschaffen oder alle Adressen neu prüfen. Personen wechseln, Firmen schließen, Adressen verfallen.

## Website und Firmenname

- **Eine eigene Website** ist die eigene Domain des Betriebs, auch als Adresse bei einem Baukasten (`praxis.beispiel-baukasten.com`). **Keine eigene Website** sind Profile in Netzwerken, Linksammlungen, Buchungs- und Bewertungsportale, Branchenverzeichnisse, Terminlinks, Kurzlinks und der Karten-Link selbst. Der Server lehnt solche Zeilen ohne E-Mail ab (`platform_only_website`).
- **Händlerseiten auf Marktplätzen** sind kein Website-Feld. Erst die eigene Website der Firma suchen.
- **Firmenname für die Ansprache:** Rechtsform und Zusätze weg („Müller Bau“ statt „Müller Bau GmbH & Co. KG“), aber nur als eigenes Wort entfernen. Aus einem Suchtreffer-Titel wird kein brauchbarer Firmenname.
- **Vornamen nie raten.** Leer lassen, wenn die Quelle ihn nicht eindeutig liefert. Ein Inhaber wird nur dann zu Vor- und Nachname, wenn er eindeutig aus zwei Wörtern besteht. „und“, „&“, Komma oder Rechtsform im Feld: leer lassen.
- **Wer vertritt:** Inhaber, Geschäftsführung, Vorstand, Gründer. „Redaktionell verantwortlich“ ist oft eine Agentur, Prokura ist nicht die Leitung.

## Was kein Lead ist

Verzeichnisse und Bewertungsportale, Vermittlungs- und Auftragsportale, Jobbörsen, Marktplätze, Ketten und Preisvergleiche, Stadt- und Regionalportale, Verbände, Kammern und Innungen, Herstellerverzeichnisse mit Betrieben als Unterseiten, Franchise-Zentralen ohne Standort, Ratgeber- und Presseartikel. Sie tauchen in jeder Suche auf und gehören vor einer Spalte oder Adresssuche heraus, außer sie sind selbst die Zielgruppe (wer an Ketten, Portale oder Verbände verkauft, behält sie). Eine Liste typischer Fälle steht in `suchbegriffe.md`.

## Eine fremde Datei bereinigen

Bringt der Nutzer eine eigene Datei mit (alter Export, gekaufte Liste, Messeverzeichnis), ist das ein Import nach `outreach-import`. Vorher:

1. **Was ist eine Zeile?** Firma, Standort, Person, Profil oder Produkt. Nicht mischen. Mehrere Personen einer Firma bleiben getrennte Zeilen.
2. **Zeichensatz und Umlaute** prüfen (UTF-8, echte Umlaute).
3. **Eine Zeile, ein Lead:** eine eindeutige E-Mail, ohne E-Mail eine eindeutige eigene Website, bei Karteneinträgen die Place-ID.
4. **Website-Feld prüfen** nach den Regeln oben. Protokoll ergänzen.
5. **Adresse wählen**, wenn mehrere dastehen, nach den Regeln oben. Platzhalter verwerfen (Beispiel-Domains, technische Adressen von Baukästen, Adressen mit Umlaut vor dem @).
6. **Alter und Herkunft** festhalten. Älter als sechs Monate: Adressen neu prüfen.
7. **Nicht hochladen:** Namen und Profile von Rezensenten, rohe Antworten einer Quelle, Register- und Steuernummern. Koordinaten, Öffnungszeiten und Bilder nur, wenn der Auftrag sie braucht.
8. **Zusatzspalten bewusst mitnehmen:** nur, was die Auswahl ändert oder der Mail einen Aufhänger gibt. Beim Import brauchen sie eine Zuordnung, sonst gehen sie verloren (`outreach-import`).
9. **Bestand prüfen** (`check_leads_exist`), dann importieren, dann die Adressen prüfen lassen.

Schätzwerte einer Quelle (Umsatz, Besucher, Mitarbeiter) nie als Tatsache in eine Mail schreiben.
