# Wünsche an eine bestehende Kampagne

Stand MCP 4.74.0 (14.12.2026). Jede Zeile gilt nur, wenn die Fähigkeit in
`ping.features` steht; sonst die letzte Spalte.

**Fähigkeit** `campaign_part_edit` heißt: auf Servern ohne `features` (MCP 4.27.0 bis 4.56.x) genügt es, dass
das Werkzeug in der Tool-Liste steht; nur `preview` und `stale_leads` fehlen dort.

**Regeln** = Teile für `get_copy_rules(campaign_id, parts=[…])`; „ganz“ = `["intro"]` und `["mails"]` und dazu
der Skill `outreach-copy`; „–“ = keine.

**Danach:** **A** = KI-Werte der Leads tragen den alten Stand (`stale_leads.rewrite_needed`): Zahl nennen, nur
nach Ja über `outreach-pipeline` neu schreiben. **B** = nur der feste Text wechselt, nicht versendete Leads
bekommen ihn mit dem nächsten Export, kein Lauf. **I** = Mails in Instantly: der alte Stand gilt dort bis zur
Übertragung. **I!** = geht sofort nach Instantly, eigenes Ja im Aufruf. **S** = gesperrt, solange die Kampagne
Mails schreibt (`campaign_is_writing`).

| # | Wunsch | Werkzeug | Fähigkeit | Regeln | Vorher sagen, Rückfrage | Danach | ohne Werkzeug / Fähigkeit |
|---|---|---|---|---|---|---|---|
| 1 | Betreff von Mail 1 ändern | `update_campaign_mail(mail=1, subject)` | `campaign_part_edit` | `subject` | unveränderte Test-Kopien folgen (`also_changed`); der Betreff-Typ einer Variante kann entfallen | B, I, S | Vollersatz oder App |
| 2 | Betreff für Mail 2 ff. setzen oder leeren | `update_campaign_mail(mail, subject)` | `campaign_part_edit` | `subject` | mit Betreff läuft die Mail nicht mehr im Thread; Folge nennen, dann ausführen | B, I, S | Vollersatz oder App |
| 3 | einen Satz oder Absatz einer Mail ändern | `update_campaign_mail(mail, body=ganzer Text)` | `campaign_part_edit` | `mail_1`; `mail_2` bis `mail_4` nur bei vier Mails, sonst `mails` | nur die geänderten Sätze gegenüberstellen | B, I, S | Vollersatz oder App |
| 4 | eine Mail neu schreiben | `update_campaign_mail(mail, body)` | `campaign_part_edit` | ganz | Entwurf zeigen | B (A bei neuem Platzhalter), I, S | Vollersatz oder App |
| 5 | Wartezeit einer Mail | `update_campaign_mail(mail, delay_days, delay_unit?)` | `campaign_part_edit` | – | Mail 1 hat keine; höchstens 60 Tage oder 1440 Stunden | I, S | Vollersatz oder App |
| 6 | eine Mail anhängen | `append_campaign_mail` | `sequence_edit` | ganz | der Abschied bleibt die letzte Mail; Dringlichkeit nur mit echtem Grund; höchstens 25 Mails | A bei neuer Variable, I, S | Vollersatz (`confirm_pushed_sequence_change` bei Instantly) |
| 7 | eine Mail löschen | `delete_campaign_mail` (Vorschau, dann `confirm` mit `mail_id`) | `sequence_edit` | – | Varianten gehen mit, Betreff wandert, Abschied oder Routing fallen weg; bei Instantly eigens fragen (`confirm_pushed_sequence_change`) | I, S | Vollersatz |
| 8 | Mails umstellen | – | – | – | Zahlen in Instantly hingen an der falschen Mail | I, S | Vollersatz oder App; Wunsch melden anbieten |
| 9 | Anrede du ⇄ Sie | `update_campaign_setting(salutation)` plus Mails, Varianten, Prompts | `campaign_part_edit` | ganz | Liste der Stellen, ein Ja (Ablauf „Anrede oder Sprache umstellen“); nur deutsche Kampagnen | A, I; Texte S | Vollersatz |
| 10 | Kampagne auf Englisch oder Deutsch | `update_campaign_setting(language)` plus alle festen Texte und Prompts | `campaign_part_edit` | ganz, in der neuen Sprache | faktisch ein Neuschreiben der Sequenz; Liste, ein Ja | A, I; Texte S | Vollersatz |
| 11 | Kampagne umbenennen | `update_campaign_setting(name)` | `campaign_part_edit` | – | – | – | App |
| 12 | Recherche-Stufe | `update_campaign_setting(research_tier)` | `campaign_part_edit` | – | neuer Preis; `research_tier_locked`, `deep` nicht im Test | gilt für neue Recherchen | App |
| 13 | Sperrliste oder Recherche-Auftrag | `update_campaign_setting(research_instruction)` und `update_ai_variable(intro)` | `campaign_part_edit` | `intro` | beide Stellen; Werkzeuge der Recherche gehen auf den Standard des Agenten | A, S (nur `intro`) | Vollersatz oder App |
| 14 | Zielgruppe, Kriterien, Ausschlüsse | `update_campaign_setting(qualification.*)` | `campaign_part_edit` | – | bestehende Urteile bleiben; Zahl nennen | neu urteilen nur nach Angebot und Ja | Vollersatz oder App |
| 15 | zwei Personen je Firma | `update_campaign_setting(recipients_per_company)` | `campaign_part_edit` | – | Person 2 braucht das E-Mail-Power-up (kostet); Firmen-Stopp in Instantly | – | Vollersatz |
| 15a | Land der Empfänger, Form der Mail (Grußwort, Komma, groß oder klein weiter, Grußformel), Vorschlag aus dem Begrüßungs-Prompt | `update_campaign_setting(country, greeting_word, greeting_comma, after_greeting, closing_du, closing_sie)`; Vorschlag mit `mail_form_proposal` (`accept` oder `decline`, `proposal_hash`) | `campaign_part_edit` | – | ab MCP 4.100.0, Ablauf „Land umstellen“; Komma weg, groß weiter, ss und die Grußformel von Land oder eigener Form setzt die App beim Versand, auch in schon geschriebenen Mails, ein Komma zurück, klein weiter und ein neues Grußwort erreichen nur neu geschriebene; bei Leads schon in Instantly bleiben die Werte, die Vorlage wechselt mit der nächsten Übertragung (`confirm_mail_form_instantly`, nach Ja `confirm_instantly: true`) | S | Vollersatz (`campaign.country`, `campaign.mailForm`) oder App |
| 16 | Ton der Mails, Zusatzanweisung der Mails | – | – | ganz | – | A | Vollersatz (`emailTone`, `emailAgentConfig.additionalPrompt`) oder App |
| 17 | Prompt von `intro`, `hallo`, `routing`, `firma` | `update_ai_variable(name, prompt)` | `campaign_part_edit` | `intro`, `salutation`, `routing`; `firma` nach `outreach-campaign` | eine Anweisung ist klein; neuer `intro` geht an unveränderte Intro-Varianten | A, S | `update_ai_variable` ab MCP 2.4.0, sonst Vollersatz |
| 18 | Variable anlegen, löschen, verschieben, umbenennen | `create_ai_variable`, `delete_ai_variable`, `move_ai_variable` | `campaign_manage` | neue Variable: ganz | Platzhalter in den Mails; `ai_variable_in_use`; Umbenennen = neu, tauschen, alt löschen | A bei neuer Variable, S | Vollersatz |
| 19 | Titel oder Beschreibung einer Variablen-Karte | `update_ai_variable(name, title, description)` | `campaign_part_edit` | – | erreicht keinen Prompt | – | App |
| 20 | Text oder Betreff einer Variante | `update_mail_variant(mail, variant, variant_id, subject, body)` | `variant_edit` | wie 1 bis 4 | Test startet neu; Typ kann entfallen (`variant_type_lost`) | B, I, S | Vollersatz; hält Instantly Varianten (`variants_transferred`) nur App |
| 21 | Variante an- oder abschalten | `update_mail_variant(…, active)` | `variant_edit` | – | eine aktive Variante bleibt; bei Instantly `confirm_instantly` | I! | Vollersatz oder App |
| 22 | Test beenden, Gewinner festhalten, Variante löschen | `decide_variant_test`, `delete_mail_variant` | `variant_edit` | – | `end` bei Instantly `confirm_instantly`; eine Variante in Instantly nur abschalten (`variants_locked`) | I! bei `end` | App |
| 23 | Test anlegen (eigene Variante, Kopie, Intro-Test) | `add_mail_variant(kind)` | `variant_edit` | eigener Text: ganz | nur auf ausdrücklichen Wunsch; genug Mails je Variante; kein Betreff-Test über das Werkzeug | A für `intro_b`, I, S | Vollersatz mit `variants` (`outreach-copy` → `fuer-erfahrene.md`) |
| 24 | Schwerpunkte ändern | – | – | – | abraten und auf „Angebot je Lead“ verweisen; den Schwerpunkt eines einzelnen Leads setzt `set_offer_focus` (Skill `outreach`) | – | nur auf Beharren: Vollersatz `offerFocuses` oder App |
| 25 | „Angebot je Lead“ an oder aus | `update_campaign_offer(offer_per_lead)` | `offer_per_lead_edit` | – | Mail 1, drei Variablen und Lead-Werte gehen mit; nur mit Station, `unavailable_reason` | A, I, S | ohne Leads mit Mails Vollersatz mit Station, sonst App (Angebots-Blatt) |
| 26 | Angebotskarten, eigene Anweisung, neue Vorschläge | `change_offer_card`, `update_campaign_offer(offer_prompt, use_built_instruction)`, `suggest_offer_cards` | `offer_per_lead_edit`; Vorschläge `offer_suggestions` | Anweisung: `mail_1` | `confirm_own_prompt` eigens; Vorschläge kosten (Preis aus `cost.credits_estimate`, `null` = unbekannt bzw. eigener KI-Schlüssel), schlagen den ganzen Einstiegs-Schritt neu vor, gehen nur bei offener Einrichtung; gewählte Vorschläge einzeln mit `change_offer_card` übernehmen | A, S | App |
| 27 | Leads aus der Kampagne nehmen | `remove_leads_from_campaign` (Vorschau, `confirm`) | `campaign_manage` | – | Leads in Instantly bleiben dort | – | App |
| 28 | Kampagne löschen | `delete_campaign` (Vorschau, `confirm_delete`) | `campaign_manage` | – | nicht umkehrbar; Instantly-Kampagne sendet weiter; `delete_leads` nur auf Wunsch | – | App |
| 29 | Kampagne kopieren | `duplicate_campaign` | `campaign_manage` | – | ohne Gewinner und Instantly-Stand; Power-ups nach Workspace; Kampagnen-Limit | – | Export und `create_campaign` (`outreach-campaign`) |
| 30 | Änderungen nach Instantly übertragen: Mails, Leads, automatisch übertragen | Mails `transfer_mails_to_instantly` (Vorschau, `confirm`, eigens `confirm_overwrite`); Leads `push_leads_to_instantly` (Vorschau mit `token`, `confirm` mit `token`, eigens `confirm_unchecked`); `set_instantly_auto_push` (Einschalten nur auf Wunsch, Vorschau, `confirm`); Stand vorher `get_instantly_status` | `instantly_transfer`; Stand `instantly_status` | – | neue Mails gelten auch für Leads, die schon in Instantly sind; Leads übertragen löst Versand aus und lässt sich nicht zurücknehmen; nie über den Tunnel (`use_campaign_tool`) | – | App, Reiter Versand; Leads ohne Integration per CSV (`outreach-export`). Ablauf: `outreach-launch`, Phase 2, 3d bis 3f |
| 31 | mit Instantly verbinden: neue Instantly-Kampagne anlegen oder eine bestehende verknüpfen, Variablen zuordnen, Verknüpfung lösen | `create_instantly_campaign` (Vorschau, `confirm`); `list_instantly_campaigns` und `link_instantly_campaign` (Vorschau mit `effects`, `confirm`); `get_instantly_variables`, `set_instantly_variable` (ohne Vorschau: Zuordnung im Gespräch zeigen, Ja, dann setzen); `unlink_instantly_campaign` nur auf Wunsch | anlegen `instantly_create`; verknüpfen, zuordnen, lösen `instantly_link` | – | neuer Entwurf ohne Leads und Postfächer, sendet erst nach Start in Instantly; Verknüpfen kann sofort den Firmen-Stopp in Instantly schalten | – | App, Reiter Versand. Ablauf: `outreach-launch`, Phase 2, 3b und 3c |
| 32 | fertige Mails eines Leads ansehen, gewähltes Angebot | `get_lead_mails`; `get_lead_variables` (Feld `offerChosen`) | `lead_mails`; `offer_chosen` | – | nur lesend | – | Export (`outreach-export`) |
| 33 | Ersatzwert eines Platzhalters, wenn das Feld beim Lead leer ist (etwa `{{lead.firstName}}`; `field` ist `lead.firstName` oder `custom.<key>`, nie ein bloßes `{{firstName}}`) | `get_campaign_part(part="fallbacks")`, `set_field_fallback(field, value)`; `null` oder leer entfernt | `field_fallbacks` | – | diktierter Wert direkt; gesperrt (`field_fallback_locked`), sobald Leads in Instantly sind | – | App, Reiter Sequenzen |

Nebenwege ohne Kampagnen-Copy, nur verweisen: Power-up an oder aus (`set_power_up`, kostet), Close an oder aus
(`set_close_sync`), Zahlen aus Instantly und Abgleich (`get_instantly_analytics`, `sync_instantly`, `outreach-launch`).
