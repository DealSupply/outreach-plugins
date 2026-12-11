---
name: demo-ausliefern
description: Veröffentlicht eine fertige Demo (Webseiten-Entwurf, SEO-Ergebnis, Anzeigen, Muster-Kampagne) nicht auffindbar bei Netlify, speichert den Link als demo-url am Lead in der Outreach-App und bereitet den nächsten Schritt vor, also anrufen und die Demo im Termin gemeinsam ansehen; erst nach zwei, drei vergeblichen Anrufversuchen eine kurze Mail mit Loom-Video und Terminlink, ohne Dateien. Verwenden bei „Demo veröffentlichen“, „Entwurf online stellen“, „Link für den Lead“, „Demo ausliefern“, „Netlify“, „Antwort an den Lead“, „Lead nicht erreicht“ oder nach jedem demo-Skill.
---

# Demo ausliefern

Die fertige Demo online stellen, so dass Suchmaschinen sie nicht finden und nur hat, wer den Link
bekommt, den Link am Lead speichern und den nächsten Schritt vorbereiten. Die Demo wird nicht
einfach per Mail geschickt, auch wenn die Cold-Mail angeboten hat, sie zuzusenden: Der Nutzer ruft
zuerst an und zeigt sie im Termin (Grundkurs „Nach der positiven Antwort“). Wissen (alle unter
`../fulfillment-referenzen/references/`): `netlify.md`, `demo-link.md`, `qualitaet.md`.

## Vorher prüfen

- Qualitätsprüfung (`qualitaet.md`) ist bestanden. Wenn nicht: zurück zum Bau-Skill.
- Jede HTML-Seite enthält `<meta name="robots" content="noindex, nofollow">`. Kann die KI Dateien
  schreiben, liegt zusätzlich `_headers` im Ordner. Fehlt etwas, jetzt ergänzen.
- Entwurfs-Hinweis ist sichtbar.

## 1. Weg wählen

| Lage | Weg |
|---|---|
| Netlify-Connector verbunden (Netlify-Tools vorhanden) | Connector |
| Claude Code oder Codex mit Shell | Netlify CLI (bei erstem Mal `login`) |
| sonst (claude.ai ohne Connector, andere KI, No-Code) | Netlify Drop |

Hat der Nutzer noch kein Netlify-Konto: kurz erklären, warum es nötig ist (ohne Konto wird die Seite
nach einer Stunde entfernt) und wie es geht (netlify.com). Der Gratisplan reicht für etwa 20
Veröffentlichungen im Monat (`netlify.md`). Einmalig.

## 2. Veröffentlichen

1. Projektname nach Schema `entwurf-<firma-kurz>-<6 zufällige Zeichen>` bilden und nennen.
2. Dem Nutzer sagen, was veröffentlicht wird (Ordner, Anzahl Dateien), und bestätigen lassen.
3. Veröffentlichen nach dem gewählten Weg (`netlify.md`).
4. Adresse öffnen bzw. abrufen und prüfen: Seite lädt, Bilder sind da, `noindex` ist aktiv. In
   Claude Code: `curl -sI <adresse> | grep -i x-robots-tag` und `curl -s <adresse> | grep -i noindex`.
   Sonst: den Nutzer die Seite öffnen lassen, Rechtsklick → Seitenquelltext anzeigen, nach
   `noindex` suchen.

## 3. Link am Lead speichern

Mit Outreach-Verbindung:

```
bulk_set_lead_attributes(lead_ids=[<lead_id>], attributes={"demo-url": "<adresse>", "demo-datum": "<JJJJ-MM-TT>"}, create_missing=true)
```

Schlüssel mit Bindestrich, nie mit Unterstrich (Grund in `demo-link.md`); `attributes_created` in
der Antwort prüfen. Ohne Verbindung oder ohne Schreibrecht: Link dem Nutzer nennen, er trägt ihn in
der App am Lead ein.

## 4. Nächster Schritt: anrufen, im Termin zeigen

Nach `demo-link.md`:

1. **Anrufen statt schicken.** Dem Nutzer sagen: Die Demo nicht vorab schicken, auch wenn der Lead
   darum bittet. Er ruft an, hört, was der Betrieb braucht, und macht einen Termin aus, an dem beide
   die Demo gemeinsam ansehen. Fragt der Lead, warum nicht per Mail: Sie ist noch in den letzten
   Feinheiten und wird im Termin gezeigt. Dazu die kurze Gesprächshilfe aus `demo-link.md`.
2. **Im Termin** erst fragen, dann die Demo gemeinsam durchgehen (Bildschirm teilen, Link aus
   Schritt 3).
3. **Niemand erreicht** nach zwei, drei Versuchen: Der Nutzer nimmt ein kurzes Loom-Video auf und
   zeigt darin die Demo. Die Mail dazu nach `demo-link.md` schreiben: Loom-Link und Link zur
   Terminbuchung, keine Dateien und nicht der Link zur Demo. Dem Nutzer zum Kopieren geben. **Nie
   selbst versenden**; der Versand läuft im Postfach des Nutzers bzw. in Instantly.

## 5. Merken und aufräumen

Dem Nutzer eine Zeile für seine Demo-Liste geben: `Firma | Adresse | Datum | Lead in der App`.
Hinweis: Demos ohne Auftrag nach 30 Tagen löschen (`netlify.md`, Abschnitt Aufräumen), dazu das
Löschdatum nennen. Fragt der Nutzer „welche Demos sind alt“, seine Demo-Liste durchgehen; in der App
stehen `demo-url` und `demo-datum` am Lead.

## Abschluss

Kurz: Adresse, `noindex` geprüft ja/nein, Link am Lead gespeichert ja/nein, nächster Schritt
(anrufen und Termin; die Loom-Mail nur nach vergeblichen Versuchen), Löschdatum.
