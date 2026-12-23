# Demo-Link am Lead und Antwort-Vorlagen

> Referenz zu `demo-ausliefern`.

## Link am Lead speichern

Nur nach einem gesonderten Speicherauftrag und bestätigter Vorschau in `demo-ausliefern` kann ein bereits geprüfter Link als Custom-Attribut am Lead gespeichert werden. So sieht der Nutzer in der App, welcher Lead
schon eine Demo hat und wann sie entstand.

```
bulk_set_lead_attributes(
  lead_ids=[<lead_id>],
  attributes={"demo-url": "https://entwurf-dach-koeln-k7q2xm.netlify.app", "demo-datum": "2026-10-12"},
  create_missing=true
)
```

- **Schlüssel mit Bindestrich** (`demo-url`, `demo-datum`): Die App bildet Feldnamen als
  Kleinbuchstaben mit Bindestrich. Ein Schlüssel mit Unterstrich würde beim ersten Mal als
  `demo-url` angelegt, beim nächsten Aufruf nicht gefunden und erneut angelegt (`demo-url_1` …).
- `create_missing=true` legt die Felder beim ersten Mal an; danach sind sie für alle Leads da.
- Die Antwort nennt neu angelegte Felder (`attributes_created`). Gab es die
  Felder schon, ist die Liste leer. `updated` muss 1 sein, sonst wurde nichts gespeichert und die ID steht
  in `missing_lead_ids`. Neue Felder legt der Aufruf trotzdem im Workspace an. Ein vorhandener Wert wird ohne Rückfrage überschrieben. Deshalb vorher
  mit `count_leads` nachsehen, ob am Lead schon ein anderer Link steht (Aufruf in `demo-ausliefern`, Abschnitt C).
- Datum als `JJJJ-MM-TT`, damit es sich sortieren lässt.
- Braucht die Berechtigung `leads:write`. Fehlt sie, den Link dem Nutzer nennen. Er trägt ihn in der App am
  Lead ein, wenn es das Feld dort schon gibt. Bei `workspace_read_only` ist der Nutzer in diesem Workspace
  nur Betrachter und kann auch in der App nichts speichern. Dann braucht er von einem Admin die Rolle
  Mitglied. Kein `workspace` mitgeben: `lead_ids` bestimmen den Workspace.

## Antwort an den Lead

Der Lead hat auf die Cold-Mail geantwortet („ja, gern“). Die Antwort ist kurz, hält das Versprechen
und stellt genau eine Frage. Sprache und Anrede wie in der Kampagne (`campaign.language`,
`salutation`; in einer englischen Kampagne `Hi Vorname,` und `Best,`). Keine Gedankenstriche,
kein Werbeton, Signatur wie in der Kampagne.

**Webseiten-Entwurf (du):**

```
Hallo [Vorname],

wie versprochen hier der Entwurf: [Link]

Ich habe vor allem [On-Top-Detail aus dem Feinheiten-Satz] umgesetzt. Schau ihn dir in Ruhe an,
am besten auch einmal auf dem Handy.

Was ist dein erster Eindruck?

Viele Grüße
[Name]
```

Nennt Mail 1 kein On-Top-Detail (der feste Satz „Ich bin gerade noch an den letzten Feinheiten
dran.“), entfällt „Ich habe vor allem … umgesetzt.“; der Absatz beginnt dann mit „Schau ihn dir in
Ruhe an, …“. Nie ein Detail erfinden.

**SEO-Ergebnis (du):**

```
Hallo [Vorname],

hier wie versprochen die Übersicht: [Link]

Am meisten bringt aus meiner Sicht [der eine Hebel mit dem größten Effekt]. Das ließe sich ohne
großen Aufwand umsetzen.

Soll ich dir kurz zeigen, wie das konkret aussehen würde?

Viele Grüße
[Name]
```

**Allgemein:** Link, ein Satz zum wichtigsten Punkt, eine Frage. Nie einen Preis, nie ein Paket,
nie drei Fragen auf einmal. Das Gespräch über den Auftrag kommt nach seiner Reaktion.

**Sie-Form:** „Hallo Frau [Nachname],“ bzw. „Hallo Herr [Nachname],“. Ist nicht klar, ob Frau oder
Herr, „Guten Tag [Vorname] [Nachname],“. Ist die Person nicht klar, „Guten Tag,“. Alle Pronomen umstellen
(Ihnen, Ihr, Sie). Grußwort und Grußformel wie in den Mails der Kampagne: Mit Land Deutschland oder
Österreich endet die Sie-Form mit „Freundliche Grüße“. Für die Schweiz und Liechtenstein gilt ss statt ß,
und nach der Begrüßung steht kein Komma. Der Text darunter beginnt dann groß („Wie versprochen …“).

Die Klammern füllt der Skill aus; im fertigen Text steht keine Klammer mehr. Ist in der Du-Form
kein Vorname bekannt, beginnt die Antwort mit „Hallo,“.

## Wann der Link verschickt wird

Der Demo-Link geht **in der Antwort** an den Lead, nachdem er auf die Cold-Mail reagiert hat. In
die Sequenz gehört er nicht: Die Copy-Regeln der App erlauben in Mail 1 keinen Link und in der ganzen
Sequenz höchstens einen, frühestens ab Mail 3. Follow-ups bringen kein neues Offer.
