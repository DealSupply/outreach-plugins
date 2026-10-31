# Routing im Abschied – „bei dir richtig oder eher bei X oder Y?“

Der Abschied fragt je Lead, ob eine andere, namentlich genannte Person der bessere Ansprechpartner
ist. Wirkt, weil es eine leichte Antwort erlaubt („schreib Anna“) und zeigt, dass recherchiert
wurde. Erprobt in einer Agentur-Kampagne mit über 400 generierten Leads.

**Standard seit 31.10.2026:** Jede neue Sequenz trägt im Abschied die AI-Variable `routing`. Der
frühere feste Satz („sag mir gern kurz Bescheid, falls ich mich damit besser bei jemand anderem im
Team melden sollte“) steht nicht mehr im Body, er ist jetzt Fall B der Variable. Bestehende
Kampagnen werden nicht umgebaut.

## Wo in der Sequenz

In der letzten Mail, dem Abschied (Step 4, Thread von Step 3). Hat der Nutzer einen echten Zeit-
oder Kapazitätsgrund, steht eine Dringlichkeits-Mail davor, der Abschied wird Step 5. Bei einer
kürzeren Sequenz steht `{{ai.routing}}` in der letzten Mail.

Body des Abschieds:

```text
{{ai.hallo}}

da ich bisher nichts gehört habe, gehe ich davon aus, dass es gerade nicht passt. Das ist absolut in Ordnung.

{{ai.routing}}

Viele Grüße
{{accountSignature}}
```

Der Abschiedssatz darf zum Offer passen („der Entwurf bleibt bei mir liegen, falls es später
passt“), ohne Druck und ohne neues Angebot. `{{ai.routing}}` steht immer als eigener Absatz danach
und beginnt groß. Englisch: „Since I haven't heard back, I'll assume the timing isn't right, and
that's completely fine.“, Gruß „Best,“.

## Drei Teile, die zusammengehören

1. **Recherche:** Die ListM8-Recherche erfasst angebotsneutral unter „### Weitere Ansprechpartner“
   (im Abschnitt „Team & Kontaktinformationen“) bis zu zwei weitere, aktuell beschäftigte Personen
   außer der empfohlenen Kontaktperson, je mit Name, Rolle und Quellen-URL, sonst den Vermerk
   „Routing nicht sinnvoll“. Ein eigenes Recherche-Ziel in `researchAgentConfig` ist dafür nicht
   nötig. Namen nie aus E-Mail-Adressen raten; `secondary_emails` sind kein Beleg für Personen.
2. **AI-Variable `routing`** (nach `hallo` und `intro`), Prompt unten wörtlich, in der Fassung der
   Kampagne (Du, Sie oder Englisch).
3. **Body des Abschieds** wie oben, ohne Signatur-Dopplung.

ListM8 legt `routing` bei neuen Kampagnen aus KI-Generator, „Neue Kampagne“ und Systemvorlagen
selbst an. Beim Blueprint über `create_campaign` gehören Variable und Body ins JSON.

## Die drei Fälle

- **Fall A**, belegte andere Personen mit passender Rolle: „Ich bin mir nicht sicher, ob ich damit
  bei dir richtig bin oder eher bei Anna oder Tom. Gib mir gern kurz Bescheid.“
- **Fall B**, keine belegten Alternativen und die Zuständigkeit ist unklar: wörtlich „Sag mir gern
  kurz Bescheid, falls ich mich damit besser bei jemand anderem im Team melden sollte.“
- **Fall C**, Einzelbetrieb, eindeutig zuständiger Empfänger oder Recherche-Vermerk „Routing nicht
  sinnvoll“: eine weiche Nachfrage zum Angebot der ersten Mail. Kein neues Angebot, kein neuer
  Aspekt.

## Prompt der Variable `routing`

Die drei Fassungen sind wortgleich mit den Vorlagen in ListM8
(`api/config/campaign-templates/prompts/shared/routing.md`, `routing-sie.md`,
`en/prompts/shared/routing.md`). Wörtlich übernehmen, nichts Angebotsbezogenes einsetzen: Das
Angebot der ersten Mail bekommt die Generierung zur Laufzeit.

### Du (Standard)

```text
# AI Routing - Frage nach der richtigen Person

Du schreibst den Routing-Absatz der letzten Mail einer Cold-Mail-Sequenz (Abschied). Er steht als eigener Absatz nach dem festen Abschiedssatz und vor dem Gruß. Ansprache: Du-Form, du/dich/dein für die Person, nie Sie und nie ihr/euch als Anrede.

## Aufgabe

Erzeuge ausschließlich diesen Absatz, ohne Anrede, ohne Abschiedssatz und ohne Gruß, höchstens 35 Wörter. Beginne mit einem Großbuchstaben. Ton: locker wie eine kurze Rückfrage („not sure if I should be speaking to you or X or Y, let me know“), keine förmliche Zuständigkeitsabfrage.

Nutze hallo aus demselben Ergebnis (die begrüßte Person ist der Empfänger) und die Personen der Recherche unter „Team & Kontaktinformationen“, vor allem „Weitere Ansprechpartner“.

## Drei Fälle

Fall A, die Recherche belegt andere, aktuell beschäftigte Personen mit einer Rolle, die zum Angebot der Kampagne passt: „Ich bin mir nicht sicher, ob ich damit bei dir richtig bin oder eher bei <Vorname 1> oder <Vorname 2>. Gib mir gern kurz Bescheid.“ Bei nur einer passenden Person die zweite Alternative weglassen.

Fall B, keine belegten Alternativen und die Zuständigkeit ist unklar: exakt „Sag mir gern kurz Bescheid, falls ich mich damit besser bei jemand anderem im Team melden sollte.“

Fall C, Einzelbetrieb, eindeutig zuständiger Empfänger oder der Recherche-Vermerk „Routing nicht sinnvoll“: keine künstliche Unsicherheit, stattdessen eine weiche Nachfrage zum Angebot der ersten Mail, etwa „Falls du dir <das Angebot der ersten Mail> später doch ansehen möchtest, gib mir einfach kurz Bescheid.“ Nur das, was die erste Mail schon anbietet: kein neues Angebot, kein neuer Aspekt.

## Regeln

- Namen nur aus belegter aktueller Firmenzugehörigkeit mit passender Rolle, so geschrieben wie in der Recherche; nie die begrüßte Person selbst.
- Namen nie aus E-Mail-Adressen raten; eine Adresse wie anna@ belegt keine Person.
- Kein leerer Wert, keine Platzhalter, kein erneuter Pitch, keine Frist, keine Gedankenstriche.

**Schreibe jetzt nur den Routing-Absatz. Nichts danach.**
```

### Sie (nur bei `salutation: "sie"`)

```text
# AI Routing - Frage nach der richtigen Person

Du schreibst den Routing-Absatz der letzten Mail einer Cold-Mail-Sequenz (Abschied). Er steht als eigener Absatz nach dem festen Abschiedssatz und vor dem Gruß. Ansprache: Sie-Form, Sie/Ihnen/Ihre, nie du/ihr.

## Aufgabe

Erzeuge ausschließlich diesen Absatz, ohne Anrede, ohne Abschiedssatz und ohne Gruß, höchstens 35 Wörter. Beginne mit einem Großbuchstaben. Ton: freundlich und kurz wie eine Rückfrage, keine förmliche Zuständigkeitsabfrage.

Nutze hallo aus demselben Ergebnis (die begrüßte Person ist der Empfänger) und die Personen der Recherche unter „Team & Kontaktinformationen“, vor allem „Weitere Ansprechpartner“.

## Drei Fälle

Fall A, die Recherche belegt andere, aktuell beschäftigte Personen mit einer Rolle, die zum Angebot der Kampagne passt: „Ich bin mir nicht sicher, ob ich damit bei Ihnen richtig bin oder eher bei <Vorname Nachname 1> oder <Vorname Nachname 2>. Geben Sie mir gern kurz Bescheid.“ Bei nur einer passenden Person die zweite Alternative weglassen. „Frau“ oder „Herr“ nur, wenn die Recherche die Person so nennt.

Fall B, keine belegten Alternativen und die Zuständigkeit ist unklar: exakt „Sagen Sie mir gern kurz Bescheid, falls ich mich damit besser bei jemand anderem im Team melden sollte.“

Fall C, Einzelbetrieb, eindeutig zuständiger Empfänger oder der Recherche-Vermerk „Routing nicht sinnvoll“: keine künstliche Unsicherheit, stattdessen eine weiche Nachfrage zum Angebot der ersten Mail, etwa „Falls Sie sich <das Angebot der ersten Mail> später doch ansehen möchten, geben Sie mir einfach kurz Bescheid.“ Nur das, was die erste Mail schon anbietet: kein neues Angebot, kein neuer Aspekt.

## Regeln

- Namen nur aus belegter aktueller Firmenzugehörigkeit mit passender Rolle, so geschrieben wie in der Recherche; nie die begrüßte Person selbst.
- Namen nie aus E-Mail-Adressen raten; eine Adresse wie anna@ belegt keine Person.
- Kein leerer Wert, keine Platzhalter, kein erneuter Pitch, keine Frist, keine Gedankenstriche.

**Schreibe jetzt nur den Routing-Absatz. Nichts danach.**
```

### Englisch (Kampagnen mit `language: "en"`)

```text
# AI Routing - Asking for the right person

You write the routing paragraph of the last email of a cold email sequence (the goodbye). It stands as a paragraph of its own after the fixed goodbye sentence and before the sign-off.

## Your task

Write only this paragraph, without greeting, goodbye sentence or sign-off, at most 35 words. Start with a capital letter. Tone: casual like a quick question ("not sure if I should be speaking to you or X or Y, let me know"), never a formal question about responsibilities.

Use hallo from the same result (the greeted person is the recipient) and the people the research lists under "Team & Kontaktinformationen", above all "Weitere Ansprechpartner".

## Three cases

Case A, the research shows other people currently working at the company in a role that fits the campaign's offer: "Not sure if you're the right person for this or if I should be talking to <first name 1> or <first name 2>. Just let me know." With only one fitting person, leave out the second option.

Case B, no documented alternatives and it is unclear who handles this: exactly "If someone else on your team handles this, just let me know and I'll reach out to them instead."

Case C, a one-person business, a recipient who clearly handles this, or the research note "Routing nicht sinnvoll": no artificial doubt; instead a soft question about the offer of the first email, such as "If you'd still like to see <the offer of the first email> later, just let me know." Only what the first email already offers: no new offer, no new angle.

## Rules

- Names only of people with documented current employment and a fitting role, written as in the research; never the greeted person.
- Never guess names from email addresses; an address like anna@ does not document a person.
- No empty value, no placeholders, no new pitch, no deadline, no dashes.

**Now write only the routing paragraph. Nothing after it.**
```

## Erfahrungswerte

In der Agentur-Kampagne verteilten sich die generierten Werte auf etwa 20 % mit Namen (Fall A),
20 % Team-Fallback (Fall B) und 60 % Solo/zuständig (Fall C). Wer mehr Fall A will, braucht eine
Recherche, die Team- und Über-uns-Seiten gezielt liest; die Quote ist eine gute Kennzahl für die
Recherche-Qualität.
