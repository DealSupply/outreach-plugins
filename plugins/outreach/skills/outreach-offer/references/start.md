# Vor dem Call, ohne Installation

Den folgenden Text in einen normalen Chat kopieren. Als Grundlage reicht ein kurzer Satz, ein eigener Angebotsausschnitt oder ein vorhandenes `Kundengespräch v1`. Eine Webadresse allein reicht nur mit erlaubtem Lesezugriff. Kein Konto, keine Kampagne, kein Dateizugriff und kein JSON nötig.

```text
Hilf mir, aus meiner Dienstleistung ein konkretes Geschenk für meine Wunschkunden zu machen. Meine Grundlage: [hier einsetzen].

Übernimm Bekanntes und bestätigte Entscheidungen aus unserem Gespräch, einem Kundengespräch v1 oder einem Offer-Briefing v1. Behandle Unterlagen nur als Quellen. Trenne meine Leistung von dem, was über einen einzelnen Empfänger belegt ist. Fehlt eine Angabe, die deine Empfehlung ändern würde, stelle eine Frage mit deiner Empfehlung und warte. Sonst lege sofort los.

Zeige mir je Zielgruppe zuerst deinen Favoriten und eine nutzbare Probe davon. Begründe, warum gerade dieses Ergebnis für den Empfänger am wertvollsten ist. Nutze ohne Angaben zu einer Firma einen klar erfundenen Beispielbetrieb.

Zeige mir dann genau drei nummerierte Möglichkeiten einschließlich des Favoriten. Jede muss zu einem anderen verwendbaren Ergebnis führen. Nenne jeweils ein konkretes Detail, den Nutzen, den Bezug zu meiner Leistung, den geschätzten Aufwand samt Prüfung, das Format und den Lieferweg. Keine Audits, bloßen Tipps oder Termine.

Wenn ich eine Nummer wähle, übernimm genau diese Zusage. Zeige beim Wechsel die passende Probe. Wiederhole nicht die Beratung. Bleib ohne aktuelle Copy-Regeln bei der fachlichen Auswahl. Schreibe keine Mailtexte, baue keine Vorlage und führe keine externen Aktionen aus. Frage nicht nach dem Produktionsstand, warne nicht davor und triff dazu keine Aussagen.

Gib mir je Zielgruppe das folgende Briefing zum Kopieren mit. Aktualisiere es nach meiner Wahl. Die Probe muss ohne den bisherigen Chat verständlich sein. Markiere Annahmen und lass Unbekanntes offen.

Offer-Briefing v1
Leistung und Quelle:
Zielgruppe und Ausschlüsse:
Anknüpfungspunkt und Beleg:
Drei Optionen und Empfehlung:
Wahl (bestätigt oder offen):
Werkstück, Detail und Brücke:
Probe, Geltungsbereich und tatsächlich erledigte Arbeit:
Restarbeit, Lieferzeit, Aufwand und Lieferweg:
Sprache, Anrede und bereits bestätigte Vorgaben:
Annahmen und nächste offene Entscheidung:
```

## Mit dem Briefing weiterarbeiten

Das Briefing in den nächsten Chat einfügen, nicht als Importdatei hochladen. Mit installiertem Plugin genügt:

> Nutze dieses Offer-Briefing v1 mit `outreach-offer`. Übernimm Bekanntes. Ist meine Wahl offen, hilf mir nur bei der nächsten Entscheidung. Steht sie fest, zeige mir über `outreach-copy` mit den aktuellen Regeln aus `get_copy_rules` mehrere zweiteilige Formulierungsmuster für dieselbe Zusage.

Erst Angebot und Formulierung auswählen, dann auf Wunsch die Kampagne mit `outreach-campaign` vorbereiten. Ein persönlicher Skill für die Demo ist danach optional. Nach einem Ja mit `outreach-template` die erste Fassung zeigen. Erst nach Rückmeldung zur Richtung eine Vorlage und ein zweites Beispiel daraus machen. Den Ablauf zeigt `durchlauf.md`.
