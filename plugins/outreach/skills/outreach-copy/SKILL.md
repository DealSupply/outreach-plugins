---
name: outreach-copy
description: 'Use when user says "Cold-Mail schreiben", "Cold-Mail prüfen", "Copy prüfen", "Kampagnen-Copy", "Sequenz schreiben", "Betreffzeile", "Opener", "Intro-Prompt", "hallo-Prompt", "gewähltes Marketing-Offer formulieren", "Angebotssatz schärfen", "Feinheiten-Satz", "angebot_ausfuehrung", "Angebot je Lead", "A/B-Test", "Betreff-Test", "Intro-Test", "Follow-ups schreiben", or wants to write, review or fix the copy of an outreach campaign. Not for a small targeted change (one subject, sentence, paragraph or variable instruction of an existing campaign): that is outreach-kampagne-aendern. Die Copy-Regeln liest der Skill aus der App (get_copy_rules); er führt das Gespräch zum Angebot (Offer-Karten A-E, Werttest, fester zweiter Satz je Karte), baut den Blueprint (Platzhalter, Prompts der Variablen, „Angebot je Lead“, Tests für Erfahrene) und prüft ihn als Ganzes. outreach-campaign, outreach-generate und outreach-verify laden diesen Skill verbindlich.'
---

# Outreach Copy — Angebot, Blueprint und die Copy-Regeln der App

Dieser Skill gilt für alles, was über den Outreach-MCP an Text entsteht: Sequenz (Betreff und Body jedes
Steps), die Prompts der AI-Variablen `hallo` und `intro` (mit „Angebot je Lead“ dazu
`angebot_ausfuehrung`) und die pro Lead erzeugten Werte. Er gilt verbindlich für:

| Skill | Wann diesen Skill laden |
|---|---|
| `outreach-campaign` | bevor eine Zeile Sequenz oder Variablen-Prompt entsteht (`create_campaign`, `edit_campaign`) |
| `outreach-kampagne-aendern` | nur wenn neu geschrieben wird (eine ganze Mail, eine angehängte Mail, eine neue Variable oder Variante, Anrede oder Sprache umstellen); für eine kleine Änderung nicht |
| `outreach-generate` | nicht für die Werte: die Regeln eines Leads trägt `get_lead_data` (`lead.emailGeneration.systemPrompt`); nur um einen Variablen-Prompt zu prüfen, den passenden Teil lesen |
| `outreach-verify` | für die Prüfung der Sequenz einer Kampagne; die Werte eines Leads prüfen die Agents gegen `lead.emailGeneration.systemPrompt` |

**Die Copy-Regeln stehen nur in der App.** Betreff, Intro, Mail 1 bis 4, Anrede, Ausgabe und Formales
liest du mit `get_copy_rules`, nie aus diesem Skill und nie aus dem Gedächtnis. Hier steht nur, was die
App nicht liefert: das Gespräch zum Angebot (Offer-Karten, Werttest, die festen Sätze je Karte), der Bau
des Blueprints (Platzhalter, Prompts der Variablen, Station von „Angebot je Lead“, Tests für Erfahrene),
welcher Teil der Regeln wann zu lesen ist, und die Prüfung des ganzen Blueprints. Offer-Lehre:
`references/marketing-offer.md`. Ein vollständiger Blueprint: `references/beispiel-blueprint.md`. Tests in
Mail 1 und „Angebot je Lead“: `references/fuer-erfahrene.md`. Hintergrund, warum die Regeln so sind:
`references/copy-lehre.md`.

## Einrichtung und Copy trennen

Für eine neue Kampagne gilt zuerst die Weiche in `outreach-campaign`. Auf dem optionalen Einrichtungsweg nur Antworten und die Vorschau der App nutzen. Keine zweite Sequenz, Variablen-Prompts oder eigenen Mailtexte erzeugen. Die folgenden Anleitungen für den Blueprint gelten nur auf dem Blueprint-Weg. Fachliche Angebotsberatung und ein bereits gewählter Lieferumfang bleiben nutzbar.

## Einstieg mit oder ohne Auswahl

Geht es erst um das Werkstück, an `outreach-offer` abgeben. Mit `Offer-Briefing v1` nicht zurückverweisen. Die gewählte Zusage, Zielgruppe, Detail, Belege und Sprache direkt übernehmen. Für die Musterauswahl erst das Verzeichnis `get_copy_rules()` für den Kontext lesen, dann `parts=["intro"]` und `parts=["mails"]` vollständig und versionsgleich. Fehlt der Zugriff, beim fachlichen Briefing bleiben. Die App ist die einzige normative Copy-Quelle.

Nach der Wahl standardmäßig drei **Textmuster für dieselbe Zusage** anbieten. Bei der gewünschten Vorarbeitsform im Deutschen jeweils zwei Absätze: „Deswegen … erstellt.“ und „Ich bin gerade noch an den letzten Feinheiten …“ mit genau einem konkreten Detail. Der Anfang „Deswegen“ gehört zum Muster, nicht zur Wahl: Wie der Satz in der Kampagne beginnt, steht unter „Anfang der Überleitung“. Unterschiede in der Beschreibung des Werks oder der Perspektive zeigen, keine neuen Leistungen, Referenzen oder Zahlen erfinden. Favorit knapp begründen. Keine Produktionsabfrage, kein Warnblock. Bei festen Sätzen die gesperrten Teile unverändert lassen, Alternativen nur für offene Teile. Die Muster sind weder ein Prüfvermerk noch Aktivierung von A/B-Tests. Für übernommene Kampagnentexte gelten die tatsächliche Lieferzusage, Sprache, Anrede und festen Sätze nach den App-Regeln. Ein Muster ist kein Beleg für Arbeit an konkreten Empfängern. Nach Auswahl des Texts an `outreach-campaign`, nicht automatisch zur Produktion.

## Die Regeln aus der App (`get_copy_rules`, ab MCP 4.45.0)

**Ohne die Regeln der App wird keine Copy geschrieben.** Fehlt `get_copy_rules` in der Tool-Liste (keine
Verbindung zur App, oder ein Server vor MCP 4.45.0), dem Nutzer klar sagen: „Mir fehlen die Copy-Regeln von
DealSupply, weil die Verbindung zur App fehlt bzw. dein Server sie noch nicht liefert. Ohne sie schreibe ich
keine Mails nach einer alten Fassung.“ Dann anbieten: die Verbindung einrichten (`outreach-setup`), den
Server bzw. das Plugin aktualisieren (`outreach-update`) oder die Texte in der App mit dem Assistenten
schreiben. Nie eine ältere Fassung aus dem Gedächtnis, aus früheren Gesprächen oder aus Dateien nehmen. Das
Gespräch zum Angebot (unten) geht auch ohne Verbindung.

So wird gelesen:

1. **Was zu lesen ist, hängt von der Aufgabe ab.**

   | Aufgabe | Aufruf |
   |---|---|
   | eine **kleine Änderung**: eine Stelle einer bestehenden Kampagne, also ein Betreff, ein Satz, ein Absatz oder die Anweisung einer Variable | nur den passenden Teil samt Prüfliste (Tabelle „Welcher Teil wofür“ unten); Tabelle der Änderungen in `outreach-kampagne-aendern` |
   | alles andere: eine ganze Mail, mehrere Absätze, eine neue Kampagne, eine leere Kampagne füllen, eine neue Mail, Variable oder Variante, Anrede oder Sprache umstellen, eine ganze Sequenz prüfen | die ganzen Regeln in zwei Aufrufen: `get_copy_rules(parts=["intro"], …)` und `get_copy_rules(parts=["mails"], …)` |
   | die Werte **eines Leads** schreiben oder prüfen (`outreach-generate`, `lead-agent`, `verify-agent`) | nichts von hier: `get_lead_data` trägt dieselben Regeln schon in `lead.emailGeneration.systemPrompt` |
   | nur wissen, welche Teile es gibt | `get_copy_rules()` ohne `parts`: das Verzeichnis ohne Regeltext |

   `["all"]` nicht in einem Aufruf: Rund 65.000 Zeichen schneiden manche Umgebungen ab
   (`chars_total` zeigt, wie viel ankam). Klein ist eine Stelle: ein Betreff, ein Satz, ein Absatz oder
   die Anweisung einer Variable (so steht es auch in der Beschreibung von
   `get_copy_rules`); alles andere ist neu schreiben und holt die ganzen Regeln. Nur die Wartezeit einer
   Mail zu ändern, berührt keinen Text und braucht keine Regeln.
2. **Zur Kampagne lesen.** Bei einer bestehenden Kampagne `campaign_id` mitgeben: Dann gelten ihre
   Sprache und Anrede, und `fixed_mail_text` bringt ihre festen Sätze mit. Freigegebene feste Sätze einer
   Kampagne gehen jeder Regel vor. Ohne Kampagne (neue Kampagne) `language` (`de`, `en`) und
   `salutation` (`du`, `sie`) nach dem, was der Nutzer gewählt hat; Englisch hat keine Anrede und eigene
   Regeln (natürliches US-Englisch, nie aus dem Deutschen übersetzt). Der Recherchebericht bleibt in beiden
   Sprachen deutsch. Ohne Kampagne dazu `country` mitgeben, das Land der Empfänger als ISO-Code (`DE`,
   `AT`, `CH`, `LI` …, ab MCP 4.100.0); mit `campaign_id` gilt das Land der Kampagne. Die Antwort nennt
   `country`, `mail_form` (die Form, die gilt) und `mail_form_rule`. Ist `mail_form_rule` gesetzt, geht sie
   jeder anderen Regel zu Grußwort, Komma, groß oder klein weiter, ss oder ß und Grußformel vor. Bei der
   Standardform ist sie `null`.
   Steht `claim_guardrails_rule` in der Antwort (ab MCP 4.120.0, nur bei einer Kampagne mit Eintrag unter
   „Was die Mail nie behauptet“), sind das Verbote des Kunden: Sie gelten für jeden festen Satz und jede Variante.
3. **Die Regeln sind für die App geschrieben.** Sie nennen Blöcke aus deren Prompt (etwa `FESTER
   MAILTEXT`, `KAMPAGNE`, `WEBSITE-BEFUND`); `reading_notes` sagt, wo diese Daten über den MCP liegen.
4. **Prüfen mit der Prüfliste des Teils.** Jeder Teil kommt mit `checklist`. Sie ist noch ein Entwurf
   (`checklist_status: "draft"`): Sie ergänzt die Regeln, ersetzt sie nicht. Geprüft wird gegen Regeln
   und Prüfliste, bevor ein Text gezeigt oder gespeichert wird.
5. **Nicht abschreiben.** Den Wortlaut nicht in eigene Dateien, Notizen oder Prompts kopieren und nicht
   umformulieren, sondern bei Bedarf neu lesen. Ein Variablen-Prompt trägt nur, was für diese Kampagne
   gilt (Abschnitt „Prompts der AI-Variablen“); die allgemeinen Regeln gibt die App ihm beim Schreiben
   selbst mit.
6. **Ein Teil, den der Server nicht kennt,** steht unter `warnings` und ist kein Fehler; `parts_available`
   nennt die Teile.

### Welcher Teil wofür

| Thema | `parts` |
|---|---|
| Betreff von Mail 1, Betreff-Test (Variante B) | `["subject"]` |
| Aufbau von Mail 1: Reihenfolge, Überleitung und Angebot, zweiter Satz, Schlussfrage, kein Pitch | `["mail_1"]` |
| Erinnerung (Mail 2), neuer Winkel mit Beleg (Mail 3), Abschied (Mail 4), je mit Wortlimit und Formalem | `["mail_2"]`, `["mail_3"]`, `["mail_4"]`, nur bei einer Sequenz mit genau vier Mails; sonst `["sequence"]` bzw. `["mails"]`. Ein `mail_5` gibt es nicht |
| ganze Sequenz: Wortlimits, Wartezeiten, Threads, Dringlichkeit, kürzere oder längere Sequenzen | `["sequence"]` |
| Formales: Plain Text, Links, Grußformel mit `{{accountSignature}}`, Abmeldezeile, keine Opt-out-Fachsprache | `["formal"]` |
| Anrede: Begrüßung, du oder Sie, Fallback ohne Person, `hallo`-Prompt | `["salutation"]`; für die zweite Person derselben Firma (Kampagnen mit zwei Personen je Firma) `["second_person"]` |
| Ausgabe: Gedankenstriche, Anführungszeichen, Umlaute, keine internen Begriffe | `["output"]` |
| Rangfolge bei Widerspruch (Wahrheit, Anrede, Prompt, Beispiele) | `["precedence"]` |
| Intro: Anker und Reihenfolge, Schluss, Muss und Nie, Varianten, Beispiele | `["intro"]` (oder einzeln `intro_anchor`, `intro_close`, `intro_rules`, `intro_variants`, `intro_examples`) |
| Intro mit Winkel `chance` | `["intro"]`: Der Teil `chance` ist darin enthalten und gilt nie allein, nur zusammen mit den übrigen Intro-Regeln |
| Routing-Absatz im Abschied | `["routing"]` |
| eigene Anweisung „Angebot je Lead“ | `["mail_1"]` |

## Ziel und Grundsatz

Aus den Angaben des Nutzers entsteht eine Cold-Mail-Kampagne für die erste Aussendung: eine
Entry-Mail, die wie eine persönliche Nachricht wirkt, und drei Follow-ups mit je einer Aufgabe.
Ziel ist eine Antwort, kein Klick und kein Termin in Mail 1.

- Nur verwenden, was der Nutzer im Gespräch angegeben hat (Angebot, Zielgruppe, Absender, Belege,
  Kapazitäten) oder was die Recherche pro Lead liefert. Keine Zahlen, Namen, Referenzen oder
  Fristen erfinden. Wo Angaben fehlen, allgemeiner formulieren oder beim Nutzer nachfragen.
- Ein konkreter Türöffner entscheidet mit, ob eine Antwort naheliegt. Ohne konkretes Deliverable keine Copy:
  erst das Offer schärfen (siehe unten), dann schreiben.

## Anrede im Blueprint

Wie gegrüßt und angesprochen wird, sagt der Teil `salutation`; was für die zweite Person derselben Firma gilt, der Teil `second_person`. Für den Bau gilt:

- `emailAgentConfig.salutation` immer ausdrücklich setzen: `du` (Standard, auch bei Praxen, Kanzleien
  und generischen Adressen) oder `sie` (nur, wenn der Nutzer es für die Kampagne wählt, nie je Lead). Den
  Wert `team`, den der Server noch annimmt, setzt dieser Skill nie. Englische Kampagnen kennen kein du/Sie.
  Bei einer englischen Kampagne lässt du `salutation` ganz weg.
- Der feste Text trägt dieselben Pronomen wie der gewählte Modus und nennt den Empfänger nur mit einer
  Bezeichnung, die auf jeden Lead der Liste passt. Mischt die Zielgruppe Firmen und Einzelpersonen
  (Agenturen und Freelancer, Praxen und Einzelbehandler), heißt es „dein Business“, „deine Kunden“ oder
  „für dich“ statt „deine Agentur“ bzw. „deine Praxis“.
- Die Anrede kommt immer aus `{{ai.hallo}}`, nie aus `{{lead.firstName}}` oder `{{custom.vorname}}`:
  `{{lead.firstName}}` gibt es, es ist aber leer, sobald die Person nicht sicher bekannt ist, und ein
  leeres Feld ergibt „Hallo ,“. `{{firstName}}` und `{{companyName}}` ohne `lead.` bleiben als Rohtext
  stehen. Liegt der Vorname als Custom-Attribut aus dem Import vor (Schlüssel
  zeigt `get_lead_data` unter `customAttributes`), nennt der `hallo`-Prompt ihn als Quelle.

## Schritt 1: Offer-Typ wählen

Die Auswahl aus `outreach-offer` legt den Inhalt fest. Geschenk, Geschäftschance und Überraschungseffekt sind keine Karten A, B oder C. Die Nummer und die Herstellungszeit einer Idee entscheiden nicht über ihren Wert. Bei der Formulierung den Nutzen der bestätigten Zusage konkret machen, keine zusätzlichen Leistungen oder Ergebnisse versprechen. Die Karten unten betreffen die Form der Mail, nicht die erneute Wahl eines Geschenks.

Der Marketing-Offer ist nicht die Dienstleistung des Nutzers, sondern der Türöffner: das
konkrete, greifbare Ding, das den Erstkontakt trägt. Wähle GENAU EINE Karte und begründe die
Wahl dem Nutzer in einem Satz.

Empfohlen ist genau eine Karte, nach derselben Regel wie in der App: **C**, wenn das Ergebnis je Lead
mit KI in 5 bis 10 Minuten Nutzerzeit bis morgen lieferbar ist, **sonst A**. E nur, wenn der Absender
belegt regelmäßig Anfragen für die Zielgruppe hat, B nur bei einem neuen Angebot mit echt begrenzten
Plätzen, D nur mit Beleg. C, A, E und B stehen immer zur Wahl, auch wenn sie nicht empfohlen sind; D
ohne Beleg passt nicht.

| Karte | Passt, wenn | Passt nicht, wenn |
|---|---|---|
| C: Konkretes Deliverable (in der App „Schon erledigte Vorarbeit“) | das Ergebnis zum einzelnen Lead passt und mit KI in 5 bis 10 Minuten Nutzerzeit bis morgen lieferbar ist | es je Lead mehr als 5 bis 10 Minuten Nutzerzeit braucht oder nicht bis morgen lieferbar ist (dann A) |
| A: Kostenlose Teildienstleistung („Kostenlose Teilleistung“) | die Teilleistung nach der Antwort lieferbar ist, vorab für jeden Lead aber zu aufwendig | sich das Ergebnis je Lead schon bis morgen mit KI erstellen lässt (dann C) oder die Leistung ein Gespräch, eine Analyse oder ein Audit ist |
| E: Partner gesucht | der Absender nachweislich regelmäßig Anfragen für die Zielgruppe hat | es keinen Beleg für echte Anfragen gibt |
| B: Tester/Pilotprojekt („Pilotprojekt“) | das Angebot neu ist, mit wenigen Referenzen und echt begrenzten Plätzen | das Angebot schon breit läuft oder die Plätze nicht wirklich begrenzt sind (künstliche Knappheit) |
| D: Förder-Hook („Förderung“) | der Nutzer Programm und Quote nennt oder seine Website sie nennt | Programm oder Quote nicht belegt sind: eine Förderquote zu nennen wäre geraten |

Ohne abweichende bestätigte Fassung gilt der Angebotssatz der App zur Karte (bei C und A wählt die KI
seinen Anfang je Lead, siehe „Anfang der Überleitung“ darunter):

| Karte | du | Sie |
|---|---|---|
| C | „Deswegen war ich so frei und habe dir [Deliverable] erstellt.“ | „Deswegen war ich so frei und habe Ihnen [Deliverable] erstellt.“ |
| A | „Genau deshalb bieten wir aktuell für eine Handvoll [Empfänger] in [Region] [Deliverable] an.“ | gleich |
| B | „Genau solche [Empfänger] suchen wir gerade. Wir starten [Pilotprojekt] mit einer Handvoll [Empfänger] in [Region].“ | gleich |
| D | „Wusstest du, dass [Träger] aktuell bis zu [Quote] der Kosten für [Leistung] übernimmt?“ | „Wussten Sie, dass …“ |
| E | „Genau solche [Empfänger] suchen wir als Partner. Wir haben regelmäßig [Anfragen], die zu dir passen würden.“ | „… die zu Ihnen passen würden.“ |

Englisch: C “So I went ahead and put together [deliverable] for you.”, A “That's exactly why we're
currently offering [deliverable] to a handful of [recipients] in [region].”, B “That's exactly the kind
of [recipients] we're looking for right now. We're launching [pilot project] with a handful of them in
[region].”, D “Right now, businesses like yours can get up to [rate] of the cost of [service] covered
through [funder].”, E “That's exactly the kind of [recipients] we're looking for as partners. We
regularly get [inquiries] that would be a great fit for you.”

**Anfang der Überleitung (Karte C und A, ab MCP 4.96.0):** „Deswegen“ und „Genau deshalb“ behaupten
einen Grund, den das Intro selten liefert. Deshalb wählt die KI den Anfang je Lead passend zum Intro,
der Rest des Satzes bleibt für alle Leads gleich:

- Zuerst den ganzen Angebotssatz der Kampagne schreiben. Ob er mit „Damit das …“ oder mit „Deswegen“
  bzw. „Genau deshalb“ beginnt, sagt der Teil `mail_1`.
- Im Body steht `{{ai.uebergang}}` statt des Anfangs bis einschließlich „ich“ oder „wir“: bei C
  `{{ai.uebergang}} so frei und habe dir [Deliverable] erstellt.`, bei A `{{ai.uebergang}} aktuell für
  eine Handvoll [Empfänger] in [Region] [Deliverable] an.`, englisch (C) `{{ai.uebergang}} went ahead
  and put together [deliverable] for you.`
- Dazu die Variable `uebergang` direkt nach `intro`. Ihr Prompt ist genau der ganze Angebotssatz, sonst
  nichts; die Regeln für die Auswahl setzt der Server ein.
- Ohne die Variable, mit dem ganzen Satz im Body: bei B, D und E, mit „Angebot je Lead“ (den Satz setzt
  DealSupply), bei einem Satz, den der Nutzer ausdrücklich wörtlich so will, und vor MCP 4.96.0. Ein
  älterer Server kennt die Variable nicht, die KI schriebe den ganzen Satz hinein und er stünde doppelt
  in der Mail. Bestehende Kampagnen mit festem Satz werden nicht umgestellt.

Die Klammern füllst du beim Schreiben der Sequenz aus den Angaben des Nutzers; im fertigen Text
steht keine Klammer mehr. [Empfänger] ist die Zielgruppe im Plural („Praxen“, ohne Angabe
„Betriebe“), [Region] die Region (ohne Angabe „deiner Region“, Sie „Ihrer Region“). Es heißt „eine
Handvoll“, nie eine erfundene Anzahl; eine Anzahl („20 Firmen“) nur, wenn die Lieferzusage des
Nutzers sie trägt. [Träger] nennt Programm oder Träger, wie der Nutzer sie schreibt („das Land
Baden-Württemberg“), ohne Angabe „der Staat“; [Quote] die belegte Quote ohne „bis zu“ („50 %“), das
„bis zu“ steht schon im Satz. [Deliverable], [Pilotprojekt] und [Anfragen] passen grammatisch in die
Lücke: bei B ohne eigenes „mit“ und ohne Wort aus dem Satz drumherum („starten“, „Handvoll“), bei E
ohne „regelmäßige“ und ohne eigenen Relativsatz, Anfragen von Kunden der Empfänger, nie von den
Empfängern selbst.

Das Offer muss ALLE drei Punkte erfüllen, sonst umformulieren:

- **No-Brainer:** Würde ich selbst auf diese Mail antworten?
- **Kein Commitment:** Der Empfänger muss NICHTS tun außer antworten. Kein Call buchen, kein
  Formular, kein Download.
- **Konkret:** „Kostenloses Google Ads Setup“ statt „Kostenlose Beratung“.

Werttest: Das Offer spart erkennbar Zeit, spart Geld oder bringt Geld.

VERBOTEN als Offer (Sales Calls in Verkleidung): „Analyse“, „Audit“, „Potenzial-Check“,
„Erstgespräch“, „Beratung“, „Strategiegespräch“. Immer ein Deliverable statt eines Gesprächs.
Bei Karte D Quoten immer als Spanne („bis zu 100 %“), nie als Zusage.

## Der Marketing-Offer (Türöffner)

Das konkrete, vorbereitete Asset, das sich mit AI-Unterstützung realistisch vorbereiten lässt
(z. B. „ein kompletter Webseitenentwurf inklusive Buchungssystem“, „eine fertige
Werbekampagnen-Struktur“, „eine Lead-Liste inklusive Outreach-Sequenz“, „ein
30-Tage-Content-Plan“). Quellen in dieser Reihenfolge:

1. Das Marketing-Offer, das der Nutzer im Gespräch selbst benennt: 1:1 übernehmen, nur
   sprachlich glätten.
2. Sonst aus dem Angebot des Nutzers abgeleitet (seine Leistungen und Kanäle aus dem Gespräch).
3. Sonst einen Vorschlag nach der Empfehlungsregel (C, sonst A) machen und vom Nutzer bestätigen lassen.

Regeln:

- In Mail 1 steht GENAU EIN Marketing-Offer mit GENAU EINEM CTA, der die Antwort auslöst.
- Bei Karte C als bereits erledigte Arbeit formulieren („war so frei und habe … erstellt“),
  nicht als Absicht. Reziprozität wirkt erst, wenn das Geschenk schon existiert. Bei Karte A ist
  das Deliverable ein Angebot („bieten … an“), nie erledigte Arbeit.
- Kein „Lass uns mal sprechen“ ohne vorbereiteten Mehrwert.
- Die Überleitung verbindet das Lob mit dem Offer (Schritt 1, „Anfang der Überleitung“).
- Das Offer steht NUR in Mail 1. Follow-ups wiederholen es nicht.

## Feste Sätze je Karte in Mail 1

Wie Mail 1 aufgebaut ist (Anrede, Intro, Überleitung mit Angebot, zweiter Satz, Schlussfrage, Gruß,
Abmeldezeile) und was dort nie stehen darf, sagt der Teil `mail_1` (Formales: `formal`). Hier stehen die
festen Sätze, die du je Karte in den Blueprint schreibst; ohne andere bestätigte Formulierung gelten die Vorgaben der App. Ein ausdrücklich gewähltes Muster mit Detail für diese Kampagne nicht still durch den allgemeinen Satz ersetzen.

**Zweiter Satz zum Angebot (Stand 10.11.2026, wie die App):** Nach dem Angebotssatz folgt in Mail 1
ein zweiter Satz zum Angebot, als eigener Absatz zwischen Offer und CTA. Er ist KEIN zweites Offer
und KEIN zweiter CTA. Standard ist der feste Satz der Karte, für alle Leads gleich, als Text im Body
(keine Variable). Angebotssatz, zweiter Satz und Schlussfrage stehen immer in drei eigenen Absätzen,
auch mit „Angebot je Lead“ und in jeder Variante.

| Karte | Fester zweiter Satz, du | Sie | Englisch |
|---|---|---|---|
| C: Konkretes Deliverable | „Ich bin gerade noch an den letzten Feinheiten dran.“ | gleich | “I'm just finishing up the last few details.” |
| A: Kostenlose Teildienstleistung | „Darin wäre alles genau auf euch zugeschnitten.“ | „Darin wäre alles genau auf Sie zugeschnitten.“ | “Everything in it would be tailored to your business.” |
| B: Tester/Pilotprojekt | „Im Pilot bekommt ihr das kostenlos, dafür bräuchten wir nur ehrliches Feedback.“ | „Im Pilot bekommen Sie das kostenlos, dafür bräuchten wir nur ehrliches Feedback.“ | “You'd get it free during the pilot, all we'd ask for is honest feedback.” |
| D: Förder-Hook, E: Partner gesucht | kein zweiter Satz, die Überleitung hat schon zwei Sätze | | |

Die Sätze sind die der App und gelten wörtlich; „euch“ bei A und „ihr“ bei B meinen den
Betrieb, nicht die Person, und sind deshalb kein Anrede-Fehler. Der Pilot-Satz der App trägt im
Englischen „free“; das ist die abgenommene Ausnahme von der Regel „kein „free“ im Text“.

**Kein Satz je Lead von selbst:** Eine neue Kampagne legt `angebot_ausfuehrung` nicht mehr an. Einen
zweiten Satz je Lead gibt es nur über „Angebot je Lead“ (Karte A und C, für Erfahrene, siehe unten);
wer nur den Satz je Lead will, richtet es mit dem Haupt-Angebot allein ein.

**Bestehende Kampagnen** mit `{{ai.angebot_ausfuehrung}}` (angelegt bis outreach 0.6.0) behalten ihre
Variable und ihren Prompt; beim Bearbeiten wird nichts umgestellt. Die Regeln für ihre Werte bringt der
Server je Lead mit (`lead.emailGeneration.systemPrompt`).

**Für Erfahrene: „Angebot je Lead“ (nur Karte A und C, ab MCP 4.15.0):** Auf ausdrücklichen
Wunsch wählt die KI je Lead eines von bis zu vier Angeboten des Kunden (Haupt-Angebot plus höchstens
drei weitere, je mit einer Bedingung aus den sieben Website-Merkmalen der Recherche) und schreibt den
zweiten Absatz; Angebotssatz und Schlussfrage des gewählten Angebots setzt DealSupply ein. Es ist eine
KI-Variable mit der abgenommenen Vorlage, keine Zusatzlogik: Mail 1 trägt an der Stelle der drei
Sätze `{{ai.offer_text}}`, `{{ai.angebot_ausfuehrung}}` und `{{ai.offer_cta}}` in drei eigenen
Absätzen, die Antworten der Karten stehen im Station-Block des Blueprints, und Mail 3 endet neutral
(„Melde dich gerne, wenn das Thema für dich relevant ist.“). Felder, Vorschläge, Vorlage DE und EN,
Blueprint und Beispiel: `references/fuer-erfahrene.md`, Teil 2. Bei Karte B, D und E gibt es die
Option nicht.

**Schlussfrage je Karte:** Je Karte gilt die Schlussfrage der App (Stand 05.11.2026), Sie-Form in Klammern:
A „Wäre es in Ordnung, wenn ich das auch für dich erstelle? Völlig unverbindlich natürlich.“ („… das
auch für Sie erstelle? …“), B „Wärst du grundsätzlich offen dafür?“ („Wären Sie grundsätzlich offen
dafür?“), C „Wäre es in Ordnung, wenn ich es dir morgen zusende? Völlig unverbindlich natürlich.“
(„… es Ihnen morgen zusende? …“), D „Wäre es in Ordnung, wenn ich dir kurz aufschreibe, welches
Programm für dich infrage kommt? Völlig unverbindlich natürlich.“ („… wenn ich Ihnen kurz aufschreibe,
welches Programm für Sie infrage kommt? …“), E „Wäre das grundsätzlich interessant?“ (gleich für Sie).
Englisch: A “Mind if I put that together for you too? No strings attached.”, B “Would you be open to that?”,
C “Mind if I send it over tomorrow? No strings attached.”, D “Mind if I send you a quick rundown of which
programs could apply to you? No strings attached.”, E “Would that be worth exploring?”
Hat die Kampagne Schwerpunkte mit einem Wort für die Sache (etwa „den Entwurf“, „das Setup“, „die
Anzeigen“), steht es bei C an der Stelle von „es“, mit anderer Wortstellung: „Wäre es in Ordnung,
wenn ich dir morgen den Entwurf zusende? Völlig unverbindlich natürlich.“, bei A an der Stelle von
„das“. Eine Kampagne, die mit dem Assistenten der App eingerichtet ist, hat außerdem ein eigenes Wort für die Sache (in DealSupply auf der Angebots-Seite unter der Schlussfrage, vom Assistenten vorgeschlagen; eine Kampagne aus einem Blueprint ohne Station hat es nicht): Es steht nur in der Frage von Mail 3 und gilt dort, solange Mail 3 nicht das Wort des Schwerpunkts trägt (Variable `{{ai.offer_noun}}`); Mail 1 behält „es“ bzw. „das“; ohne Wort nimmt Mail 3 die Frage aus Mail 1 wörtlich (06.11.2026). In einem Blueprint schreibst du die Frage von Mail 3 selbst: Sie nennt das Geschenk konkret statt „es“ oder „das“ (Teil `mail_3`). „morgen“ und „zusenden“ nur bei C, und nur, wenn der Nutzer das Deliverable nach der
Antwort wirklich bis zum nächsten Tag liefern kann, sonst „… wenn ich es dir zusende?“. Eine Schlussfrage, die
der Nutzer selbst bestätigt hat, gilt wörtlich. Mit „Angebot je Lead“ hat jedes Angebot seine
eigene Schlussfrage mit seinem Wort für die Sache; DealSupply setzt die des gewählten Angebots ein
(`{{ai.offer_cta}}`).

Muster je Karte, direkt nach dem Lob-Intro, jeder Baustein ein eigener Absatz (C und A mit
`{{ai.uebergang}}`, vor MCP 4.96.0 mit dem ganzen Angebotssatz). Karte C:

```
{{ai.uebergang}} so frei und habe dir einen kompletten Webseitenentwurf inklusive
Buchungssystem erstellt.

Ich bin gerade noch an den letzten Feinheiten dran.

Wäre es in Ordnung, wenn ich es dir morgen zusende? Völlig unverbindlich natürlich.
```

Karte A:

```
{{ai.uebergang}} aktuell für eine Handvoll Praxen in [Region] einen kostenlosen Entwurf
für eine neue Startseite mit Online-Terminbuchung an.

Darin wäre alles genau auf euch zugeschnitten.

Wäre es in Ordnung, wenn ich das auch für dich erstelle? Völlig unverbindlich natürlich.
```

Karte B:

```
Genau solche Agenturen suchen wir gerade. Wir starten ein Pilotprojekt für persönliche
Erstmails mit einer Handvoll Agenturen in [Region].

Im Pilot bekommt ihr das kostenlos, dafür bräuchten wir nur ehrliches Feedback.

Wärst du grundsätzlich offen dafür?
```

Karte C mit „Angebot je Lead“ (Body von Step 1, die drei Absätze setzen KI und DealSupply je Lead):

```
{{ai.hallo}}

{{ai.intro}}

{{ai.offer_text}}

{{ai.angebot_ausfuehrung}}

{{ai.offer_cta}}
```

## Intro und Chance-Winkel

Die Regeln für `{{ai.intro}}` (Aufhänger mit Austauschtest, Bezug zum Folgesatz, Ersatzsatz, Form und
Länge, Maschinen-Muster, feste Grenzen, Bewertungszahlen) stehen im Teil `intro`, die für KI-Variablen mit
Winkel `chance` (etwa `intro_chance`) im Teil `chance`. Wer Werte je Lead schreibt oder prüft, findet
dieselben Regeln in `lead.emailGeneration.systemPrompt` (bei einer Chance-Variable mit dem Block
„CHANCE-WINKEL“). Für den Blueprint gilt nur: Das Intro steht nur in Step 1, und eine Chance-Variable steht
in ihrer Variante von Mail 1 anstelle von `{{ai.intro}}` (Bau: `references/fuer-erfahrene.md`, Teil 1).

**Speichern:** Den Parameter `angles` von `save_lead_variables` nie senden: Der Server nimmt dort kein
Objekt an, der Aufruf scheitert und nichts wird gespeichert. Den Winkel meldet der Anker-Tag im JSON der
Variablen: `"intro_chance__anker": "chance"` nur für ein Intro mit Stärke und Beobachtung, jeder andere
Anker zählt als `lob`. Der Tag ist keine Variable und kommt nie in die Mail.

## Prompts der AI-Variablen `hallo`, `intro`, `routing` und `angebot_ausfuehrung`

Jede neue Kampagne hat `hallo`, `intro` und `routing`, wie in der App, bei Karte C und A dazu
`uebergang` direkt nach `intro` (ab MCP 4.96.0, „Anfang der Überleitung“). `angebot_ausfuehrung` gibt es
in neuen Kampagnen nur mit „Angebot je Lead“, dann zusammen mit `offer_text` und `offer_cta` direkt
nach `intro` und ohne `uebergang`; mit Tests kommen `betreff_b` und das zweite Intro dazu (`references/fuer-erfahrene.md`);
`routing` steht zuletzt.
Weitere sind optional (z. B.
`proof`, `research_hook`, oder `firma` als Kurzname, wie `outreach-campaign` ihn vorsieht).
Namen: nur `a-zA-Z0-9_`, mit Buchstaben beginnend, eindeutig. Jede Variable wird pro Lead EINMAL
erzeugt: `{{ai.intro}}` steht deshalb NUR in Step 1; Follow-ups nutzen `{{ai.hallo}}` plus festen
Text; `{{ai.routing}}` steht nur im Abschied.

Bei der Generierung sieht das Modell den Prompt der Variable, die Lead-Daten, die Recherche, den
Kampagnenkontext und die Regeln, die der Server für Anrede und Opener mitgibt, nicht diesen
Skill (Server-Minimum 10 Zeichen je Prompt). Der Prompt trägt deshalb, was für diese Kampagne gilt;
was der Server ohnehin mitgibt, wird nicht kopiert.

Der `hallo`-Prompt MUSS enthalten:

- dass NUR die Begrüßungszeile ausgegeben wird, kein weiterer Satz. Er nennt die Zeile in der Standardform
  der App („Hallo <Vorname>,“). Ein anderes Grußwort, kein Komma oder ss statt ß gehören nicht in den Prompt:
  Das regelt die Form der Mail der Kampagne (Land der Empfänger oder eigene Form,
  `update_campaign_setting`, ab MCP 4.100.0), die vor jedem Prompt gilt;
- das Format passend zur `salutation` samt Fallback, wie es der Teil `salutation` der Regeln der App
  nennt (`get_copy_rules(campaign_id, parts=["salutation"])`);
- die Namensquelle: die Person, der die Versandadresse gehört; bei generischen Adressen
  (info@, kontakt@ …) der Entscheider/Inhaber aus der Recherche; ggf. Custom-Attribut mit dem
  Vornamen. Dazu das Verbot, Namen, Titel oder Rollen zu erfinden;
- das Verbot von Platzhaltern in Klammern, Gedankenstrichen und Emojis; echte Umlaute.

Der `intro`-Prompt enthält nur Kampagnenspezifisches, wie der Prompt der App
(`intro-station.md`) und der Blueprint-Guide es verlangen. Die allgemeinen Opener-Regeln (Ziel,
Aufhänger, Ersatzsatz, Form, Maschinen-Muster, feste Grenzen, Anrede) legt der Server zur Laufzeit dazu; sie werden NICHT in den Prompt kopiert, auch keine
Floskel- oder Verbotslisten und keine Beispielsätze. Eine Kopie stört den Server: Eine
Reihenfolge im Prompt verschiebt die Wahl des Aufhängers, und alte Regelstände blieben in der Kampagne
stehen. Aufbau:

- **Kontext:** Absender (Firma), Angebot, Zielgruppe, Ansprache (du oder Sie), dazu der feste
  Folgesatz der Mail 1, an den das Intro anschließt (mit `uebergang` der ganze Angebotssatz als Beispiel,
  weil sein Anfang erst danach gewählt wird), mit dem
  Hinweis, dass Angebot, Überleitung und Stand der Arbeit im festen Text stehen und das Intro sie
  nicht nennt und nicht vorwegnimmt; „Dies ist Email 1 von 4 der Sequenz.“
- **Sperrliste** der Kampagne (dieselbe wie in `researchAgentConfig.additionalPrompt`).
- **Ersatzsatz** nur für den Fall, dass die Recherche kein belegtes Detail über den Betrieb hergibt: ein
  ganzer Satz, der schlicht sagt, was der Betrieb macht und wo, je Lead eingesetzt („ich hab gesehen,
  dass ihr in Kassel Bäder plant und umbaut.“). Keine Eignung („genau die Art Unternehmen, die wir
  suchen“), keine Wertung, keine Zahl, keine Klammer.
- **Eigene Anker-Reihenfolge** nur, wenn der Nutzer sie ausdrücklich will. Sie ordnet nur Details, die
  gleich gut zum Folgesatz passen.
- Schluss: „Schreibe jetzt nur den Opener. Nichts danach.“

Muster (die Vorlage der App, Platzhalter in `%…%` füllen):

```text
# Opener

Die allgemeinen Opener-Regeln (Ziel, Aufhänger, Ersatzsatz, Form, Maschinen-Muster, feste Grenzen, Anrede) bekommst du zur Laufzeit. Hier steht nur, was für diese Kampagne gilt.

## Kontext

Du schreibst den Opener einer Cold-E-Mail.

- Absender: %firma%
- Angebot: %angebot%
- Zielgruppe: %zielgruppe%
- Ansprache: %ansprache%

Dein Text steht direkt unter der Anrede und wird im festen Mailtext %folgesatz% Das Angebot, die Überleitung und der Stand der Arbeit stehen also im festen Text. Du nennst sie nicht und nimmst sie nicht vorweg.

Dies ist Email 1 von 4 der Sequenz.

## Sperrliste

%sperrliste%

## Ersatzsatz

Nur wenn die Recherche auch nach erneuter Suche kein belegtes Detail über den Betrieb hergibt, sag schlicht, was der Betrieb laut Recherche oder Lead-Daten macht und wo, als ganzen Satz in der Anrede dieser Kampagne (etwa Bäder planen und umbauen in Kassel; Ort und Leistung sind je Betrieb andere). Keine Vermutung über den Betrieb, keine Wertung, kein Zusatz.

**Schreibe jetzt nur den Opener. Nichts danach.**
```

`%folgesatz%` ist der Rest eines Satzes. Mit `uebergang`: `mit dem Angebotssatz fortgesetzt, dessen Anfang
danach passend zu deinem Intro gewählt wird, zum Beispiel: "<ganzer Angebotssatz>"`, mit
„Angebot je Lead“: `mit einem Angebotssatz fortgesetzt, der je Lead verschieden sein kann, je nach gewähltem
Angebot einer dieser Sätze: "<Satz 1>" oder "<Satz 2>"`, sonst: `mit diesem Satz fortgesetzt:
"<Angebotssatz>"`. Die Intro-Regeln der App gelten trotzdem: Wer Werte je Lead schreibt oder prüft, liest sie
in `lead.emailGeneration.systemPrompt` (`outreach-generate`, Abo-Lauf, Prüf-Agents).

Der `routing`-Prompt ist wörtlich der Prompt der App, nicht selbst formuliert oder gekürzt. Du holst ihn mit
`get_copy_rules(parts=["routing"], language=…, salutation=…)`: Das Feld `text` des Teils ist der Prompt
in der Fassung zu Sprache und Anrede, auch auf Englisch. Dieselben Fassungen stehen in
`references/routing-baustein.md`. Er schreibt je Lead den Routing-Absatz des Abschieds (höchstens 35 Wörter,
beginnt groß) in vier Fällen: A andere belegte Ansprechpartner mit Namen, B der feste Team-Satz,
C bei Einzelbetrieb oder eindeutig zuständigem Empfänger eine weiche Nachfrage zum Angebot der
ersten Mail, D bei einer zweiten angeschriebenen Person der Firma der Hinweis auf sie. Details:
`references/routing-baustein.md`.

Der `angebot_ausfuehrung`-Prompt einer neuen Kampagne ist immer die Anweisung von „Angebot je Lead“:
die abgenommene Vorlage (Deutsch Du, Deutsch Sie, Englisch), gefüllt aus den Karten des Kunden,
nach `references/fuer-erfahrene.md`, Teil 2. Nicht frei formulieren, nicht kürzen, keine eigenen
Regeln dazuschreiben; der Kunde sieht sie vor dem Anlegen. Beim Import ersetzt DealSupply den Prompt
durch die Anweisung, die es selbst aus den Karten baut (ohne `offerPrompt`); kleine Abweichungen der
gezeigten Fassung schaden deshalb nicht. `offer_text` und `offer_cta` tragen den
festen Prompt „Vom Server gesetzt: …“ und nie eine `offerRole`.

Bestehende Kampagnen mit einem eigenen `angebot_ausfuehrung`-Prompt (bis outreach 0.6.0) behalten
ihn. Wird er auf Wunsch des Nutzers überarbeitet, MUSS er enthalten:

- Kontext: Absender, Karte, den festen Angebotssatz davor, den festen Schlusssatz danach und die
  Lieferzusage des Nutzers (was er nach einer Antwort wirklich liefert);
- die Aufgabe je Karte: bei A ein Inhaltssatz, was für diesen Lead konkret im Deliverable drin
  wäre, im Konjunktiv; bei B ein Rahmensatz, der den Pilot an diesem Lead festmacht (was er
  konkret bekäme, bezogen auf seine Leistung, Zielkunden oder Region, und was er dafür gibt),
  nicht bei jedem Lead derselbe Satz; bei C der Feinheiten-Satz, der wörtlich mit „Ich bin gerade
  noch an den letzten Feinheiten dran, vor allem“ beginnt und genau ein Detail des schon
  erstellten Ergebnisses nennt, grammatisch vollständig, ohne „morgen“ und ohne „fertig werden“;
- die Quelle: Recherche und Website des Leads, für jeden Lead neu geschrieben; mit Schwerpunkten
  das Detail des gewählten Schwerpunkts als Grundlage; dazu einen ausformulierten Fallback-Satz
  aus der Lieferzusage für Leads ohne passenden Fund;
- die Grenzen: bei A und B nie als erledigte Arbeit (kein „erstellt“, „vorbereitet“, „liegt
  bereit“, kein „Ich bin gerade noch an den letzten Feinheiten dran“), bei C keine neue Leistung;
  nur Inhalte der Lieferzusage, keine Zahl,
  die weder Lieferzusage noch Recherche belegt, keine Frist, kein Gespräch oder Termin, kein
  zweites Angebot, keine Frage;
- Form: genau ein Satz, höchstens 25 Wörter (als eigene Zeile, mit der Anweisung nachzuzählen),
  beginnt groß (eigener Absatz), Pronomen gemäß
  `salutation`, keine Platzhalter, keine Gedankenstriche, echte Umlaute.

Ein vollständig ausformuliertes Paar `hallo`/`intro` steht in `references/beispiel-blueprint.md`;
die Anweisung von „Angebot je Lead“ mit Beispiel in `references/fuer-erfahrene.md`.

## Platzhalter in DealSupply

Aufgelöst werden nur diese Platzhalter (abschließende Liste für Betreff und Body):

- `{{ai.hallo}}`, `{{ai.intro}}`, `{{ai.<name>}}` (die Variablen der Kampagne)
- `{{lead.company}}`, `{{lead.website}}`, `{{lead.city}}` (der Server löst zusätzlich
  `lead.email`, `lead.phoneNumber` und einige interne Felder auf; in Copy nicht verwenden)
- `{{lead.firstName}}`, `{{lead.lastName}}`, `{{lead.title}}`: leer ohne sicher bekannte Person, nie für
  die Anrede
- `{{custom.<schlüssel>}}` (Custom-Attribute aus dem Import; leer, wenn der Lead keinen Wert hat)
  Hat die Kampagne für ein leeres Feld einen Ersatztext (`set_field_fallback`), steht dieser in der Mail. Ein
  Feldname mit `lead.` oder `custom.`, den es nicht gibt, bleibt leer und fällt deshalb nicht auf.
- `{{accountSignature}}` nur im Body, in jeder Mail direkt unter der Grußformel

Alles andere (`{{firstName}}`, `{{companyName}}`, `{{sender.*}}`, If-Blöcke, Default-Syntax)
landet als Rohtext beim Empfänger. Fehlt ein AI-Wert, bekommt der Lead ab MCP 4.124.0 im Export keine Mail
(`missing_text`), vorher stand „[NOT GENERATED]“ in der Mail.
Firmenname des Empfängers im Body: `{{lead.company}}` (bzw. `{{ai.firma}}`, wenn die Kampagne den
Kurznamen führt), nie `{{companyName}}`. Im Betreff nie das rohe `{{lead.company}}` (Teil `subject`).

## Sequenz im Blueprint

Rollen, Wortlimits, Wartezeiten, Threads, Dringlichkeit und den Abschied regelt der Teil `sequence`
(einzelne Mails `mail_2` bis `mail_4`). Für den Bau:

- Standard sind 4 Steps. `delayDays` ist die Wartezeit VOR dem Step als ganze Zahl (0, 3, 5, 7), `delayUnit`
  immer `"days"`. Mail 1 trägt den Betreff, ab Step 2 ist `subject` leer (`""`), die Mails laufen im
  Thread von Mail 1.
- Jeder Step beginnt mit `{{ai.hallo}}`; `{{ai.intro}}` steht nur in Step 1.
- Der Abschied trägt den Routing-Absatz immer als `{{ai.routing}}` in einem eigenen Absatz, die Variable
  `routing` gibt es in jeder neuen Kampagne. Body im JSON:
  `{{ai.hallo}}\n\nda ich bisher nichts gehört habe, gehe ich davon aus, dass es gerade nicht passt. Das ist absolut in Ordnung.\n\n{{ai.routing}}\n\n\nViele Grüße\n{{accountSignature}}`.
  Prompt und Fälle: `references/routing-baustein.md`. Bestehende Kampagnen mit festem Routing-Satz
  behalten ihn, außer der Nutzer will umstellen.
- Fehlt dem Nutzer ein echter Beleg für Step 3: nachfragen, nicht erfinden.
- Eine Dringlichkeits-Mail nur mit einem echten Grund des Nutzers.

## Für Erfahrene: Tests in Mail 1 (A/B-Test)

Ein A/B-Test ist eine Option für Erfahrene, kein Standard. Neue Kampagnen haben
genau eine Fassung von Mail 1. Das Plugin fragt beim Anlegen einmal unter „Für Erfahrene: Tests in
Mail 1“ nach dem Betreff-Test und dem Intro-Test, je mit dem Satz der App, und empfiehlt „ohne
Tests“ (Wortlaut und Bau: `references/fuer-erfahrene.md`, Teil 1). Gewählt entstehen dieselben
Varianten wie in der App: Betreff-Test als B mit „Frage zu <Kurzname>“ (`{{ai.betreff_b}}`),
Intro-Test als nächste Variante mit dem zweiten Intro, beide zusammen A, B und C.

Regeln für einen sauberen Test, wenn der Nutzer ihn will: gleiche Karte und gleiches Angebot in
allen Varianten, genau EIN Hebel je Variante, gleiche Follow-ups, alle Varianten halten die Regeln
der App. Ein echter Offer-Test ist ein Kartenwechsel und dann eine eigene Kampagne. Beim
Bearbeiten einer bestehenden Kampagne bleiben vorhandene Varianten stehen; nichts wird still
abgeschaltet.

## Prüfung des Blueprints (vor dem Speichern, verbindlich)

Die Copy jeder Mail und jedes Prompts prüfst du gegen die Regeln und die Prüflisten der Teile aus
`get_copy_rules` (oben). Dazu prüfst du den Blueprint als Ganzes, was keine Prüfliste der App abdeckt. Nach
jeder Korrektur von vorne beginnen: Kürzungen erzeugen neue Fehler.

1. **Aufbau:** 4 Steps (5 nur mit Dringlichkeit), `delayDays` und `delayUnit` gesetzt, Betreff nur in
   Step 1, jeder Step mit `{{ai.hallo}}`, `{{ai.intro}}` und `{{ai.uebergang}}` nur in Step 1, der Abschied mit `{{ai.routing}}`
   als eigenem Absatz.
2. **Variablen vorhanden:** Jede `{{ai.<name>}}` in Betreff und Body hat eine Variable mit diesem Namen
   (`hallo`, `intro`, `routing`, bei Karte C und A `uebergang`, mit „Angebot je Lead“ stattdessen `offer_text`, `angebot_ausfuehrung`, `offer_cta`,
   mit Tests `betreff_b` und das zweite Intro), und keine Variable bleibt ungenutzt. Namen nur
   `a-zA-Z0-9_`, mit Buchstaben beginnend, eindeutig.
3. **Platzhalter auflösbar:** nur die Platzhalter der Liste oben, kein `[Klammer-Feld]`, kein
   `{{firstName}}`, `{{companyName}}` oder `{{sender.*}}`; im Betreff nie das rohe `{{lead.company}}`.
   Jede Mail endet mit der Grußformel und `{{accountSignature}}` darunter.
4. **Karte und feste Sätze:** Überleitung, zweiter Satz und Schlussfrage wie bestätigt, sonst nach der Karte (Tabellen
   oben), je ein eigener Absatz; bei C und A `{{ai.uebergang}}` statt des Anfangs und als Prompt der
   Variable der ganze Angebotssatz; mit „Angebot je Lead“ stattdessen die drei Platzhalter, die Anweisung nach
   der Vorlage und Mail 3 mit dem neutralen Schluss.
5. **Anrede stimmig:** `salutation`, `hallo`-Prompt und die Pronomen des festen Texts passen zusammen.
6. **Prompts:** Der `intro`-Prompt trägt nur Kontext (mit dem festen Folgesatz), Sperrliste und einen
   Ersatzsatz, ohne kopierte Regeln, Verbotslisten oder Beispielsätze; dieselbe Sperrliste steht in den
   Research-Vorgaben. Der `routing`-Prompt ist wörtlich die Fassung der App zu Sprache und `salutation`.
7. **Varianten** von Mail 1 nur, wenn der Nutzer Tests gewählt hat, und dann genau wie in
   `references/fuer-erfahrene.md`, Teil 1.
8. **Beispielwerte** für `hallo`/`intro`, die du dem Nutzer zeigst: fertiger Klartext ohne `{{…}}`, Namen
   und Firmen erkennbar fiktiv, nach den Regeln des Teils `intro`.

Ein eigenes Prüfskript bringt der Skill nicht mehr mit: Maßstab sind allein die Regeln und Prüflisten der App
(`get_copy_rules`) und diese Prüfung. Das Format einer Sequenz zeigt `references/beispiel-sequenz.md`.

## Verwandt

- `references/marketing-offer.md` — Karten A-E im Detail, Werttest, Offer-Killer,
  Reziprozität, was kein Offer ist.
- `references/beispiel-blueprint.md` — vollständiger Blueprint (Karte C, Du-Form, 4 Steps,
  `hallo`-, `intro`-, `uebergang`- und `routing`-Variable, fester zweiter Satz, `{{accountSignature}}`) zum Anlegen mit
  `create_campaign`, dazu die Variante für Karte A und B.
- `references/fuer-erfahrene.md` — Tests in Mail 1 und „Angebot je Lead“: die Frage beim Anlegen,
  Felder, Vorlage DE und EN, Blueprint, Beispiel, Prüfung.
- `references/routing-baustein.md` — der Abschied mit `{{ai.routing}}`: Body, Prompt, Fälle.
- `references/copy-lehre.md` — warum die Regeln so sind (Hintergrund ohne eigene Regeln).
- Skill `outreach-launch` — Versand nach dem Export (Domains, Warm-up, Instantly, KPIs) und wann
  bei schwachen Zahlen Copy, Offer oder Liste geändert werden.
