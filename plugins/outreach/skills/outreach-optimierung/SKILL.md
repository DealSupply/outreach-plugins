---
name: outreach-optimierung
description: 'Für „Meine Kampagne läuft schlecht“, „Was ändere ich als Erstes?“ und „Wie prüfe ich die Verbesserung?“. Empfiehlt einen begrenzten Versuch. Ändert weder Kampagne noch Versand.'
---

# Eine Ursache prüfen, nicht alles gleichzeitig ändern

Übernimm eine aktuelle Messung aus `outreach-analytics`. Falls sie fehlt, dort zuerst die nötige Messung holen. Bei unverbundenem Konto eine aggregierte Übersicht erbitten. Keine Rückgabe an die Diagnose auslösen, wenn nur Daten fehlen. Eine Auswahl der wichtigsten Aufgabe treffen, nicht alle Empfehlungen gleichzeitig ausgeben.

| Erster belegter Engpass | Was wäre eine plausible Erklärung? | Kleinster nächster Test |
|---|---|---|
| Beschwerden, Sperren oder deutliche Zustellprobleme | Ungeeignete Adressen, falsche Empfänger oder Versandproblem | Weitere Skalierung aussetzen, Prüfung bzw. Pause empfehlen. Absender und Adressquelle mit `outreach-launch` prüfen. Kein ungefragtes Pausieren. Angehalten wird in Instantly: Die automatische Übertragung auszuschalten oder eine Freigabe zurückzunehmen stoppt nichts, was dort schon läuft. |
| Unklare Zuordnung, unvollständige Daten, ungleiche Zeitfenster | Vergleich ist nicht belastbar | Eine eindeutig zugeordnete Gruppe mit gleicher Beobachtungsdauer bilden. Keine Copy-Empfehlung aus einer Datenlücke. |
| Viele unpassende Betriebe oder falsche Rollen | Suchkategorie trifft Händler statt Dienstleister | Einen alternativen Filter mit `datenbeschaffung-pilot` im gleichen Gebiet gegenprüfen. |
| Gute Passung, nur wenige menschliche Antworten | Anknüpfungspunkt oder konkreter Nutzen schwer erkennbar | Kleine Stichprobe mit `outreach-verify` auf einen konkreten Fehler prüfen. Erst danach genau ein Textelement oder eine Zusage vergleichen. |
| Antworten, kaum Interesse | Geschenk nicht einsetzbar oder falsche Erwartung | Einen begrenzten alternativen Türöffner über `outreach-offer` zeigen. Keine automatische Umschaltung. |
| Viel Interesse, kaum belegter Fortschritt | Lieferung fehlt, Frage unbeantwortet oder Termin zu früh verlangt | Erst `outreach-inbox` mit Übersicht. Nach Auswahl eine offene Zusage prüfen. |

Berichte **Befund, Hypothese, einen Test, Messgröße und Zeitpunkt der nächsten Prüfung**. Nur nach konkretem Folgeauftrag zum Fachskill wechseln. Eine Antwortquote ist keine Umsatzgarantie. Veränderte Texte, Varianten, Zielgruppen und Zeiträume markieren. Für einen Vergleich genau eine Änderung festlegen, die Ausgangsgruppe unverändert lassen und denselben Nenner und Nachlauf verwenden. Bei kleinen Gruppen, widersprüchlichen Signalen oder fehlender Zuordnung „noch offen“ statt Sieger. Den verbindlichen Teststand der App nicht überschreiben. Läuft an der Mail ein Variantentest, vorher sagen: Jede Änderung an Text, Prompt oder Schalter startet ihn neu.

Beispiel: 15 von 20 Betrieben sind Händler statt planende Büros. Ich würde nur den Branchenfilter ändern, dann wieder 20 nach derselben Definition prüfen und passende neue Büros je aufgewendetem Credit vergleichen. Ein neues Angebot oder eine Betreffänderung wäre vor diesem Vergleich verfrüht.
