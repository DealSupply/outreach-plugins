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

## Prüfen lassen: passt die Firma?

Das macht eine Kampagne, die nur prüft. Du liest dafür keine Websites, auch nicht kostenlos. Ausnahme ist eine ausdrücklich verlangte, nachprüfbare Angabe, etwa der Sitz im Impressum: Preis nennen, je Firma nachlesen, was abweicht oder offen bleibt, mit Zahl sagen. Ob die Firma sonst passt, beurteilst du dabei nicht. **Sag dem Nutzer zuerst: Es wird nichts verschickt, die Kampagne hat keine Mails.** Für eine Liste zum Anrufen braucht er mehr nicht.

1. **Kriterien in einem Satz bestätigen lassen:** wer passt, wer nicht. Daraus wird `target_customer_profile`.
2. **Freien Platz prüfen:** `campaigns` und `campaign_limit` aus `get_credit_balance`. Erlaubt das Konto nur eine Kampagne, sag, dass die Prüfung diesen Platz belegt, und frag vorher. Gibt es sie schon, frag, ob die Leads dort hinein sollen. Später bekommt dieselbe Kampagne die Mails.
3. **Kampagne anlegen,** mit `blueprint`. Nur mit `name` startet kein Lauf.

```json
{"tool": "create_campaign", "arguments": {"blueprint": {"schemaVersion": 1, "campaign": {"name": "Dachdecker Dortmund", "language": "de", "qualificationSettings": {"target_customer_profile": "Dachdeckerbetriebe in Dortmund, die selbst arbeiten. Kein Großhandel, keine Kette, nicht geschlossen."}}}}}
```

4. **Leads hinein:** `add_leads_to_campaign` mit `campaign_id` und `list_id`. Bestandskunden vorher herausnehmen.
5. **Nichts Bezahltes mitlaufen lassen:** `list_power_ups` lesen. Steht `stages.qualification` für eine bezahlte Suche auf `true`, nur nach ausdrücklichem Ja mit `set_power_up` für genau diese Stufe ausschalten. Sonst nicht starten.
6. **Schon angeschriebene Firmen prüft der Lauf nicht.** Nenne ihre Zahl vor dem Lauf (`count_leads` mit `place: campaign` und Filter auf `contact.status`) und in der Datei als „nicht geprüft“, statt sie wegzulassen.
7. **Höchstbetrag und Zahl der Leads nennen,** Ja abwarten, dann `start_lead_run` mit denselben Angaben, `quote_hash` und, wenn das Angebot ihn nennt, `approved_max_credits`. `fit_level` und `research_status` leer lassen, sonst findet die Auswahl keine Leads.

```json
{"tool": "quote_lead_run", "arguments": {"campaign_id": 7, "stages": ["qualification"], "select_by_filter": true, "fit_level": "", "research_status": ""}}
```

8. **Warten:** `get_lead_run_status`, bis der Lauf fertig ist.
9. **Nur die passenden ausgeben:**

```json
{"tool": "export_table", "arguments": {"table": "campaign:7", "purpose": "calling", "selection": {"filter": {"v": 1, "where": [{"field": "campaign.qualification", "op": "in", "values": ["highly_qualified", "qualified", "mid_qualified"]}]}}}}
```

- **Ungeprüfte mitgeben,** etwa angeschriebene: `not_started` und `failed` in den Filter dazunehmen und ihre Namen als „nicht geprüft“ nennen.
- **Kommen Ansprechpartner oder E-Mail dazu,** ergänze sie erst jetzt: `quote_table_fill` auf `campaign:7` mit demselben Filter.
- **Viele Firmen?** Lass zuerst zehn prüfen (`lead_ids`). Passt weniger als die Hälfte, erst den Suchweg ändern.
- **Bericht:** wie viele passen, wie viele nicht und warum, wie viele ohne Nummer. „9 von 12“, nicht „75 Prozent“.
- **Nicht lesbare Website:** „nicht prüfbar“, getrennt nennen. Sie belegt keine Schließung.
- Mails, Recherche oder Versand sind eigene Schritte, nur auf Wunsch.

## Was von einer Rohliste übrig bleibt

Plane mit der eigenen Probe. Zeige getrennt: Rohzeilen, eindeutige Betreiber, neue Firmen, belegte Pflichtmerkmale, bestätigte persönliche Adressen und tatsächlich gesetzte Versandadressen. Bei kleinen oder verzerrten Proben keine feste Ausbeute zusagen.

Eine Kampagne braucht Nachschub. Die nächste Liste entsteht, während die laufende versendet wird.

## Ausschließen: Bestandskunden und andere Firmen

`check_leads_exist` kennt nur Firmen, die schon Leads im Workspace sind. Kunden aus dem CRM kennt es nicht.

1. **Einmal fragen,** wenn der Nutzer nichts gesagt hat: „Gibt es Kunden oder andere Firmen, die nicht auf die Liste sollen? Eine Datei oder ein paar Websites reichen.“ Sagt er nein, geht es weiter.
2. **Abgleichen** nach Domain, nicht nach Namen: `python3 -I scripts/ausschluss.py --kunden kunden.csv --leads leads.csv`. `leads.csv` ist der Export der Liste (`export_leads` mit `list_id`). Ohne Skript selbst vergleichen. Private Postfächer (gmail.com, gmx.de) sperren nur diese Adresse. Zeilen ohne Website oder E-Mail kann niemand abgleichen: Zahl nennen.
3. **Vor dem Import** weglassen. Landen Funde von selbst in der Liste (Kartensuche), danach mit `remove_table_rows` herausnehmen, bevor du Lücken füllst. Sag vorher, dass die Suche sie trotzdem finden und berechnen kann.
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

### Persönliche Adresse finden

Der Weg ist die Suche „E-Mail des Ansprechpartners“ der Tabelle (`quote_table_fill`), dieselbe wie in der App. Eine einzelne Quelle aus dem Datenkatalog ersetzt sie nicht: Sie fragt nicht weiter und trägt nichts in die Spalte ein.

- **Vorher:** Vor- und Nachname der Person und die richtige Website der Firma. Fehlt die Person, bietet das Angebot die Suche nach ihr mit an.
- **Vor dem Ja nennst du zwei Angaben aus dem Angebot:** was ein Fund kostet (`pays.text`) und den Höchstbetrag (`max_credits`). Nie einen Preis aus dem Gedächtnis, er kann sich ändern.
- **Ohne Fund kostet es nichts.** Ein Fund ist nur eine bestätigte Adresse dieser Person bei dieser Firma. Unsichere Adressen, allgemeine wie info@ und solche auf fremder Domain sind keiner.
- **Unsichere Adressen zeigt die App nicht.** Biete sie nicht an und kündige sie nicht an.
- **Nichts gefunden** heißt: keine bestätigte Adresse. Sag nicht, die Person habe keine. Bilde keine aus dem Namen.
- **Wie gesucht wird,** erklärst du nur so weit, wie es das Angebot tut. Anbieter nennst du nicht.

### Direkte Nummer des Ansprechpartners

Handynummer oder Durchwahl der Person, in der eigenen Spalte „Direkte Nummer“ („contact:direct_phone“). „Telefon“ bleibt die Nummer der Firma.

- **Gibt es die Suche hier?** Nur, wenn `get_table` die Spalte zeigt und das Angebot von `quote_table_fill` sie nennt. Sonst sagst du vor dem Preis, dass es sie in diesem Konto nicht gibt und „Telefon“ nur die Nummer der Firma sucht.
- **Vor dem Ja sagst du:**
  - den Preis (`pays.text`) und den Höchstbetrag (`max_credits`) aus dem Angebot. Eine Nummer von der Website kostet weniger als eine eingekaufte, der Höchstbetrag rechnet mit eingekauften. Ohne Treffer kostet es nichts.
  - dass ohne LinkedIn-Profil der Person kaum etwas eingekauft werden kann. Viele Zellen bleiben also leer.
- **Nötig sind Vor- und Nachname.** Fehlt der Ansprechpartner, zuerst ihn suchen.
- **Im Zweifel keine Nummer.** Eine leere Zelle heißt nur, dass keine sicher genug war. Nichts anderes dafür eintragen, auch nicht die Zentrale.
- **„Nicht bestätigt“** heißt: Wir wissen nicht, ob die Nummer noch vergeben ist. „Festnetznummer“ heißt: Dort kann jeder abnehmen.
- **Nie versprechen,** dass eine Nummer sicher zur Person gehört, auch nicht ohne Hinweis an der Zelle.

## Website und Firmenname

- Eine eigene Website ist ein erreichbarer Auftritt des Betriebs, etwa `praxis.baukasten.example` (fiktiv). Terminlinks, Buchungsportale, Netzwerke und Kurzlinks sind keine eigene Website. Profil separat mitführen. Die Regeln für Place-ID und E-Mail richten sich nach `outreach-import` und der Serverversion.
- **Händlerseiten auf Marktplätzen** sind kein Website-Feld. Erst die eigene Website der Firma suchen.
- **Firmenname:** Original bewahren. Rechtsform nur als eigenes Wort aus einer gesonderten Kurzfassung entfernen. Ein Suchtreffer-Titel ist kein Firmenname.
- **Vornamen nie raten.** Leer lassen, wenn die Quelle ihn nicht eindeutig liefert. Ein Inhaber wird nur dann zu Vor- und Nachname, wenn er eindeutig aus zwei Wörtern besteht. „und“, „&“, Komma oder Rechtsform im Feld: leer lassen.
- **Wer die Firma führt:** Das kann auch ohne Berufsbezeichnung klar sein: wer eine GmbH, UG oder GbR laut Impressum vertritt, oder beim Einzelunternehmen der Name im Betreiberblock. Lies dafür das ganze Impressum. Nicht gemeint sind Datenschutzbeauftragte, Prokura, die Agentur der Website und wer nur für den Inhalt verantwortlich ist, wenn die Firma jemand anderen nennt. Schreib die Position so, wie sie dort steht, und such die E-Mail wie bei jeder anderen Person.
- **Rolle belegen:** Inhaber, Geschäftsführung, Gesellschafter und redaktionell Verantwortliche sind nicht austauschbar. Keinen Titel dazuerfinden: Steht dort „Vertreten durch“, bleibt es dabei. Eine gesuchte Fachrolle, etwa Einkaufsleitung, muss ausdrücklich belegt sein.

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

### Nur Name und Ort in der Datei

Ein Lead braucht eine E-Mail, eine eigene Website oder eine Google-Place-ID. Zeilen nur mit Name und Ort lehnt der Import ab. Wirf sie nicht weg: Sag vorher, wie viele das sind, und such ihre Website. Mit deiner eigenen Websuche kostet das nichts, für die Lücken gibt es die Karte.

1. **Zeilen mit E-Mail oder Website** gleich importieren. Vom Rest erst 5 Firmen probieren, das Ergebnis zeigen, dann die übrigen.
2. **Eigene Websuche** mit Firma und Ort, bei Lücken noch einmal mit „Impressum“. Sicher ist ein Treffer nur, wenn Firma und Ort im Impressum stehen, am besten mit einer Telefonnummer aus der Datei. Nie Verzeichnisse, Profile in Netzwerken oder gleichnamige Firmen in einem anderen Ort nehmen, nie eine Domain raten.
3. **Lücken auf der Karte,** oder wenn du keine Websuche hast: `search_data_tools` mit „google maps place“, eine Firma je Abruf, `get_data_tool` lesen. Preis nennen und Ja abwarten (`open_data_order`). Reserviert wird je Abruf deutlich mehr, als gebucht wird: `max_credits` nach der Beschreibung setzen, nacheinander abrufen.
4. **Eingaben,** wenn die Quelle sie so nennt: „query“ der Firmenname aus der Datei, „location“ als „Ort, Deutschland“, „language“ „de“. Betriebe ohne Website nicht herausfiltern („website“ auf „allPlaces“).
5. **Abgleichen, jede Firma.** `found: true` heißt nur, dass irgendein Eintrag kam. Übernimm ihn, wenn Name **und** Ort passen, dazu Telefon oder Straße, falls die Datei sie nennt. Der Nachbarort zählt nur mit gleichem Namen und gleicher Branche. Eine Ladesäule, ein Wohnhaus oder eine andere Firma im selben Ort ist kein Treffer.
6. **Passende übernehmen** mit `import_leads`: Name aus der Datei, „place_id“, Telefon und die eigene Website. Steht als Website nur „/url“, weglassen.
7. **Unsicheres bleibt offen.** Zeig es als kurze Tabelle: Firma und Ort aus der Datei, gefundene Website oder Eintrag, was nicht passt. Der Nutzer entscheidet.

Zwei Proben vom 25.12.2026, je eine Datei. Websuche: Bei 29 von 36 Firmen stand die richtige Website unter den ersten Treffern, mit „Impressum“ kamen 3 von 4 Nachzüglern dazu. Karte: 37 von 40 Firmen richtig, die drei falschen kamen ebenfalls mit `found: true`. Gebucht wurden 0,028 Credits je Firma, reserviert 0,35. Ein Hinweis, keine feste Quote.

### Wem die Werte aus der Datei gehören

Importierst du die Datei, gelten in der App als deine Werte, was in Wahrheit vom Nutzer kommt. Versprich deshalb keinen Schutz:

- **Suchen der Tabelle** füllen Lücken und lassen seine Werte stehen.
- **Du selbst** kannst sie mit `write_table_cells`, `bulk_set_lead_attributes` oder `apply_data_tool` ersetzen, ohne dass die App nachfragt. Tu das nur nach einem Ja, mit altem und neuem Wert.
- **Fest geschützt** sind sie, wenn der Nutzer die Datei selbst in der App hochlädt (mit der gemeinsamen Tabelle wartet dein anderer Wert dann als „Bitte prüfen“) oder einen Wert dort von Hand einträgt. Sind ihm die Werte wichtig, biete ihm das vor dem Import an.

## Eintragen und zeigen

- **Was du für eine Liste gesucht hast, trägst du in derselben Runde dort ein,** etwa Follower oder Bewertungsnoten, und sagst, in welcher Spalte es steht. Einen Wert aus dem Katalog trägst du am besten über die Spalte mit `source` und `path` ein (`tabellen.md`), dann stimmt die Herkunft. Eine Fundseite nie erfinden. Wollte der Nutzer nur eine Auskunft, biete das Eintragen an.
- **Vor „unbekannt“ die naheliegende Unterseite lesen:** bei offenen Stellen die Karriereseite, bei Rechtsform und Inhaber das Impressum, beim Gründungsjahr „Über uns“. Kostet das Lesen, gilt das Ja zum Preis. Danach „unbekannt“, nie „hat keine“.
- **Ein Jahr ist nur dann das Gründungsjahr, wenn die Seite die Gründung der Firma nennt.** „Seit 2009 leitet Frau Muster die Praxis“ und „20 Jahre Erfahrung“ meinen eine Person: leer lassen.
- **Die Spalten des Auftrags sind sichtbar,** bevor du den Link gibst. Sieh mit `get_table` nach und blende Fehlendes ein: `edit_table` mit `changes: [{"show": "<Spalte aus get_table>"}]`, bei Bedarf mit `move` nach vorn. Das gilt für alle, die die Tabelle sehen. Andere Spalten blendest du nicht ungefragt aus.
- **Die Reihenfolge passt zum Auftrag.** Bei „die 15 bestbewerteten“ stehen die besten oben. Deine Sortierung in `get_table` sieht der Nutzer nicht: Sag ihm, nach welcher Spalte er sortiert, oder biete eine gespeicherte Ansicht an. Sie braucht einen Filter auf diese Liste, sonst zeigt sie alle Leads des Kontos: `save_lead_view` nach „Filter und Ansichten“ in `outreach-lists`, vorher mit `count_leads` nachzählen.
