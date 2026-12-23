---
name: demo-video
description: 'Für „eine Aufnahme für viele Firmen“, „persönliches Erklärungsvideo“ und „MP4 für den ausgewählten Entwurf“. Führt durch das DealSupply Videostudio für zwei Auswahlwege oder den lokalen Standbildschnitt. Kein Upload, keine Postfachänderung, kein Versand.'
---

# Eine Aufnahme, ein geprüftes Werkstück je Firma

Bei neuen Antworten zuerst `outreach-inbox`, ohne Plugin eine knappe Übersicht des Nutzers. Nur nach Fallauswahl den Ablauf aus `../fulfillment-referenzen/references/persoenliche-demo.md` nutzen. Bei einem reinen Kursbeispiel direkt mit synthetischen Inhalten arbeiten.

Den tatsächlichen Lieferumfang klären. Eine Erklärung ersetzt weder die Website noch einen interaktiven Rechner. Nur die eigene oder freigegebene Aufnahme und geprüfte Ansichten genau einer Firma verwenden. Keine Aufnahme aus einem Kundengespräch. Ohne Aufnahme keinen fertigen Film behaupten.

## Freiwillig und unabhängig

Fragen jederzeit beantworten. Ein Video ist kein Pflichtschritt und braucht keinen eigenen Skill. Bei einer reinen Frage nur die gewünschte Option erklären, nichts installieren. Für eine Kampagne erst bei Startklarheit vorschlagen oder einrichten: in DealSupply vollständig eingerichtet, geprüft und bereit zur Freigabe. Ein lokaler Plan genügt nicht. Bei unpassender Leistung, vorhandener Lösung, Nein oder Schweigen nicht nachhaken. Eine eigenständig angefragte Studio-Probe ohne Kampagnenbezug darf ohne Konto stattfinden. Ein bereits zugesagter Film bleibt zu liefern, die Wahl des Werkzeugs bleibt frei.

## Klickbare Entwürfe: eine Aufnahme, mehrere Firmen

Nur wählen, wenn **Einstieg → zwei Alternativen → Vorschau → zurück** die zugesagte Bedienung abdeckt. Die Klicks laufen bei einer anderen Firma zu denselben Zeitpunkten ab. Nicht für beliebige Websites, weitere Folgefragen oder einen zugesagten SEO-Bericht umdeuten.

1. Beim ersten Mal **[Studio-ZIP herunterladen](https://github.com/DealSupply/video-studio/releases/download/v0.3.1/DealSupply-Videostudio-0.3.1.zip)** anbieten ([DealSupply Videostudio 0.3.1](https://github.com/DealSupply/video-studio/releases/tag/v0.3.1), Vorabversion). Nicht „Source code“ wählen. Auf dem Mac erprobt, unter Windows 10/11 x64 noch nicht auf einem Windows-PC getestet. Keine Installation oder Aktualisierung im Hintergrund. Bei einer vorhandenen passenden Vorlage direkt zu Schritt 3. Die ZIP vor dem Öffnen mit der Prüfsumme unten vergleichen.
2. Vollständig entpacken und `So funktioniert es.html` öffnen. Über „Einrichtungsauftrag kopieren“ im Chat mit lokalem Dateizugriff die Voraussetzungen prüfen lassen. Vor jeder Installation fragen. Ohne lokalen Zugriff nur anleiten. Im Studio zuerst „Ohne Kamera testen“. Dann gemeinsam fünf kurze Absätze ohne Firmennamen schreiben. Die Person gibt selbst Kamera und Mikrofon frei, spricht und klickt im Entwurf. Ablauf mit einer zweiten fiktiven Firma prüfen und lokal speichern. Die Drei-Minuten-Untergrenze gilt hier nicht.
3. Für die gewählte Firma die Anleitung `skills/persoenliche-videovorlage/Profil.md` **im entpackten Studio** nutzen. Keine zweite Website bauen, wenn der Entwurf die Zusage bereits erfüllt. Über „Erste Firma im Chat vorbereiten“ die gespeicherte Vorlage weiterverwenden. Bei „Rückmeldung an den Chat“ nur den sichtbaren Text mit Zeitpunkt übernehmen, keinen Zugriff auf die Aufnahme annehmen. Eine Änderung des gesprochenen Satzes braucht eine neue Aufnahme.
4. Richtige Firma und Fassung auswählen, abspielen und bestätigen. „MP4 erstellen“, „Fertige MP4 ansehen“, „MP4 herunterladen“ und „HTML speichern“. Film vollständig ansehen und anhören, die separate HTML-Datei mit beiden Wegen prüfen. Nie Kamera, Studio-Ordner oder fremde Entwürfe mitgeben. Danach zur Abnahme unten, nicht zum Standbildschnitt.

Prüfsumme der ZIP (SHA-256): `4875ecc1dd9aef31b274b3b4e592e527b684adef2743e91aa456d54bc2e67a48`. Bei Abweichung stoppen. Steht keine passende Aufnahme oder Umgebung bereit, nur den möglichen Ablauf beschreiben und das fehlende Ergebnis benennen.

## Alternativ: feste Szenen mit vier Standbildern

1. Nur bei passender Zusage diesen Weg wählen. Ohne Aufnahme nur den Szenenplan liefern.
2. Das eigene Kamerabild einmal für 3 bis 5 Minuten aufnehmen. Keine gesprochenen Firmennamen und keine Zeigegesten auf wechselnde Positionen. Die drei Übergänge an der gesprochenen Erklärung ausrichten. Die Übung `../fulfillment-referenzen/references/szenenprobe.html` enthält zwei fiktive Firmen, niemals weitergeben.
3. **Interaktive Demoseite:** Aufnahme und firmenspezifische Ansichten auf der individuellen lokalen Seite getrennt halten. Beim Start, Spulen und Neustart die richtige Ansicht anhand der aktuellen Abspielzeit wählen. Als eigene Fassung ohne andere Firmen und ohne Editor bauen. Der interaktive Entwurf bleibt auch ohne Video bedienbar. Wenn nur Text verfügbar ist, den Ablauf beschreiben, nicht als funktionierende Seite bezeichnen.
4. **MP4:** Das lokale Hilfsskript `scripts/render.py` setzt die eigene Aufnahme mit vier statischen PNG-Ansichten zu einer Datei zusammen. Dafür sind bereits vorhandenes FFmpeg und FFprobe nötig. Keine Installation. Das Skript liegt im Ordner dieses Skills, nicht bei der Aufnahme. Im freigegebenen Einzelordner mit vollem Pfad starten: `python3 -I "<ordner dieses skills>/scripts/render.py" kamera.mp4 1.png 2.png 3.png 4.png ausgabe.mp4 --wechsel 30 90 180`. Wechsel in Sekunden nach der Aufnahme wählen. Die vierte Szene muss vor dem Ende beginnen. Eingänge müssen lokale reguläre Dateien sein, nicht fremde Playlists. Kamera unten links freihalten. Das Skript überschreibt keine Ausgabe. Eine MP4 ist nicht klickbar. Die Aufnahme muss MOV oder MP4 mit Ton sein und 3 bis 5 Minuten dauern, sonst bricht es ab. Der Film hat 1280 × 720 Pixel. Nach einem Abbruch beim Rendern die Teildatei nicht verwenden und für den nächsten Versuch einen neuen Dateinamen wählen.

## Abnahme für beide Wege

Ausgabe öffnen, Anfang, Übergänge, Spulen, Ton, verdeckte Texte und letzten Frame prüfen. Bei einer echten Antwort vor dem Antworttext erneut den Verlauf und den Lieferweg nach `../fulfillment-referenzen/references/persoenliche-demo.md` prüfen. Ohne Sicht- und Hörprüfung als ungeprüft markieren. Bei fehlendem Material oder abweichender Zusage stoppen. Keine Veröffentlichung, keine Speicherung am Lead und kein Versand.
