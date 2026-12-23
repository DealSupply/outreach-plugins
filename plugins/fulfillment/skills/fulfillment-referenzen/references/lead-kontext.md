# Lead-Kontext aus der Outreach-App

> Referenz zu `fulfillment`. Welche Daten die Outreach-App liefert und wofür eine Demo sie nutzt.
> Alle Tools hier sind lesend, außer `bulk_set_lead_attributes` (siehe `demo-link.md`).

Bei eingegangenen Antworten zuerst `outreach-inbox` verwenden. Kontaktstatus und Blueprint ergänzen die Zuordnung, ersetzen aber weder Auswahlschritt noch aktuelle tatsächlich versandte Fassung. Bei abweichenden Daten gilt `fulfillment`, Abschnitt „Nach einer Antwort“. Keine pauschale Liste aller Kontakte nach der Auswahl abrufen.

## Kampagne: `export_campaign_blueprint(campaign_id)`

Die Antwort steckt unter `blueprint`.

| Feld | Bedeutung für die Demo |
|---|---|
| `blueprint.campaign.intelligence.offer_contract.title.value` | **Das Offer.** Genau das wird geliefert, außer bei „Angebot je Lead“ oder Schwerpunkten (dann `offer_text` des Leads, siehe nächste Zeile). Kampagnen aus dem Assistenten der App haben oft kein `title`. Dort steht das Ergebnis in `offer_contract.prepared.value` und der Angebotssatz nach dem Muster der Kampagne in `offer_contract.transition.value`. Steht in Mail 1 `{{ai.uebergang}}` (ab MCP 4.96.0), schreibt die KI seinen Anfang je Lead. |
| `blueprint.sequence.steps[0].body` | Mail 1 mit dem **Feinheiten-Satz**: Nennt er ein Detail („vor allem …“), wurde dieses On-Top-Detail versprochen und muss in der Demo sichtbar sein; der feste Satz „Ich bin gerade noch an den letzten Feinheiten dran.“ nennt keins. Andere Angebotsformen haben hier einen anderen Satz, etwa „Darin wären …“ oder die Bedingungen eines Pilotprojekts, oder gar keinen. Was der Satz nennt, ist ebenfalls zugesagt. Steht dort `{{ai.angebot_ausfuehrung}}`, schreibt die KI den Satz je Lead: dann aus `get_lead_variables(campaign_id, lead_id)` lesen. Steht dort `{{ai.offer_text}}` („Angebot je Lead“ oder Schwerpunkte), ist das versprochene Angebot der Wert von `offer_text` dieses Leads, nicht `offer_contract` |
| `blueprint.sequence.steps[0].variants` | Weitere Fassungen von Mail 1 (B, C …), nur wenn es einen Test gibt. Der Lead kann eine davon bekommen haben. `get_lead_mails(campaign_id, lead_id)` (ab MCP 4.59.0) zeigt alle Fassungen fertig ausgefüllt. `replied` nennt Mail und Fassung, auf die er geantwortet hat, sofern bekannt. Die Texte sind der heutige Stand der App, der Beleg bleibt die gesendete Mail |
| `blueprint.campaign.intelligence.campaign_brief.business.value` | Was der Nutzer verkauft; die Demo führt dorthin |
| `blueprint.campaign.intelligence.campaign_brief.usp.value` | Belege und Stärken des Nutzers (nie erfinden) |
| `blueprint.campaign.intelligence.campaign_brief.target_audience.value` | Zielgruppe; hilft bei Branche und Tonalität |
| `blueprint.campaign.language` | `de` oder `en` (ab MCP 4.7.0, fehlt es: `de`): die Antwort an den Lead in dieser Sprache |
| `blueprint.campaign.emailAgentConfig.salutation` | `du` oder `sie`: dieselbe Anrede in der Antwort an den Lead (nur bei `de`; englisch `Hi Vorname,`). Ist `emailAgentConfig` leer, gilt die Anrede der gesendeten Mail |

Fehlt `offer_contract`, das Offer **beim Nutzer erfragen**. `qualificationSettings.offer_summary`
beschreibt oft die bezahlte Leistung, nicht den Türöffner, und taugt deshalb nicht als Ersatz.

## Wer hat geantwortet: `list_leads`

```
list_leads(campaign_id, view_id="all", contact_status="opportunity", limit=200)
list_leads(campaign_id, view_id="all", contact_status="replied", limit=200)
```

- Zwei Abrufe, weil `contact_status` genau einen Wert vergleicht (eine Liste mehrerer Werte gibt es
  nicht). Ein Lead mit interessierter Antwort steht auf `opportunity`, nicht auf `replied`; nur mit
  `replied` fehlen genau die Leads, die den Türöffner am dringendsten brauchen.
- Reihenfolge: `opportunity` zuerst anbieten, danach `replied`.
- `view_id="all"` ist Pflicht (ab MCP 4.32.0). Ohne `view_id` zeigt `list_leads` die Warteschlange zum
  Schreiben. Dort fehlt jeder Lead, für den die KI in dieser Kampagne schon Mailtexte geschrieben hat, also
  auch fast jeder, der geantwortet hat. `fit_level`, `research_status` und `campaign_status` weglassen, auch
  leer: Zusammen mit `view_id` lehnt der Server sie ab.
- Ohne `limit` kommen nur 10 Leads, höchstens gehen 200. Ist `remaining` größer als 0, mit `offset` weiterlesen.
- `replied` und `opportunity` stehen am Lead, wenn die App den Status aus Instantly abgeglichen hat
  (Interesse in Instantly wird `opportunity`) oder der Nutzer ihn in der App gesetzt hat. Fehlt der
  Abgleich, nennt der Nutzer den Lead (Firma oder E-Mail); dann `search_leads(query="<Firma oder Domain>")`,
  außerhalb des Standard-Workspaces mit `workspace=<uuid>` aus der Antwort zur Kampagne (`workspace.uuid`).
- Weitere Werte: `not_contacted`, `exported_to_instantly`, `contacted`, `do_not_contact`, `all`. Ein Lead mit
  `do_not_contact` ist gesperrt (Abmeldung, Bounce oder Sperre): keine Demo und keine Antwort, auch wenn er vorher
  Interesse hatte.
- Der Kontaktstatus gilt für den Lead insgesamt, nicht je Kampagne. Ist er in mehreren Kampagnen, kann die
  Antwort zu einer anderen gehören. Deshalb immer den Verlauf prüfen.
- Den Lead bei offener Zuordnung mit dem Nutzer bestätigen, eine eindeutige Auswahl nicht wiederholen; eine Antwort kann auch eine Absage sein.

Jede Zeile liefert `id`, `company`, `website`, `city`, `phoneNumber`, `email`, `contactStatus`
und `appUrl`. Das sind die Grunddaten der Demo.

## Grenze: `get_lead_data` sperrt angeschriebene Leads

`get_lead_data` ist für die Mail-Erzeugung gebaut und lehnt jeden Lead ab, dessen Kontaktstatus nicht
`not_contacted` ist (Fehler `contact_gate`). Das trifft auch Leads, die schon an Instantly übergeben sind,
aber noch keine Mail bekommen haben. Den Recherche-Bericht gibt es trotzdem: `get_lead_variables(campaign_id,
lead_id)` liefert ihn unter `lead.research`, auch nach dem Kontakt. Import-Attribute zeigt es nicht. Deshalb:

1. Die **Website des Leads live lesen**; sie ist ohnehin die beste Quelle.
2. Braucht es den Recherche-Bericht (z. B. für das Lob aus Bewertungen), `lead.research` aus
   `get_lead_variables` lesen. Kommt `variables_not_found`, hat der Lead in dieser Kampagne keine Mailtexte.
   Dann den Nutzer bitten, den Lead in der App zu öffnen (`appUrl`) und den Bericht hineinzukopieren.
3. Google-Bewertungen (Schnitt, Anzahl, Lob) sonst direkt im Google-Profil des Leads ansehen.

`get_lead_data(campaign_id, lead_id, stage="research")` (ohne `stage` ist die Antwort sehr groß) funktioniert nur für Leads mit Kontaktstatus `not_contacted`, also
wenn eine Demo **vor** der Übergabe an Instantly entsteht. Gehört die Versandadresse laut Recherche zu einer
anderen Firma, lehnt es mit `foreign_sending_address` ab. In allen anderen Fällen liefert es zusätzlich
`lead.research.text`, `lead.research.decisionMaker` und `lead.customAttributes` (z. B. `google-rating`,
`review-count`, `google-rezensionstexte`; welche Felder es gibt, hängt vom Import ab).

**Vorrang der Quellen:** Website des Leads (live) > Recherche-Bericht > Import-Attribute.
Widersprechen sich Quellen (z. B. Telefonnummer), die Website nehmen und den Widerspruch melden.

## Was nie in eine Demo gehört

- Interne Felder der App (Score, Qualifizierungsurteil, Kategorie, `appUrl`)
- Namen aus Rezensionen (Datenschutz); Rezensionstexte nur sinngemäß und ohne Namen
- Persönliche E-Mail-Adressen; im Kontaktbereich nur, was auf der Website des Leads steht
