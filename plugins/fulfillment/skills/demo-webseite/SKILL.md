---
name: demo-webseite
description: Erstellt eine lokale Webseiten-Demo für eine konkrete Zusage bei „Startseitenentwurf für den Lead“, „versprochene Landingpage“ oder „Website-Vorschau für den ausgewählten Betrieb“. Ergebnis ist eine lokale Vorschau, keine Veröffentlichung.
---

# Demo-Webseite

Aus der Website eines Leads einen modernen Entwurf bauen, der genau das zeigt, was die Cold-Mail
versprochen hat. Ziel: Der Lead sieht seine eigene Firma, besser dargestellt, in unter einer Minute.

Wissen dazu (alle unter `../fulfillment-referenzen/references/`): `webseiten-bauplan.md` (Aufbau, Gestaltung,
Technik), `qualitaet.md`, `recht-und-grenzen.md`, `umgebungen.md`, `netlify.md`.

## Sonderfall: Prozessprobe

Bei einer interaktiven Prozessdemo nur die vereinbarten Schritte abbilden. Beispiel: fiktive Anfrage auswählen, lokal nach zwei nachvollziehbaren Kriterien zuordnen und die vorgeschlagene Aufgabe anzeigen. Einen zweiten Pfad und fehlende Angaben prüfen. Keine echten Formulare, externen Skripte, Webhooks oder CRM-Schreibvorgänge auslösen. Die folgenden Website-Abschnitte sind dann keine Pflicht. Ohne Dateifunktion die Logik und Beispieldaten liefern, nicht als fertige Integration bezeichnen.

## Eingaben

Bei echten Antworten zuerst `../fulfillment/SKILL.md` (Abschnitt „Nach einer Antwort“) beachten. Übersicht über `outreach-inbox`, Auswahl eines Falls, dann die tatsächlich gesendete Variante und den Verlauf prüfen. Ohne Plugin den Nutzer auswählen und den Verlauf belegen lassen. Bei Empfänger- oder Postfachwechsel stoppen. Bei synthetischen Proben nur die vorgegebenen Testangaben nutzen.

- **Zusage:** Umfang, Format und ausdrücklich genanntes Detail. Bei fehlendem Wortlaut nachfragen, nicht aus dem heutigen Blueprint ableiten.
- **Firma:** Belegte Angaben zu Website, Ort und Kontakt. Für angeschriebene Leads den `contact_gate` von `get_lead_data` respektieren.
- **Absender:** Firma und Name des Nutzers für die Entwurfsleiste, dazu der Link zu seinem Impressum für die Fußzeile.

## Ablauf

### 1. Steckbrief (5 Min.)

Website des Leads lesen: Startseite, Leistungen, Über-uns, Kontakt, Impressum. Dazu das
Google-Profil (Bewertungen) und, falls der Nutzer ihn hineinkopiert, den Recherche-Bericht aus der App. Steckbrief nach Abschnitt 1 des Bauplans schreiben und dem
Nutzer zeigen, Lücken markieren. Bilder und Logo mit Thema auflisten.

### 2. Struktur festlegen (2 Min.)

Abschnitte nach Abschnitt 2 des Bauplans wählen, passend zur Branche. Nennt der Feinheiten-Satz
ein On-Top-Detail, bekommt es einen eigenen, sichtbaren Abschnitt (der feste Satz ohne Detail
verspricht keins). Dem Nutzer in einer Zeile nennen:
„Startseite mit Hero, Leistungen, Bewertungen, Buchungsbereich, FAQ, Kontakt.“

### 3. Bauen (10–15 Min.)

Eine `index.html` nach Abschnitt 3 und 4 des Bauplans:

- Entwurfs-Leiste oben, `noindex` im `<head>`
- Texte neu formuliert aus dem Steckbrief. Die Website spricht die **Kunden des Leads** an, also
  die Anrede, die der Lead auf seiner eigenen Seite nutzt (nicht die Anrede der Kampagne)
- Farben aus dem Logo abgeleitet, Systemschriften
- Nur erlaubte Bilder lokal und verkleinert verwenden (`bilder/`), sonst Farbflächen. Keine externen Tracker oder nachgeladenen Fremdinhalte.
- Bei „Google und KI-Suchmaschinen“ im Offer: Abschnitt 5 des Bauplans vollständig umsetzen

Ablage: Ordner `entwurf-<firma-kurz>/` mit `index.html`, `_headers` (wenn die KI Dateien schreiben
kann, siehe `netlify.md`), `bilder/` und Logo. Ohne Dateisystem: Datei zum Herunterladen bzw. HTML-Code-Block mit Speicher-Anleitung
(`umgebungen.md`).

### 4. Prüfen (3 Min.)

`../fulfillment-referenzen/references/qualitaet.md` nur als Checkliste nutzen. Harte Punkte und Webseiten-Punkte prüfen. Mit lokalem Browser bei 375 px und 1280 px ansehen, alle zugesagten Wege durchspielen und Rücksprünge testen. Ohne Browser die Sichtprüfung als offen kennzeichnen.

### 5. Abstimmen und stoppen

Den Entwurf lokal oder im Chat zeigen. Nur gewünschte Korrekturen einarbeiten, erneut prüfen und zeigen. Die getrennte Empfängerversion enthält nur die Dateien einer Firma, keine Arbeitsnotizen, Testdaten, alten Bilder oder versteckten Fremdangaben. Auch Dateinamen, Metadaten, Links und das sichtbare Detail prüfen. Ein Okay zum Entwurf ist kein Veröffentlichungsauftrag. Kein Upload, kein Speichern am Lead oder im Postfach, kein Versand.

## Grenzen

- Klickbare Vorschau lokal simulieren und als Entwurf kennzeichnen. Keine Datenübermittlung, echte Buchung, Bestellung oder Zahlung. Eine reine Ansicht nicht als funktionierenden Ablauf ausgeben.
- Kein Klon der alten Seite mit neuen Farben: Struktur und Texte werden neu gedacht.
- Keine Inhalte, die der Lead nicht hat (Team-Mitglieder, Leistungen, Preise, Auszeichnungen).
- Mehrseitige Entwürfe nur, wenn das Offer sie verspricht (Bauplan, Abschnitt 4).
