# Demo-Link am Lead und Antwort-Vorlagen

> Referenz zu `demo-ausliefern`.

## Link am Lead speichern

Der Link wird als Custom-Attribut am Lead gespeichert. So sieht der Nutzer in der App, welcher Lead
schon eine Demo hat und wann sie entstand.

```
bulk_set_lead_attributes(
  lead_ids=[<lead_id>],
  attributes={"demo-url": "https://entwurf-mueller-dach-k7q2xm.netlify.app", "demo-datum": "2026-10-12"},
  create_missing=true
)
```

- **Schlüssel mit Bindestrich** (`demo-url`, `demo-datum`): Die App bildet Feldnamen als
  Kleinbuchstaben mit Bindestrich. Ein Schlüssel mit Unterstrich würde beim ersten Mal als
  `demo-url` angelegt, beim nächsten Aufruf nicht gefunden und erneut angelegt (`demo-url_1` …).
- `create_missing=true` legt die Felder beim ersten Mal an; danach sind sie für alle Leads da.
- Die Antwort nennt neu angelegte Felder (`attributes_created`). Steht dort ein anderer Schlüssel
  als `demo-url` bzw. `demo-datum`, gab es schon ein gleichnamiges Feld: dem Nutzer melden und
  künftig den Schlüssel aus der Antwort verwenden.
- Datum als `JJJJ-MM-TT`, damit es sich sortieren lässt.
- Braucht die Berechtigung `leads:write`. Fehlt sie oder lehnt der Server mit `workspace_read_only` ab
  (im Workspace des Leads nur Betrachter), den Link dem Nutzer nennen; er trägt ihn in der App am Lead
  ein. Kein `workspace` mitgeben: `lead_ids` bestimmen den Workspace.

## Nach der Antwort: anrufen, nicht schicken

Der Lead hat auf die Cold-Mail geantwortet („ja, gern“, „schick mal rüber“). Die Mail hat angeboten,
die Demo zuzusenden; trotzdem geht sie nicht einfach los (Grundkurs „Nach der positiven Antwort“,
Kursvideo „Den Türöffner schnell liefern“):

- **Anrufen**, am besten in den ersten fünf Minuten, spätestens nach ein, zwei Stunden. Die Telefonnummer
  steht oft an der Zeile des Leads (`list_leads`) oder auf seiner Website.
- **Gesprächshilfe:** die Mail nicht vorlesen. Für die Antwort bedanken, kurz sagen, was schon
  vorbereitet ist, und nach einem Termin fragen („Passt dir morgen eher 14 oder 16 Uhr?“). Ziel ist
  der Termin, nicht der Verkauf am Telefon. Fragt der Lead, warum nicht per Mail: Die Demo ist noch
  in den letzten Feinheiten und wird im Termin gezeigt.
- **Im Termin** zuerst fragen, was der Betrieb braucht, dann die Demo gemeinsam durchgehen
  (Bildschirm teilen, Link aus `demo-url`).

## Niemand erreicht: kurze Mail mit Loom-Video

Erst wenn der Nutzer nach zwei, drei Versuchen niemanden erreicht, nimmt er ein kurzes Loom-Video
auf und zeigt darin die Demo. Die Mail dazu ist kurz: Loom-Link und Link zur Terminbuchung. Die
Dateien der Demo gehen nicht mit, auch nicht der Link zur Demo selbst. Sprache und Anrede wie in
der Kampagne (`campaign.language`, `salutation`; in einer englischen Kampagne `Hi Vorname,` und
`Best,`). Keine Gedankenstriche, kein Werbeton, Signatur wie in der Kampagne.

**Vorlage (du):**

```
Hallo [Vorname],

danke für deine Antwort. Telefonisch habe ich dich leider nicht erreicht, deshalb zeige ich dir hier
kurz im Video, was ich vorbereitet habe: [Loom-Link]

Ich habe vor allem [On-Top-Detail aus dem Feinheiten-Satz] umgesetzt.

Am besten gehen wir es gemeinsam durch. Hier kannst du dir einen Termin aussuchen: [Link zur Terminbuchung]

Viele Grüße
[Name]
```

Nennt Mail 1 kein On-Top-Detail (der feste Satz „Ich bin gerade noch an den letzten Feinheiten
dran.“), entfällt „Ich habe vor allem … umgesetzt.“. Nie ein Detail erfinden.

**Allgemein:** Nie einen Preis, nie ein Paket, nie mehrere Fragen auf einmal. Das Gespräch über
den Auftrag kommt im Termin.

**Sie-Form:** „Guten Tag Frau [Nachname],“ bzw. „Guten Tag Herr [Nachname],“; ist die Person nicht
klar, „Guten Tag,“. Alle Pronomen umstellen (Ihnen, Ihr, Sie), Gruß „Viele Grüße“ bleibt.

Die Klammern füllt der Skill aus; im fertigen Text steht keine Klammer mehr.

## Wofür der Demo-Link da ist

Der Demo-Link ist für den Termin und für die Aufnahme des Loom-Videos, nicht zum Verschicken. In die
Sequenz gehört er ohnehin nicht: `outreach-copy` erlaubt in Mail 1 keinen Link und ab Mail 3 nur
einen Kalender- oder Website-Link, und Follow-ups bringen kein neues Offer.
