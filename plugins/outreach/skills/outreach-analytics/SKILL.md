---
name: outreach-analytics
description: 'Für „Wie läuft meine Kampagne?“, „Wie viele echte Antworten?“, „Welcher Schritt oder welche Variante?“ und „Hat das Video geholfen?“. Misst, ohne Einstellungen oder Versand zu ändern. Keine Einzelbearbeitung des Postfachs.'
---

# Was die Zahlen belegen

> **Kursfrage:** Bei Erklärbedarf die passende Stelle über `outreach-kurs` heranziehen. Reine Lernfragen ohne Kontozugriff beantworten. Für die Ausführung gelten die Regeln dieses Skills.

1. Workspace und Kampagne eindeutig zuordnen. In `get_instantly_status` Verbindung, externes Ziel, letzte Synchronisation und Änderungen an der Sequenz prüfen. Bei mehreren Zielen nicht zusammenzählen. Bei fehlendem Zugang nur vom Nutzer mitgebrachte aggregierte Daten auswerten. Unklare Zuordnung zuerst lösen.
2. `get_instantly_analytics(campaign_id, part="engagement")` für den gespeicherten Stand, `part="daily"` für 7, 30 oder 90 Tage, `part="variants"` für die Zahlen je Schritt und den Testentscheid der App nutzen. `refresh=true` nur für ausdrücklich aktuelle Zahlen. Ein fehlerhafter Teil ist eine Lücke, kein Nullwert. `sync_instantly` ist ein separater Abgleich, kein Teil eines reinen Leseauftrags. Ohne diese Werkzeuge die vorhandenen Berichte oder `outreach-instantly` heranziehen. Keine Vollauszüge aus dem Postfach.
3. Vor jeder Quote Quelle, Zeitpunkt, Zeitraum, betrachtete Gruppe, Zähler und Nenner klären. Kontaktierte Leads sind weder alle importierten Leads noch die Summe versandter Mails. Nicht tägliche Einzelwerte als eindeutige Firmen summieren. Nur denselben Zeitraum mit gleich langer Antwortchance vergleichen. Bei mehreren Empfängern je Firma die Zähleinheit nennen.
4. Getrennt berichten: nachweisliche Erstkontakte, Bounces, Abmeldungen, menschliche Antworten, nachvollziehbares Interesse, gebuchte und durchgeführte Termine. Keine Reaktion aus einer Öffnung ableiten. Eine Interessenmarkierung ist keine verifizierte positive Antwort. Abwesenheiten, Maschinenantworten, unklare Antworten und eigene Ausgänge nicht als menschliches Interesse werten. Fehlt eine überprüfbare Trennung, nur die tatsächlich vorliegenden Statuszahlen nennen. Kein Terminstatus ist kein Beweis, dass nie ein Termin stattfand.
5. Menschliche Antwortquote = verschiedene antwortende Personen geteilt durch tatsächlich angeschriebene Personen derselben Gruppe. Positivanteil = verschiedene positiv Antwortende geteilt durch menschlich Antwortende. Positive je Erstkontakt gesondert benennen. Bei null oder fehlendem Nenner keine Quote. Messung mit wenigen Kontakten als vorläufig kennzeichnen. Orientierungswerte nur aus aktuell belegter Produktvorgabe, nie als Erfolgszusage.
6. Je Schritt nur tatsächlich erreichte Empfänger und die damalige Versandfassung betrachten. Bei mehreren Textständen getrennt ausweisen, wenn eindeutig zuordenbar. Ein späteres Follow-up erreicht eine andere Auswahl als Mail 1. Die letzte Nachricht vor der Antwort ist kein Nachweis der Ursache. Bei einem Variantentest `phase`, `missing`, `verdict` und verfügbare Gewinneroptionen wiedergeben. Keine Variante umschalten. Ohne ausreichende Basis keine Empfehlung als Testsieger ausgeben.

**Rechenprobe, fiktiv:** 240 Erstkontakte, 30 verschiedene Rückmeldungen, davon 6 reine Abwesenheiten, 24 menschliche Antworten, 3 davon nachweislich interessiert. Das ergibt 10 % menschliche Antworten, 12,5 % Positive unter den Antworten und 1,25 % Positive je Erstkontakt. Für Termine fehlt ein Beleg. Sind nur aggregierte Labels bekannt, ist diese Aufteilung nicht ohne Weiteres möglich.

**Bei einer gewünschten Profilaktualisierung:** Nur die belegten Gruppen, den Zeitraum und die Aussagegrenzen an `outreach-icp` weitergeben. Keine Antwort als gewonnenen Auftrag umdeuten und kein automatisches Nachladen aus dem CRM.

**Abschluss:** Ein Satz Ergebnis, kompakte Zahlen mit Datenstand, eine wesentliche Einschränkung. Bei Diagnosewunsch an `outreach-optimierung` mit dieser Messung weitergeben. Keine Einzelantworten zitieren.
