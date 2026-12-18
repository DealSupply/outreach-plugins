# Kurswissen mit der veröffentlichten Fassung abgleichen

Der Kursberater wird über das Outreach-Plugin ausgeliefert. Die Referenzen enthalten abrufbare Texte, keine Medien. Nur für die öffentliche Weitergabe freigegebene Inhalte aufnehmen. Ein öffentlich abspielbares Video ist nicht automatisch eine Freigabe, dessen Wortlaut in ein öffentliches Git-Archiv zu übernehmen. Keine privaten Aufnahmen, Live-Calls, internen Kommentare, Zugangsdaten oder Kundengespräche. Vor einer Veröffentlichung die Freigabe für die enthaltenen Sprechertexte prüfen.

## Vor jedem Kurs- oder Plugin-Update

Im Wurzelordner des Plugin-Repos:

```sh
python3 -I -B scripts/kursstand.py
python3 -I -B scripts/kursstand.py --live
```

Der erste Aufruf prüft den lokalen Index, Sprechertexte und Zeitlinks. Der zweite vergleicht zusätzlich den öffentlichen Kurskatalog mit dem lokalen Bestand. Er meldet neue oder entfallene Kapitel, geänderte Titel, Dauer, Bereiche, Reihenfolge und Sprungstellen. Ein unveränderter Titel und dieselbe Dauer garantieren keinen identischen Ton. Für einen vollständigen Medienvergleich bei Bedarf `python3 -I -B scripts/kursstand.py --live --videos` aufrufen. Das liest alle öffentlichen Videodateien nacheinander, ohne sie auf Platte zu speichern. Keine Kundenanfragen oder Suchbegriffe verlassen das Gerät. Die signierten Links der API sind kurzlebig und gehören weder in Git noch in das Protokoll.

Ein Fehler beendet die Prüfung. Nicht verfügbare Kapitel nicht umdeuten oder durch den ersten Treffer ersetzen: Die App kann bei veralteter Kapitel-ID das erste Video zeigen. Nichts allein wegen eines fehlgeschlagenen Abrufs löschen. Bei eingestellter öffentlicher Freigabe keine weiteren Auslieferungen des betroffenen Texts, den Bestand und bereits verteilte Kopien gesondert prüfen.

## Kapitel ergänzen oder ändern

1. Im öffentlichen Katalog die **ID**, den deutschen Titel und das Vorhandensein eines Videos prüfen. Nur mit Freigabe die fertige Sprachspur mit dem vertonten Sprechertext abgleichen. Bei Abweichungen gilt die veröffentlichte Sprachspur, nicht das jüngste Drehbuch. Unverständliche Stellen prüfen. Oberflächentexte, Regieanweisungen, Quellenkommentare und andere nicht gesprochene Inhalte nicht einmischen. Szenenüberschriften und Einordnung vor dem Sprechertext sind redaktionell. Die Texte sind lesbar gesetzt, keine wortgenauen juristischen Mitschriften.
2. Unter `plugins/outreach/skills/outreach-kurs/references/kapitel/<id>.md` eine bestehende Kapiteldatei als Strukturvorlage nehmen. Das Onboarding ist ein eigener Eintrag mit Seitenlink, kein Kapitel des Grundkurses. Bei Kapiteln `?k=<id>&spielt=1` verwenden, für Szenen `&t=<volle Sekunden>` anhängen. Auf den korrekten Kurs achten. Nicht auf die angezeigte laufende Nummer verlinken. Zeitpunkte aus dem veröffentlichten Schnitt oder der Tonspur ableiten, auf ganze Sekunden abrunden. Szene 1 ab 00:00. Bei geschätzten Zeiten den Hinweis in der Datei beibehalten.
3. Unter `references/bestand.json` den Eintrag nach dem Vergleich pflegen: `sekunden` laut öffentlichem Katalog, `video` als SHA-256 der tatsächlich abgerufenen Videodatei, `text` als SHA-256 der vollständigen Textabsätze in UTF-8, verbunden mit je einem Zeilenumbruch ohne abschließenden Umbruch. Außerdem Anzahl der Abschnitte, Bereich, Position und die öffentlichen `stellen` übernehmen. Position im Grundkurs ist die Kapitelzahl aus der ID, bei Anleitungen `platz` oder 100. Keine Prüfsumme allein deshalb ändern, um einen Test grün zu machen.
4. Unter „Themen“ echte Kundenfragen und Begriffe berücksichtigen. Sprungstellen knapp benennen, zuständigen Fachskill prüfen. Neue Aussagen gegen aktuelle Bedienwege, Preise und Regeln vergleichen. Keine zweite Copy-Regelquelle schaffen. Widersprüche zwischen Kurs und Produkt als fachlich zu klärende Änderung benennen, nicht den gesprochenen Text nachträglich in eine Empfehlung umschreiben.
5. `python3 -I -B scripts/kursstand.py --index` baut nur den Themenindex neu. `python3 -I -B plugins/outreach/tests/test_kurs.py` prüft Suchfragen, Grenzen und Fehlerfälle ohne Netz. Anschließend den öffentlichen Vergleich wiederholen und die geänderten Zeitlinks testen. Bei einer neuen Veröffentlichung die Version in beiden Outreach-Manifesten und den Changelog nachführen. Keine automatische Veröffentlichung oder Installation.

## Erstbestand vom 15.12.2026

Die 48 öffentlichen Kapitel sowie das separate Video vor dem Onboarding wurden mit den öffentlichen Medien abgeglichen. Für die 33 Anleitungen und das Grundkurskapitel zur positiven Antwort ließen sich die Szenen anhand der Produktionszeiten und der übereinstimmenden Tonverläufe zuordnen. Bei den anderen Kapiteln wurden die Zeitmarken aus dem lokalen Sprachabgleich abgeleitet. Die Kostenpassage des Onboardings und geänderte Titelverweise folgen der veröffentlichten Aufnahme. Bei aktuellen Preisen und Versandentscheidungen hat der heutige Kontostand Vorrang. Ein Video ist kein Versandauftrag.
