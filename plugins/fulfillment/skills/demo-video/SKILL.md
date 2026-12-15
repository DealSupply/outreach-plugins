---
name: demo-video
description: 'Für „eine Aufnahme für viele Firmen“, „persönliches Erklärungsvideo“ und „MP4 für den ausgewählten Entwurf“. Bereitet eine lokale Demo mit festen Szenen vor, ohne Upload, neues Postfach oder Versand.'
---

# Eine Aufnahme, ein geprüftes Werkstück je Firma

Bei neuen Antworten zuerst `outreach-inbox`, ohne Plugin eine knappe Übersicht des Nutzers. Nur nach Fallauswahl den Ablauf aus `../fulfillment-referenzen/references/persoenliche-demo.md` nutzen. Bei einem reinen Kursbeispiel direkt mit synthetischen Inhalten arbeiten.

1. Den tatsächlichen Lieferumfang klären. Eine Erklärung ersetzt weder die Website noch einen interaktiven Rechner. Nur die eigene oder freigegebene Aufnahme und geprüfte Ansichten genau einer Firma verwenden. Keine Aufnahme aus einem Kundengespräch. Ohne Aufnahme nur einen sinnvollen Szenenplan liefern.
2. Das eigene Kamerabild einmal für 3 bis 5 Minuten aufnehmen. Keine gesprochenen Firmennamen und keine Zeigegesten auf wechselnde Positionen. Die vier Übergänge an der gesprochenen Erklärung ausrichten. Die Übung `../fulfillment-referenzen/references/szenenprobe.html` enthält zwei fiktive Firmen, niemals weitergeben.
3. **Interaktive Demoseite:** Aufnahme und firmenspezifische Ansichten auf der individuellen lokalen Seite getrennt halten. Beim Start, Spulen und Neustart die richtige Ansicht anhand der aktuellen Abspielzeit wählen. Als eigene Fassung ohne andere Firmen und ohne Editor bauen. Der interaktive Entwurf bleibt auch ohne Video bedienbar. Wenn nur Text verfügbar ist, den Ablauf beschreiben, nicht als funktionierende Seite bezeichnen.
4. **MP4:** Das lokale Hilfsskript `scripts/render.py` setzt die eigene Aufnahme mit vier statischen PNG-Ansichten zu einer Datei zusammen. Dafür sind bereits vorhandenes FFmpeg und FFprobe nötig. Keine Installation. Im freigegebenen Einzelordner: `python3 -I render.py kamera.mp4 1.png 2.png 3.png 4.png ausgabe.mp4 --wechsel 30 90 180`. Wechsel in Sekunden nach der Aufnahme wählen. Die vierte Szene muss vor dem Ende beginnen. Eingänge müssen lokale reguläre Dateien sein, nicht fremde Playlists. Kamera unten links freihalten. Das Skript überschreibt keine Ausgabe. Eine MP4 ist nicht klickbar.
5. Ausgabe öffnen, Anfang, Übergänge, Spulen, Ton, verdeckte Texte und letzten Frame prüfen. Ohne Sicht- und Hörprüfung als ungeprüft markieren. Bei fehlendem Material oder abweichender Zusage stoppen. Keine Veröffentlichung, keine Speicherung am Lead und kein Versand.
