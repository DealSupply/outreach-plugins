---
name: outreach-export
description: Use when user says "outreach:export", "Kampagne exportieren", "Leads exportieren" (einer Kampagne), "Freigaben exportieren", "als Excel", "als CSV", "Excel-Datei", "CSV für Instantly", "CSV fürs CRM", "Export herunterladen", "Download-Link", or wants the leads of a campaign as a file. Exportiert die Leads einer Kampagne als Excel oder CSV über den MCP (export_campaign_leads), mit denselben Zwecken und Sperren wie der Export-Dialog der App.
---

# Outreach Export — Leads einer Kampagne als Excel oder CSV

Liefert dieselbe Datei wie der Export-Dialog der App. Die Datei entsteht auf dem Server im Hintergrund; zurück
kommt ein Download-Link, keine Zeilen im Chat. Den Bestand oder eine Liste als Zeilen (oder den Abgleichsindex)
liefert `export_leads`, siehe `outreach-lists`.

Braucht MCP 4.4.0 (`ping`). Kennt der Server `export_campaign_leads` nicht, auf die App verweisen: Kampagne öffnen →
„Exportieren“.

**Für Instantly erst die Integration prüfen.** Will der Nutzer die Leads für Instantly (Zweck `sending`) und nennt
`ping.features` `instantly_status`, zuerst `get_instantly_status(campaign_id)` lesen. Ist die Kampagne verknüpft
(`instantly.linked`; ist es falsch, `instantly_campaign_id` aber gefüllt, ist die Verknüpfung gestört: erst im Reiter „Versand“ klären), ist die Übertragung über die Integration meist der bessere Weg: Mit `instantly_transfer` überträgt
`push_leads_to_instantly` die freigegebenen Leads mit Vorschau, `token` und Ja (`outreach-launch`, Phase 2,
Schritt 3f), DealSupply führt dann den Stand und gleicht Antworten ab. Das anbieten; will der Nutzer trotzdem
eine Datei, oder fehlen Fähigkeit oder Verknüpfung, gilt der Ablauf unten. Leads einer verknüpften
Instantly-Kampagne nie per Datei und Tunnel nach Instantly schreiben, wenn sie dort über die Integration
liegen sollen: Sonst stehen sie doppelt, und die App kennt den Stand nicht.

> **Fehler und Wünsche:** Es gilt die Melde-Regel aus dem Skill `outreach`: Nach einem Fehler, den du nicht selbst lösen kannst, fragen, ob du ihn an DealSupply melden sollst, und erst nach einem Ja `report_feedback` mit `attach_last_failure=true` aufrufen. Einen Wunsch, den DealSupply nicht kann, als Wunsch melden anbieten.

**Was soll herauskommen?** Zweck und bereits vereinbarte Auswahl aus „Kundengespräch v1“ und „Offer-Briefing v1“ übernehmen. Für eine Demo mit einzelnen Beispielkunden genau deren bestätigte IDs verwenden, nie alle Freigaben der Kampagne. Ist nur eine Mailansicht gewünscht, nach Möglichkeit `get_lead_mails` nutzen, keine Datei erzeugen. Eine Vorschau der Exportmenge endet bei `dry_run=true`.

## Ablauf

1. **Kampagne bestimmen:** `list_campaigns`, bei mehreren Treffern nachfragen.
2. **Zweck klären** (eine Frage, wenn nicht klar):
   - `sending`: CSV für Instantly und andere Versandwerkzeuge. Firma, Ansprechpartner, KI-Variablen und fertige
     Mails, nur Leads, die versendet werden dürfen.
   - `overview` (Standard): Excel zum Anschauen. Alle Spalten, Blatt „Zusammenfassung“, eigene Blätter für
     Personen, Mails und Recherche; nichts fällt weg, Probleme sind markiert.
   - `crm`: CSV fürs CRM. Firma, Ansprechpartner, Kontaktwege, Urteil, Status, eigene Felder.
3. **Welche Leads:** `scope` = `approved` (Standard, nimmt auch schon exportierte Leads wieder mit), `approved_new`
   (Freigaben, die noch nicht exportiert sind; für eine Folgeliste zum Versand diesen nehmen; ab MCP 4.127.0 fehlt ein
   exportierter Lead darin auch nach neuer Mail und neuer Freigabe, die neue Fassung steht dann nur in `approved`),
   `all` (alle der Kampagne) oder `selection` mit `lead_ids`.
   - **Auswahl nach Filter oder Ansicht (ab MCP 4.32.0):** `export_campaign_leads` nimmt selbst keinen Filter.
     Will der Nutzer nur einen Teil („nur die aus Wien“, „die Ansicht Score über 70“), die Leads mit
     `list_leads(campaign_id, filter=…, view_id=…)` holen (Ort `campaign`; Feldnamen aus `describe_lead_filters`, etwa `location.city`; Aufbau des Ausdrucks: `outreach-lists`,
     „Filter und Ansichten“) und deren `lead_ids` mit `scope="selection"` übergeben. Vorher mit
     `count_leads(place="campaign", campaign_id, filter=…, view_id=…)` zählen: `list_leads` gibt höchstens 2000 IDs
     zurück (`lead_ids_truncated`), bei mehr den Filter teilen und die IDs sammeln. Beim Zweck `sending`
     gelten die Sperren des Exports weiter: Was nicht freigegeben oder gesperrt ist, nennt `dry_run` unter `excluded`. IDs,
     die nicht zur Kampagne gehören, fallen ohne Hinweis weg: `leads` und `excluded` mit der Zahl der übergebenen IDs vergleichen. Bei
     `overview` und `crm` bleiben diese Leads in der Datei. Auf älteren Servern die
     Auswahl über `list_leads` im Listen-Modus oder bekannte IDs.
   - **Doppelt anschreiben vermeiden:** `selection` lässt schon kontaktierte und an Instantly übergebene Leads in der
     Datei, und `list_leads` mit `filter` oder `view_id` blendet sie nicht aus. Für den Zweck `sending` deshalb immer
     `contact_status="not_contacted"` an `list_leads` mitgeben und vom Nutzer genannte IDs vorher prüfen.
     Kontaktierte nur auf ausdrücklichen Wunsch.
     `count_leads` kennt `contact_status` nicht und zählt Kontaktierte mit. Für dieselbe Zahl die Bedingung
     `{"field":"contact.status","op":"in","values":["not_contacted"]}` in den Filter aufnehmen.
4. **Erst zählen:** `export_campaign_leads(campaign_id, purpose, scope, dry_run=true)`. Dem Nutzer kurz nennen:
   `leads` in der Datei, was mit welchem Grund fehlt (`excluded`: `not_approved`, `do_not_contact`, `contacted`,
   `not_qualified`, `no_address`, `foreign_address`, `blocked_address`, `invalid_address`, `person_changed`, `missing_text`) und was markiert ist (`flagged`).
   - **`exported_before` (ab MCP 4.127.0) immer nennen,** wenn es über 0 liegt: So viele Leads der Datei standen schon in einer früheren. Wurde die verschickt, bekämen sie dieselbe
     Ansprache noch einmal. `exported_left_out` zählt, wer bei `approved_new` deshalb fehlt.
   - **`missing_text` (ab MCP 4.124.0):** Diesen Leads fehlt ein KI-Text, sie bekommen in keiner Datei eine Mail. `missing_texts` nennt die ersten 50 mit den
     Variablen: vor dem Export schreiben lassen. Auf älteren Servern steht stattdessen `[NOT GENERATED]` in der Mail.
   - **`person_changed` (ab MCP 4.142.0):** Der Ansprechpartner hat gewechselt, die Mail grüßt noch die frühere Person oder ginge an ihr Postfach
     (`outreach-verify`, „Mail wartet nach neuem Ansprechpartner“). Mit solchen Leads in der Datei kommt die Spalte `send_blocked` immer dazu: diese Zeilen nicht anschreiben.
   - **`blocked_address` (ab MCP 4.129.0):** Die Versandadresse gehört zu einem anderen, gesperrten Lead: auslassen.
   Nur mit `sendable_only` (Zweck `sending`) fehlen diese Leads. Sonst sind sie in der Datei; „nicht freigegeben“ und „schon kontaktiert“
   stehen dann nicht unter `flagged`. Einen leer gespeicherten KI-Text nennt keine der beiden Listen, die Mail in der Datei hat dort eine Lücke.
5. **Markieren nur auf Wunsch:** `mark_exported=true` stempelt die Freigaben in der Datei beim ersten Download (auch durch eine automatische Link-Vorschau) als
   exportiert, damit ein späterer `approved_new`-Export sie auslässt. Wie viele das sind, nennt `will_mark`, im Probelauf nur mit `mark_exported=true`; schon an Instantly übergebene Leads bekommen den Vermerk nicht. Typisch beim Zweck `sending`, sonst nicht.
   Fragen, wenn unklar. Der Vermerk ist kein Kontaktstatus: Versendet der Nutzer die Datei selbst, gelten die Leads weiter
   als nicht angeschrieben, und eine spätere Übertragung nach Instantly nimmt sie mit. Nach dem Versand anbieten, sie mit
   `mark_leads_contacted(lead_ids=[…], status="contacted", source="<Werkzeug, Kampagne>")` zu markieren.
6. **Starten:** Nur für den beauftragten Export im geprüften Workspace. Schon beim Probelauf dieselben `lead_ids`, Spalten, Format und Optionen verwenden. Bei Änderungen neu zählen, bei abweichendem Umfang erst klären. Dann derselbe Aufruf ohne `dry_run`. Die Antwort trägt `export_id` und `download_url`.
   Kommt `status: empty`, passt kein Lead. Dann gibt es weder Datei noch Link.
7. **Warten:** `get_lead_export(export_id)` alle paar Sekunden, bis `status` = `ready`
   (`failed`: `error` nennen; `expired`: neuen Export anbieten). Bei mehreren Dateien je Teil den Stand berichten, fertige Teile nicht erneut erstellen.
8. **Ausliefern:**
   - Mit Shell nur bei gewünschtem lokalem Download: `curl -fLo "<filename>" "<download_url>"` ins Arbeitsverzeichnis, Pfad nennen. Bei `mark_exported=true` löst bereits dieser Abruf die Markierung aus. Für einen reinen Linkauftrag auch zum Testen nicht abrufen.
   - Ohne Shell (Claude Desktop, claude.ai): den Link zeigen.
   - Antwortet der Link trotz `ready` mit 404: Das war ein Fehler des Servers vor MCP 4.42.1 bei manchen Konten.
     Dann den Export in der App anbieten und nach der Melde-Regel fragen, ob das gemeldet werden soll.

## Regeln

- Der Link braucht keine Anmeldung und gilt 24 Stunden. Er gehört nur dem Nutzer: nicht in Tickets, Mails oder
  geteilte Dokumente kopieren.
- `get_lead_export` wiederholt den Link nicht. Ihn aus der Antwort von Schritt 6 nehmen.
- KI-Variablen und Mails stehen nur bei freigegebenen Leads. Fehlende Freigaben melden, nicht nachholen. Mit Datei oder Link endet der Auftrag. Weder `sending` noch `crm` erlaubt Übertragung, Versand, Statuswechsel auf kontaktiert oder weitere Verarbeitung.
- **Die Datei enthält immer Variante A,** auch wenn A abgeschaltet ist oder den Test verloren hat. Soll eine andere Fassung hinaus, ihren Text vorher in A übernehmen
  (`outreach-kampagne-aendern`). Unterschrift und Abmeldelink fehlen, das Versandwerkzeug muss sie ergänzen.
- Wer nach dem Schreiben der Datei gesperrt wird, bleibt darin: kurz vor dem Versand neu exportieren.
- Spalten nur ändern, wenn der Nutzer es will: `dry_run` nennt in `columns` die Schlüssel; `columns` oder `preset`
  (`full`, `sending`, `crm`) überschreiben den Zweck, ebenso `format` (`xlsx`, `csv`) und `sendable_only`.
- Ungeprüfte Adressen: Der Export prüft keine Adressen und hält dafür nichts zurück. Die Einstellung „Nur
  zustellbare Adressen“ einer Kampagne (ab DealSupply v4.22.0) gilt nur für die Übertragung an Instantly, nicht
  für die Datei. Beim Zweck `sending` dem Nutzer deshalb sagen, dass die Datei auch Leads mit ungeprüfter
  Versandadresse enthalten kann, und eine Prüfung der Adressen vor dem Versand empfehlen: in der App über die Auswahl
  der Leads („Adressen prüfen“, kostet Credits), über den MCP mit `quote_address_check` und nach dem Ja zum Preis
  `start_address_check` (wenn `ping.features` `address_check` nennt), als Power-up im Lauf oder im Versandwerkzeug. Siehe
  `outreach-launch`, Phase 2.
- Leads aus Leads finden tragen ab MCP 4.24.0 die Attribute `maps_claim_status` und `maps_star_scores`. In der
  Datei sind das die Spalten `attr_maps_claim_status` und `attr_maps_star_scores` (Zwecke `overview` und `crm`,
  nicht `sending`); eine leere Zelle heißt „nicht bekannt“.
- Ab MCP 4.46.0 trägt die Datei zur Telefonnummer ihre internationale Form und die Art der Leitung: Spalten
  `phone_number_e164` und `phone_type` (`mobile`, `landline`, `service`, `unchecked` = nicht geprüft), dazu
  `profile_phone_types` zu den Nummern aus `profile_phones`. Für das Nachtelefonieren hilft das beim Sortieren;
  gesucht wird dabei keine Nummer.
  Die Kürzel stehen in der CSV. Excel zeigt dafür deutsche Wörter.
- Höchstens 25.000 Leads je Datei (`too_large`): Umfang eingrenzen oder in Auswahlen teilen.
- Wie viele Leads in welchem Review-Reiter stehen (offen, freigegeben, exportiert, abgelehnt), nennt ab MCP 4.32.0
  `list_lead_views(place="review", campaign_id, with_counts=true)` in einem Aufruf; `dry_run` bleibt die Zahl, die
  für die Datei gilt.
- `mark_exported` braucht `leads:write`; fehlt das Recht bei gewünschter Markierung, einen Export ohne Markierung nur als Alternative anbieten.
- Zwei Personen je Firma (ab MCP 4.11.0): In solchen Kampagnen trägt die Datei die Spalten
  `second_person_email`, `_first_name`, `_last_name`, `_role` und `_status`. `rows_per_person=true` (nur CSV)
  gibt Person 2 eine eigene Zeile; für Instantly fragen, ob der Nutzer das will (jede Person ein eigener
  Kontakt), sonst bleibt eine Zeile je Firma.
  Ohne `sendable_only` nennt `second_person_email` auch Personen, die sich abgemeldet haben, unzustellbar oder schon in Instantly sind: vor dem Versand `second_person_status` prüfen.
  Eine Datei kennt weder den Abstand von einem Tag zwischen beiden Personen noch den Stopp der Firma nach einer Antwort. Beides
  muss der Nutzer im Versandwerkzeug selbst einrichten.
