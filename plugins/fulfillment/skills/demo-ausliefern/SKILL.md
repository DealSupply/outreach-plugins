---
name: demo-ausliefern
description: Nur bei eigenständigem Auftrag für eine konkrete geprüfte Empfängerversion wie „diesen Entwurf auf Netlify veröffentlichen“, „diesen SEO-Bericht als Link teilen“ oder „diesen Demo-Link am ausgewählten Lead speichern“. Nicht nach dem Bau, bei einer eingegangenen Antwort, für eine Kopiervorlage oder ein bloßes „passt“ starten.
---

# Eine einzelne beauftragte Aktion ausführen

**Keine automatische Kette.** Veröffentlichung, Speicherung am Lead und Antworttext sind getrennte Vorgänge. Nur die ausdrücklich beauftragte Aktion bearbeiten und dann stoppen. „Ausliefern“ ohne Angabe des gewünschten Schritts erst klären. Kein Versand, keine Nachricht oder Änderung im Postfach.

## Vor jeder Aktion

- Bei echten Antworten gilt `../fulfillment/SKILL.md`, Abschnitt „Nach einer Antwort“: zuerst die Übersicht über `outreach-inbox`, ohne Plugin anhand der Nutzerangaben. Nur mit einem ausgewählten Fall fortfahren. Aktuellen Verlauf, tatsächlich gesendete Variante, Empfänger und Absenderpostfach direkt vorher erneut abgleichen. Bei Empfänger- oder Postfachwechsel, geänderter Lage oder fehlendem Nachweis stoppen. `../fulfillment-referenzen/references/persoenliche-demo.md` beachten.
- Nur die **getrennte geprüfte Empfängerversion** verwenden. Zusage, Format, Firma, Inhalt, Dateinamen, Links und Metadaten kontrollieren. Keine Arbeitsordner, Testfälle, Quellenprotokolle, Vorlagensammlungen, privaten Daten oder vollständigen Firmenlisten hochladen. Bei Lücken zurück zur lokalen Prüfung. `qualitaet.md` ist nur eine Checkliste.
- Dem Nutzer Ziel, Inhalt, betroffenen Empfänger, Sichtbarkeit und mögliche Kosten der **einen** Aktion zeigen. Ein Link ist kein Zugriffsschutz. Bestätigung genau dieser Vorschau abwarten. Bei Änderungen neu prüfen. Ohne passende Werkzeuge nur eine Anleitung geben, niemals Erfolg behaupten.

## A. Eine geprüfte Seite veröffentlichen

Jede HTML-Seite braucht `<meta name="robots" content="noindex, nofollow">`, einen sichtbaren Entwurfshinweis und nach Möglichkeit `_headers`. Nur den isolierten Ausgabeordner verwenden. Unter `../fulfillment-referenzen/references/netlify.md` den passenden Weg nachschlagen: Netlify-Connector, CLI oder manuell per Drop. Neue, schwer erratbare Adresse ohne Personenangaben wählen. Bestehende Projekte nicht überschreiben.

Nach der Veröffentlichung Adresse öffnen, Inhalt, Bilder, Links und `noindex` prüfen. Ohne Zugriff die Prüfung als offen melden. Adresse und ggf. Löschtermin nennen. **Hier endet der Auftrag.** Nicht am Lead speichern, nicht versenden und nicht automatisch löschen.

## B. Einen SEO-Bericht als Link veröffentlichen

`share_quick_check` ist eine **eigene Veröffentlichung**, kein Teil von `quick_check` oder der SEO-Vorschau. Nur nach eigenem Auftrag und bestätigter Vorschau des konkreten Berichts einschließlich Kontaktdaten, Empfehlungen, Anbieter und Sichtbarkeit nutzen. Ist die Empfängerversion nicht prüfbar oder fehlen zugesagte Bestandteile, stoppen.

`share_quick_check(quick_check_id, agency_name="<absender-firma>", contact_line="<kontakt des absenders>", recommendations=[<geprüfte Empfehlungen>])` erzeugt die Adresse. Diese kann nur einmal angezeigt werden. Dem Nutzer die Adresse mit Prüfstand und angegebener Gültigkeit zurückgeben. Nicht zusätzlich bei Netlify veröffentlichen oder am Lead speichern. Ein Widerruf mit `revoke_quick_check_share(share_id)` ist wieder ein eigener Auftrag.

## C. Einen bereits geprüften Link am Lead speichern

Nur auf **separaten Speicherauftrag**. Richtigen Workspace, genau einen Lead, bestehende Werte, freigegebene Adresse und Datum vorab zeigen. Der Aufruf überschreibt vorhandene Werte ohne Rückfrage. Bei angeschriebenen Leads zeigt `get_lead_data` sie nicht (`contact_gate`). Den gespeicherten Link zeigt `count_leads(filter={"v":1,"where":[{"field":"lead.email","op":"eq","value":"<adresse des leads>"}]}, facets=["attr:demo-url","attr:demo-datum"])`. `total` muss 1 sein. `__none__` mit `count` 1 heißt: noch kein Link. Fehlt `attr:demo-url` in `facets`, dieselbe Abfrage ohne `facets` und mit der zusätzlichen Bedingung `{"field":"attr:demo-url","op":"is_set"}` wiederholen. `total` 1 heißt: Am Lead steht schon ein Link, dann stoppen und den Nutzer in der App nachsehen lassen. `total` 0 heißt: Dieser Lead hat noch keinen. `validation_failed` heißt: Das Feld gibt es noch nicht, oder kein Lead hat dort einen Wert. Liegt der Lead nicht im Standard-Workspace, `workspace` mitgeben. Ohne E-Mail am Lead den Nutzer in der App nachsehen lassen. Beim ersten Mal auch sagen, dass die Felder `demo-url` und `demo-datum` neu im Workspace entstehen. Bei unklarer Zuordnung, fehlendem Schreibrecht oder bestehendem abweichendem Link stoppen. Kein testweises Schreiben. Mit passender Verbindung und bestätigter Vorschau:

```
bulk_set_lead_attributes(lead_ids=[<lead_id>], attributes={"demo-url": "<adresse>", "demo-datum": "<JJJJ-MM-TT>"}, create_missing=true)
```

Schlüssel mit Bindestrich, siehe `../fulfillment-referenzen/references/demo-link.md`. Ergebnis einschließlich `attributes_created` prüfen, nur tatsächlich bestätigte Änderungen berichten. Gespeichert ist der Link nur, wenn `updated` 1 ist und `missing_lead_ids` leer bleibt. `status: success` kommt auch dann, wenn der Lead nicht gefunden wurde. Hat das Feld im Workspace einen anderen Typ (Zahl, Datum), fällt ein unpassender Wert still weg. Deshalb danach mit derselben Abfrage nachsehen, ob der Link am Lead steht. Weder Veröffentlichung noch Versand anschließen.

## Nur ein Antworttext?

Zurück zu `persoenliche-demo.md`. Nur nach erneuter Verlaufsprüfung und mit geprüftem Lieferweg eine Kopiervorlage im Chat zeigen. Nie einen Link erfinden. Nichts im Postfach anlegen oder senden.
