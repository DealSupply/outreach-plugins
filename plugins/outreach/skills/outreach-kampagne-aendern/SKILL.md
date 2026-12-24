---
name: outreach-kampagne-aendern
description: 'Use when user says "ändere Mail 2", "Betreff ändern", "Satz in Mail 3 ändern", "Wartezeit ändern", "Anrede auf Sie", "Kampagne auf Englisch", "Kampagne umbenennen", "Recherche-Stufe ändern", "Sperrliste ändern", "Kriterien ändern", "Intro-Prompt anpassen", "Variable anlegen", "Variable löschen", "Variante ändern", "Test beenden", "Mail anhängen", "Mail löschen", "Angebot je Lead an/aus", "Angebotskarte ändern", "Leads aus der Kampagne nehmen", "Kampagne löschen", "Kampagne kopieren", "bearbeite kampagne 80", or wants to change one part of an EXISTING campaign or just look at it. Ändert eine bestehende Kampagne gezielt, ohne sie zu ersetzen: Teil lesen (get_campaign_part), Copy-Regeln nur so weit wie die Änderung, Vorschau mit alt und neu, Ja, ändern, Leads mit altem Stand nennen und nur nach Ja neu schreiben. Neue Wege nur, wenn ping.features sie nennt. Kampagnen anlegen, leere füllen, neu aufsetzen: outreach-campaign.'
---

# Kampagne gezielt ändern

> **Workspace:** Es gilt die Workspace-Regel aus dem Skill `outreach`. Die ändernden Werkzeuge hier tragen eine `campaign_id` und laufen von selbst im Workspace der Kampagne; dort nie `workspace` mitgeben. Ausnahme ist `list_campaigns`: Ohne `workspace` nennt es nur die Kampagnen des Standard-Workspace. Die Antwort nennt den Workspace: ihn vor dem Schreiben nennen.
>
> **Fehler und Wünsche:** Es gilt die Melde-Regel aus dem Skill `outreach`. Will der Nutzer etwas ändern, wofür es kein Werkzeug gibt (Tabelle `references/wuensche.md`, Spalte „ohne Werkzeug“), das sagen und anbieten, es als Wunsch zu melden.

Dieser Skill ändert eine Kampagne, die es schon gibt, Stück für Stück: eine Mail, eine Variante, eine
Einstellung, eine KI-Variable, das Angebot, die Verwaltung. Jedes Werkzeug ändert nur das Genannte, so wie
der Speichern-Knopf der App: Die anderen Mails, alle Varianten samt ihrem Stand in Instantly, die übrigen
Einstellungen und Variablen und die erzeugten Werte der Leads bleiben. Ausnahmen: Wer eine Variable löscht oder „Angebot je Lead“ ausschaltet, verliert deren Werte bei allen Leads, und „Angebot je Lead“ ändert auch Mail 1 und Mail 3. Es braucht keinen Export und kein
Blueprint, und beim Zurückschreiben geht nichts verloren.

Nicht hier: eine Kampagne anlegen, eine leere Kampagne füllen (Start-Satz aus der App), eine Kampagne
ausdrücklich neu aufsetzen oder in einen anderen Workspace kopieren. Das macht `outreach-campaign` mit dem
Vollersatz (Abschnitt „Vollersatz nur in drei Fällen“ unten).

## Die Regeln

- **Erst lesen, dann ändern.** Nie aus dem Gedächtnis, nie eine Kampagnen-ID, Mail-Nummer oder Varianten-ID
  von früher im Gespräch übernehmen, wenn dazwischen etwas geändert wurde.
- **Wann ein eigenes Ja nötig ist.** Wo das Werkzeug eine Vorschau hat, immer erst die Vorschau holen (`preview: true`). Dann:
  - **Direkt ausführen und berichten**, wenn der Nutzer den neuen Wert selbst genau genannt hat (ein Name,
    eine Wartezeit, eine Einstellung, ein Satz, den er wörtlich diktiert) und die Vorschau keine Folgen zeigt:
    kein `stale_leads` mit `rewrite_needed: true`, nichts in oder nach Instantly (`mails_in_instantly`,
    `instantly_needs_transfer`, `transfer`), kein Preis (der Code `price_changes` in `notes`; ein eigenes Feld
    dafür gibt es nicht), keine `effects`, nichts unter `also_changed`. Sein Auftrag ist dann das Ja; danach
    alt und neu nennen.
  - **Vorschau zeigen und auf das Ja warten**, wenn du den Text selbst entwirfst oder umformulierst, oder
    wenn die Vorschau eine dieser Folgen zeigt. Alt und neu nebeneinander, darunter die Folgen. Das Ja gilt
    für genau diese Vorschau; ändert sich der Text danach, gibt es eine neue Vorschau.
  - **Nie direkt, immer zeigen und auf das Ja warten:** alles, was löscht oder entfernt (Mail, Variante,
    Variable, Karte, Leads aus der Kampagne, die Kampagne selbst), und jedes Werkzeug ohne Vorschau:
    `decide_variant_test`, `add_mail_variant`, `append_campaign_mail`, `create_ai_variable`, `duplicate_campaign`,
    `set_instantly_variable`. Dort im Gespräch sagen, was der Aufruf tut, und das Ja abwarten. Ausnahme: Einen
    diktierten Ersatzwert setzt `set_field_fallback` direkt. Die Vorschau
    von `change_offer_card` zeigt nur die Karten, wie sie wären, keine Folgen für Leads mit Mails: bei
    Leads mit Mails (`state.leads_with_mails`) deshalb immer fragen.
  - Ohne `change_preview` die Folgen aus `state` ableiten (`leads_with_mails`, `mails_in_instantly`); ist
    dort etwas, gilt der zweite Fall.
- **Was nach außen wirkt, braucht ein eigenes Ja im Aufruf:** `confirm_instantly`,
  `confirm_pushed_sequence_change`, `confirm_overwrite`, `confirm_own_prompt`, `confirm_unchecked`, `confirm_cost`, `confirm_delete`, `confirm` beim
  Löschen, Verknüpfen und Übertragen. Nie vorab mitschicken, auch nicht, wenn ein Weg unter `way_out` das Argument schon nennt.
- **Kein Lauf ohne Ja.** Leads neu schreiben kostet erneut; den Preis nennt nur `quote_lead_run`.
- **Tests nie von sich aus anbieten.** Eine Variante oder einen Test nur auf ausdrücklichen Wunsch anlegen.
- **Schwerpunkte des Angebots** (`offerFocuses`) nicht ändern und keinen Ablauf darauf bauen. Will der
  Nutzer sie ändern, davon abraten und auf „Angebot je Lead“ verweisen. Den Schwerpunkt eines einzelnen
  Leads von Hand setzen bleibt möglich (`set_offer_focus`, Wegweiser im Skill `outreach`).

## Schritt 0: Server und Fähigkeiten

Einmal `ping` je Gespräch (Versions-Regel im Skill `outreach`). Daraus zwei Dinge merken:

- `version`: der Stand des Servers.
- `features` (ab MCP 4.57.0): die Wege, die der Server kennt. **Einen Weg nur anbieten, wenn sein Name in
  `features` steht und das konkrete Werkzeug in der Tool-Liste vorhanden ist. Fehlt `features` oder der Name, gilt der bisherige Ablauf** (letzte Spalte der Tabelle).

| Name in `features` | Weg | Ohne den Namen |
|---|---|---|
| `campaign_part_edit` | `get_campaign_part`, `update_campaign_mail`, `update_campaign_setting`, `update_ai_variable` mit `title`/`description` | stehen die Werkzeuge in der Tool-Liste (ab MCP 4.27.0), dieselben Wege ohne Vorschau; sonst Vollersatz oder App |
| `change_preview` | `preview: true` an den ändernden Werkzeugen | die Folgen selbst aus dem Stand vorhersagen und das als eigene Einschätzung sagen |
| `stale_leads` | Block `stale_leads` in der Antwort | `leads_with_mails` und `leads_sent` aus dem Stand nennen |
| `way_out` | Ablehnungen nennen ihre Wege | den Fehlertext lesen |
| `edit_lock` | Sperre beim Schreiben (`campaign_is_writing`) | gilt trotzdem ab MCP 4.53.0, siehe „Sperre beim Schreiben“ |
| `campaign_manage` | `create_ai_variable`, `delete_ai_variable`, `move_ai_variable`, `remove_leads_from_campaign`, `delete_campaign`, `duplicate_campaign` | Vollersatz bzw. App |
| `lead_mails` | `get_lead_mails`: fertige Mails eines Leads als „Nachher je Lead“ | kein Nachher je Lead |
| `variant_edit` | `update_mail_variant`, `add_mail_variant`, `delete_mail_variant`, `decide_variant_test` | Vollersatz mit `variants`, sobald Instantly Varianten hält nur App |
| `sequence_edit` | `append_campaign_mail`, `delete_campaign_mail`, `get_campaign_part(part="sequence")` | Vollersatz |
| `instantly_status` | `get_instantly_status` | App, Reiter Versand |
| `instantly_link` | `link_instantly_campaign` (Vorschau, Ja, `confirm`), `get_instantly_variables`, `set_instantly_variable` (ohne Vorschau: die Zuordnung im Gespräch zeigen, Ja, dann setzen) | App, Reiter Versand (`outreach-launch`) |
| `instantly_transfer` | `transfer_mails_to_instantly`, `push_leads_to_instantly` | App, Reiter Versand, „Änderungen übertragen“ |
| `instantly_create` | `create_instantly_campaign` | App, Reiter Versand |
| `offer_per_lead_edit` | `update_campaign_offer`, `change_offer_card` | ohne Leads mit Mails bestätigter Vollersatz mit Station, sonst App (Angebots-Blatt) |
| `offer_suggestions` | `suggest_offer_cards` (ab MCP 4.72.0) | Karten von Hand nur mit `offer_per_lead_edit` und `change_offer_card`, sonst in der App |
| `offer_chosen` | `get_lead_variables` nennt je Lead das gewählte Angebot (Feld `offerChosen`, ab MCP 4.72.0) | kein gewähltes Angebot je Lead |
| `field_fallbacks` | Ersatzwerte der Lead-Felder in den Mails lesen (`get_campaign_part` Teil `fallbacks`: `fields_in_mails`, `locked`) und setzen (`set_field_fallback`, ab MCP 4.74.0). `field` ist `lead.firstName`, `custom.<key>` oder der Platzhalter selbst (`{{lead.firstName}}`); ein bloßes `{{firstName}}` lehnt der Server mit `validation_failed` ab. Groß- und Kleinschreibung zählt: `lead.firstname` speichert ohne Fehler ein eigenes Feld, der Vorname bleibt ohne Ersatz; deshalb `field` der Antwort prüfen. Gilt sofort, auch für schon freigegebene Mails. Stehen nur die Mails in Instantly, danach `instantly_outdated` lesen und bei `true` die Mails neu übertragen. Fest, sobald Leads in Instantly sind (`field_fallback_locked`) | in der App, Reiter Sequenzen, Feld-Ersatzwerte |
| `lead_value_edit` | einen KI-Wert eines Leads von Hand korrigieren (`correct_lead_value`, ab MCP 4.74.0) | nicht in diesem Skill: `outreach-verify` |
| `approval_reset` | mehrere Leads auf einmal freigeben oder ablehnen (`lead_ids`), Freigabe zurücknehmen (`reset_lead_approval`) | nicht in diesem Skill: `outreach-verify` |
| `offer_block_review` | Abweichung im Angebotsabsatz bestätigen oder zurücksetzen (`review_offer_block`) | nicht in diesem Skill: `outreach-verify` |
| `address_check` | Versandadressen prüfen (`quote_address_check`, `start_address_check`) | nicht in diesem Skill: `outreach-launch` |
| `research_redo` | Leads im Lauf neu recherchieren (`redo_research`) | nicht in diesem Skill: `outreach-pipeline` |
| `lead_delete` | Leads endgültig löschen (`delete_leads`) | nicht in diesem Skill: Wegweiser im Skill `outreach` |
| `instantly_workspace` | Zahlen aller Kampagnen des Instantly-Kontos, auch ohne DealSupply (`get_instantly_workspace_analytics`, ab MCP 4.94.0) | nicht in diesem Skill: `outreach-instantly` |

Fehlt `get_campaign_part` in der Tool-Liste (Server vor MCP 4.27.0), geht keine gezielte Änderung: Vollersatz
in `outreach-campaign` oder die App.

## Ablauf

1. **Wunsch einordnen.** In `references/wuensche.md` die Zeile suchen: Werkzeug, Fähigkeit, Copy-Regeln, was
   der Nutzer vorher wissen muss, und was danach kommt. Nur nachfragen, wenn unklar ist, welche Kampagne,
   Mail, Variante oder Variable gemeint ist. Nennt der Nutzer nur den Namen der Kampagne, einmal
   `list_campaigns` für die ID.
2. **Lesen.** `get_campaign_part(campaign_id, part)` mit genau dem betroffenen Teil: `mail` (mit `mail`,
   1 = erste Mail), `sequence` (alle Mails mit Variantenzahl, mit `sequence_edit`), `variables`, `settings`,
   `offer` oder nur `state`. Die Antwort belegt, dass es die Kampagne gibt (sonst `campaign_not_found`), und
   trägt immer `state`:
   - `setup_state: open`: Nicht gezielt ändern. Den Pfad bei Bedarf über `list_campaigns` zuordnen. Bei `setup_path: assistant` zur Weiche in `outreach-campaign` mit derselben ID und dort bei fehlender Verfügbarkeit in die App. Nur ein bestätigter leerer Entwurf mit `setup_path: ai` gehört zu „Genannte leere Kampagne füllen“. Unklaren Pfad zuerst klären, niemals still überschreiben. Neue Angebotsvorschläge (`suggest_offer_cards`, mit `offer_suggestions`) gibt es nur hier, solange die Einrichtung im Assistenten offen ist, nach der Freigabe nicht mehr.
   - `writing_mails`: Bei `true` wird gerade geschrieben (`leads_being_written` nennt die Zahl). Mails, Varianten-Texte,
     Variablen, das Angebot sowie Land und Form der Mail sind dann gesperrt. Ein `active_run` ohne die Stufe `email` sperrt nichts („Sperre beim Schreiben“).
   - `mails_in_instantly`, `instantly_outdated`: Die Mails stehen in Instantly, bzw. Instantly hält schon jetzt
     einen älteren Text („Instantly“ unten).
   - `leads_with_mails`, `leads_sent`: Leads, die schon Mails haben, davon als Datei exportiert oder nach Instantly übertragen. 0 ist keine Entwarnung: Dateien ohne `mark_exported` zählen nicht mit.
3. **Copy-Regeln, nur so weit wie die Änderung** (Abschnitt unten). Nur der geänderte Text wird geprüft, die
   übrige Sequenz nicht, und nichts wird ungefragt mitgeändert.
4. **Vorschau.** Mit `change_preview` denselben Aufruf mit `preview: true` nur bei Werkzeugen mit diesem Parameter, bei Bestätigungswerkzeugen zunächst ohne `confirm`. Andernfalls die Änderung im Gespräch zeigen und auf Ja warten, kein Probeaufruf. Die Vorschau schreibt nichts und antwortet wie das Speichern: `previous`,
   `changed`, `also_changed`, `notes`, `stale_leads`, `state`, bei manchen `effects`. Eine gelungene
   Vorschau ist keine Zusage: Bei `update_campaign_setting`, `update_campaign_offer` und `change_offer_card` kommen
   manche Ablehnungen erst beim Speichern (etwa die Schreibsperre bei Land und Form, `confirm_mail_form_instantly`, `confirm_own_prompt`).
5. **Alt und neu nebeneinander zeigen**, je Feld eine Zeile mit „vorher“ und „nachher“. Bei einem Mailtext
   nur die geänderten Sätze gegenüberstellen und den ganzen neuen Text auf Wunsch. Darunter in wenigen Sätzen,
   was die Änderung auslöst, aus der Vorschau, nicht aus dem Gedächtnis: was mitgezogen wird (`also_changed`,
   etwa unveränderte Test-Kopien), `notes`, wie viele Leads den alten Stand behalten (`stale_leads`), ob
   Instantly den alten Text weiter sendet, und den Workspace. Ohne `change_preview` die Folgen aus `state`
   ableiten und als eigene Einschätzung kennzeichnen.
6. **Bestätigen lassen**, nach der Regel „Wann ein eigenes Ja nötig ist“ oben: Ein diktierter Wert ohne
   Folgen in der Vorschau geht direkt (Schritt 7, danach berichten); sonst gilt das Ja für genau diese
   Vorschau.
7. **Ändern**, ein Aufruf je Teil, nur die übergebenen Felder. Bei Werkzeugen mit Bestätigung mit `confirm`
   und den IDs aus der Vorschau (`mail_id`, `variant_id`).
8. **Antwort weitersagen:** `changed` (`false` heißt, der Wert stand schon so), `also_changed`, `notes` (je
   Eintrag `code` und `message`), bei Schaltern `transfer`. Die Werkzeuge schreiben nichts für Leads neu und
   schicken keinen Text an Instantly.
9. **Nachher zeigen**, wenn es hilft: den Teil noch einmal lesen; mit `lead_mails` die fertigen Mails eines
   Beispiel-Leads mit `get_lead_mails(campaign_id, lead_id, mail?)`. Der feste Text ist dort schon neu, die
   KI-Werte des Leads noch die alten, bis er neu geschrieben ist.
10. **Leads mit altem Stand** nennen und nur nach Ja neu schreiben lassen (Abschnitt unten).

## Copy-Regeln: nur so weit wie die Änderung

Ab MCP 4.45.0 kommen die Regeln aus der App (`get_copy_rules`, immer mit `campaign_id`: dann gelten Sprache,
Anrede und die festen Sätze der Kampagne). Fehlt `get_copy_rules` (ältere Server, keine Verbindung), fehlen
die Regeln: das dem Nutzer sagen und keinen Text nach einer alten Fassung schreiben (`outreach-copy`); Änderungen
ohne Text (Wartezeit, Name, Schalter) gehen trotzdem.

**Klein ist eine Stelle: ein Betreff, ein Satz, ein Absatz oder die Anweisung einer Variable**
(so steht es auch in `get_copy_rules`). Für Kleines nur den passenden Teil samt
Prüfliste lesen; den Skill `outreach-copy` nicht laden.

| Änderung | `parts` |
|---|---|
| Betreff einer Mail oder Variante | `["subject"]` |
| Satz oder Absatz in Mail 1 | `["mail_1", "formal"]`: `mail_1` trägt Aufbau, Angebot und Schlussfrage, aber weder Wortgrenze noch Formales. Die Wortgrenze von Mail 1 steht in `["sequence"]`; sie dazulesen, wenn die Änderung die Mail länger macht |
| Satz oder Absatz in Mail 2, 3 oder 4 | `["mail_2"]`, `["mail_3"]`, `["mail_4"]`, aber nur bei einer Sequenz mit genau vier Mails: Die Teile hängen an der Nummer (Erinnerung, neuer Winkel, Abschied). Hat die Sequenz mehr oder weniger Mails, `["mails"]`; ein `mail_5` gibt es nicht |
| Anweisung von `intro` (auch `intro_b` …) | `["intro"]` |
| Anweisung von `hallo` | `["salutation"]` |
| Anweisung von `routing` | `["routing"]`; trägt die Kampagne die Fassung der App, nur die Fassung zur Anrede tauschen (`outreach-copy` → `../outreach-copy/references/routing-baustein.md`) |
| eigene Anweisung „Angebot je Lead“ | `["mail_1"]` |
| Anweisung von `firma` oder einer anderen Variable | kein eigener Teil: die Regeln für `firma` in `outreach-campaign`, Phase 2; sonst `["mails"]` |

**Alles andere ist neu schreiben:** eine ganze Mail, mehrere Absätze, eine angehängte Mail, eine neue
Variable oder Variante mit eigenem Text, Anrede oder Sprache umstellen. Dann die ganzen Regeln in zwei
Aufrufen (`["intro"]` und `["mails"]`) und den Skill `outreach-copy` laden. Ohne Text (Wartezeit, Name,
Recherche-Stufe, Schalter, Löschen, Verschieben) braucht es keine Regeln.

**Was der Kunde nie behaupten will:** Trägt `get_copy_rules` mit `campaign_id` den Schlüssel `claim_guardrails_rule` (ab MCP 4.120.0, nur mit Eintrag in der Kampagne),
gelten diese Verbote auch für feste Mails und Varianten: vor `update_campaign_mail`, `append_campaign_mail` und `add_mail_variant` dagegen prüfen.

Schlägst du selbst einen Text vor, muss er die Regeln bestehen, bevor du ihn zeigst. **Ein ausdrücklicher
Wunsch des Nutzers geht vor:** Verlangt er etwas, das die Prüfliste nicht vorsieht, die Folge in einem Satz
nennen und dann ausführen, nicht ablehnen und nicht umdeuten. Beispiel: Ab Mail 2 sind Betreffs leer; will
er für Mail 2 einen eigenen, sagen, dass Mail 2 dann nicht mehr im Thread von Mail 1 läuft, sondern als neue
Mail ankommt, und den Betreff setzen. Nur was der Server ablehnt (etwa ein leerer Betreff an Mail 1), geht
auch auf Wunsch nicht: dann den Grund nennen.

## Sperre beim Schreiben (`campaign_is_writing`)

Gilt ohne Bedingung, auch wenn `features` fehlt: Server ab MCP 4.53.0 sperren schon. Solange die Kampagne
Mails schreibt (ein Lead in einem Mail-Job oder ein aktiver Lauf mit der Stufe `email`), **lehnt der Server
die Änderung ab und ändert nichts**. Das ist eine Ablehnung, kein Hinweis.

- Gesperrt: Mails (Text, Betreff, Wartezeit), Mail anhängen oder löschen, Texte von Varianten, Varianten
  anlegen oder löschen, Prompt, Name, Rolle und Winkel einer Variable, Variablen anlegen, löschen, verschieben,
  „Angebot je Lead“ und seine Karten, Land und Form der Mail samt `accept` (ab MCP 4.100.0), der Vollersatz.
- Frei: alle übrigen Einstellungen (jeder Lead liest sie einmal zu Beginn; `campaign_is_running` in `notes` sagt, dass
  begonnene Leads mit dem alten Stand fertig werden), Titel und Beschreibung einer Variable, Schalter einer
  Variante, Test beenden und Gewinner, Ersatzwerte der Lead-Felder.

So damit umgehen:

1. Dem Nutzer sagen, was los ist: „Die Kampagne schreibt gerade Mails (N Leads in Arbeit). Damit keine halben
   Mails entstehen, nimmt DealSupply die Änderung erst danach an. Es wurde nichts geändert.“
2. Die Wege aus `way_out` anbieten, in dieser Reihenfolge:
   - **Warten:** später `get_campaign_part(part="state")` lesen; steht `writing_mails` auf `false`, denselben
     Aufruf unverändert wiederholen. Nicht in einer Schleife abfragen, sondern anbieten, später nachzusehen.
   - **Lauf stoppen und ändern:** `list_lead_runs(campaign_id, active_only=true)` nennt die schreibenden Läufe.
     `cancel_lead_run` **nur nach ausdrücklichem Ja des Nutzers** zu genau diesem Lauf, nie von sich aus. Leads
     in Arbeit werden noch fertig und kosten noch; danach `writing_mails` abwarten und die Änderung wiederholen. Was der Lauf
     nicht mehr schreibt, braucht später einen neuen Lauf mit eigenem Angebot.
   - **Schreiben ohne Lauf** (einzelne Mails, `list_lead_runs` findet nichts): Der Nutzer stoppt es in der App,
     Reiter Sequenzen, „Lauf stoppen und ändern“.
3. Auf Servern vor MCP 4.53.0 gibt es keine Sperre: Leads in Arbeit werden dort mit einer Mischung aus altem und
   neuem Stand fertig. Das vor dem Ändern sagen und anbieten, das Ende des Laufs abzuwarten.

## Ablehnungen mit Weg (`way_out`)

Jede Ablehnung beginnt mit `<code>: <Meldung>`. Mit `way_out` nennt sie dazu ihre Wege, als
`structuredContent` und als zweiter Textblock `{"way_out": [...]}`: entweder ein Werkzeug mit Argumenten oder
eine Stelle der App (`campaigns` Kampagnenliste, `campaign.sequences` Reiter Sequenzen, `campaign.sending` Reiter Versand,
`campaign.settings` Reiter Einstellungen, `campaign.offer` Angebot, `campaign.setup` Einrichtung,
`workspace.billing` Abrechnung, `workspace.members` Mitglieder, `account.mcp` Verbindungen der KI,
`account.integrations` Integrationen), jeweils mit einem Satz.

- Nur Wege anbieten, deren Werkzeug in deiner Tool-Liste steht; sonst die Stelle der App.
- Ein Weg mit einer Bestätigung (`confirm_overwrite`, `confirm_own_prompt`, `confirm_instantly` …) ist ein
  Angebot an den Nutzer, kein Freibrief: erst fragen, dann aufrufen.
- Nach einer Ablehnung nie denselben Aufruf unverändert wiederholen, außer der Weg sagt genau das (Sperre).

## Leads mit altem Stand und Neuschreiben

Nach einer Änderung an Betreff oder Text, an einem Prompt, an einer Einstellung, die Mails prägt, oder am
Angebot zählt `stale_leads` die Leads, die schon Mails haben (`null`: keine):

- `leads`, `sent`, `by_status` (`pending_review`, `approved`, `rejected`).
- `rewrite_needed: false`: Nur der gemeinsame feste Text wechselte. Nicht versendete Leads bekommen ihn mit dem
  nächsten Export oder der nächsten Übertragung, ihre KI-Werte bleiben. Kein Lauf nötig; das so sagen. Auch
  freigegebene Leads bekommen den neuen Text, ohne neue Prüfung: Die Zahl aus `by_status.approved` als Obergrenze nennen:
  Darin stecken auch schon versendete Leads (`sent`).
- `rewrite_needed: true`: Die KI-Werte dieser Leads tragen den alten Stand (neuer Prompt, neue Einstellung,
  neuer Platzhalter, Angebot umgeschaltet). `rewritten_by_run` sagt, wie viele ein Lauf neu schreiben würde,
  `rewrite_covers`, wie viele ein Aufruf nimmt (höchstens 2.000 je Lauf), `rewrite` den Aufruf von
  `quote_lead_run` dafür.
  **Freigegebene Leads bleiben dabei freigegeben** und gehen mit dem alten KI-Text hinaus: mit dem nächsten Export, bei
  automatischer Übertragung (`auto_push_enabled`) nach der nächsten Freigabe von selbst. Das vor der Änderung sagen. Wer das
  nicht will, nimmt vorher ihre Freigabe zurück oder schaltet die automatische Übertragung aus.

Dem Nutzer die Zahlen nennen und fragen: „N Leads haben Mails nach dem alten Stand. Sollen sie neu geschrieben
werden? Das kostet erneut; den Preis hole ich vorher.“ Nur nach einem Ja weiter mit `outreach-pipeline`
(Angebot, Ja, Start), mit den Argumenten aus `rewrite` (Stufe `email`, `regenerate_emails=true`):

- Freigegebene Leads nimmt der Lauf nicht; ihre Freigabe muss vorher weg, und das nur nach einem eigenen Ja: mit
  `approval_reset` `reset_lead_approval(campaign_id, lead_ids)`, sonst `reject_lead_variables` einzeln mit
  `lead_id` (mit `lead_ids` überspringt es freigegebene). Leads in Instantly schreibt der Lauf nicht neu, und
  beides holt dort niemanden zurück. **Vorher die Leads heraussuchen, die schon als Datei exportiert sind:**
  `list_leads(campaign_id, filter={"v":1,"where":[{"field":"campaign.csv_exported_at","op":"is_set"}]}, limit=200)`. Ab MCP 4.127.0 bleibt ihr Vermerk
  „exportiert“ stehen, `scope="approved_new"` lässt sie also auch mit neuer Mail aus, und die neue Fassung steht nur in `scope="approved"`. Auf älteren Servern gelten sie
  danach wieder als neu. Mit `approved` (und dort auch mit `approved_new`) bekommen sie womöglich eine zweite erste Mail. Sie nur einschließen, wenn der Nutzer sicher ist, dass sie noch keine Mail haben.
- **Die neuen Mails brauchen eine neue Freigabe, und die kann Versand auslösen:** Ist die automatische Übertragung
  an (`auto_push_enabled` in `get_instantly_status`), gehen freigegebene Leads kurz darauf von selbst nach Instantly,
  samt allen, die schon warten. Das vor der Freigabe sagen (`outreach-verify`).
- Nennt das Angebot `without_research` (ab MCP 4.54.0), haben Leads der Auswahl keine Recherche: die Wahl des
  Angebots zeigen (`research_first` oder `write_anyway`) und mit `without_research` an `start_lead_run` geben,
  bei `research_first` mit `research_first.quote_hash`, bei `write_anyway` mit `without_research_leads`
  (Ablauf in `outreach-pipeline`).
- Ohne `stale_leads` (ältere Server) `leads_with_mails` und `leads_sent` aus dem Stand nennen und genauso fragen.

Sagt der Nutzer nein, bleibt es dabei: Neue Leads schreibt jeder spätere Lauf mit dem neuen Stand.

## Instantly

Vor jedem Schritt mit Versandwirkung die Startprüfung in `outreach-launch` für die aktuelle Auswahl und Fassung anwenden. Eine Zustimmung zu einer lokalen Änderung ist kein Ja zur Übertragung. Kein Testversand. Vorhandene externe Empfänger berücksichtigen. Die Vorschau ist kein Speichern.

- **Text geht nie von selbst nach Instantly.** Stehen die Mails dort (`mails_in_instantly`), sendet Instantly
  den alten Text, bis die Mails übertragen sind (`instantly_needs_transfer` in `notes`). Mit
  `instantly_transfer`: `transfer_mails_to_instantly(campaign_id)` ohne `confirm` ist die Vorschau; zeigen, Ja
  abwarten, mit `confirm=true` wiederholen. Ab dann gilt der Text auch für Leads, die schon in der
  Instantly-Kampagne sind. **Ist eine Mail dazugekommen,** eigens fragen: Wer sie bekommt, steht unter „Mails anhängen und löschen“ (ab MCP 4.123.0 nur Leads, deren Mailfolge noch läuft). **Nutzen die Mails eine neue Variable,** gilt der Text sofort, die Werte für Leads in Instantly folgen erst nach und nach, für fertige gar nicht:
  die Instantly-Kampagne vorher vom Nutzer pausieren lassen. Immer erst die Mails übertragen, dann die Leads. Mails, die dort jemand geändert hat, ersetzt erst `confirm=true, confirm_overwrite=true` nach einer
  zweiten Vorschau und einem eigenen Ja. Ohne die Fähigkeit: App, Reiter Versand, „Änderungen übertragen“.
- **Schalter gehen sofort nach Instantly:** Eine Variante an- oder abschalten (`update_mail_variant` mit
  `active`) und einen Test beenden (`decide_variant_test`, `end`) ändern bei Mails in Instantly sofort, was
  gesendet wird. Mit hinaus gehen alle Schalter der Kampagne, die Instantly noch nicht hat, auch die anderer Mails. Ohne `confirm_instantly=true` ist die Antwort eine Vorschau. Sie nennt nur die Schalter dieser Mail: vorher `active` der anderen Mails lesen und dem Nutzer sagen, was noch mitgeht; erst nach dem Ja zu genau diesen
  Schaltern mit `confirm_instantly=true` wiederholen. `transfer` sagt, ob Instantly sie übernommen hat; auch wenn nicht, bleibt der Schalter hier gespeichert.
  Bei `pushed: false` sendet Instantly weiter wie vorher, das deutlich sagen. `needs_transfer` kommt immer, wenn eine Mail angehängt oder
  gelöscht und noch nicht übertragen ist: Dann wirkt der Schalter erst nach der Übertragung der Mails. Kommt neuer Text im selben
  Aufruf mit, wird ohne `confirm_instantly` auch er nicht gespeichert.
- **Mail löschen** bei Mails in Instantly: Die Zahlen dort hängen an der Position, danach stünden die Zahlen
  der gelöschten Mail an der nächsten. Das eigens fragen und erst dann `confirm_pushed_sequence_change=true`.
  Dazusagen: Instantly sendet die gelöschte Mail weiter, bis die Mails neu übertragen sind. War es die einzige Mail, geht
  keine Übertragung mehr (`no_sequence`): Dann muss der Nutzer die Kampagne in Instantly pausieren.
- **Nie über den Tunnel:** Leads und Mails einer Instantly-Kampagne, die mit einer DealSupply-Kampagne
  verknüpft ist, nie mit `prepare_external_write` schreiben. Ab MCP 4.70.0 lehnt der Server das mit
  `use_campaign_tool` ab und nennt das Werkzeug: `transfer_mails_to_instantly` für die Mails,
  `push_leads_to_instantly` für die Leads (mit `instantly_transfer`: ohne `confirm` Vorschau mit `token`, nach
  dem Ja `confirm=true` mit diesem `token`; ungeprüfte Adressen nur nach eigenem Ja mit `confirm_unchecked`).
- **Neue Instantly-Kampagne** aus dieser Kampagne: mit `instantly_create` `create_instantly_campaign`
  (Vorschau, Ja, `confirm=true`). Sie entsteht als Entwurf ohne Leads und sendet nichts, bis der Nutzer in
  Instantly Postfächer zuordnet und sie aktiviert. Verknüpfen und Leads übertragen: `outreach-launch`.

## Teilabläufe

### Eine Mail (`update_campaign_mail`)

`mail` ist die Nummer in der Sequenz. `body` ist immer der vollständige neue Text der Variante A, nie ein
Ausschnitt. Mail 1 braucht einen Betreff und hat keine Wartezeit; ab Mail 2 darf der Betreff leer sein, die
Mail läuft dann im Thread. Wartezeit höchstens 60 Tage oder 1440 Stunden, `delay_unit` ohne Angabe wie
gespeichert und allein nicht umgerechnet (aus 3 Tagen werden 3 Stunden), also immer beide Werte schicken; Betreff höchstens 255, Text höchstens 20.000 Zeichen. Eine unveränderte Test-Kopie (Variante B …)
folgt der Änderung (`also_changed`): eine Intro-Kopie nur, solange der neue Text den Intro-Platzhalter noch enthält; eine Kopie im Betreff-Test übernimmt den Text und behält ihren Betreff. Umgeschriebene Varianten bleiben. Hat die Mail Varianten, startet ein neuer
Betreff oder Text ihren Test neu, und in Mail 1 kann der Typ einer Variante entfallen; die Antwort nennt beides nicht, also vorher sagen. `previous` nennt die Mail vor der
Änderung. Hinweise in `notes`: `instantly_needs_transfer`, `leads_get_new_text` (nicht versendete Leads
bekommen den neuen festen Text mit dem nächsten Export), `new_placeholder_without_values` (der Text nutzt eine
Variable, für die Leads mit Mails noch keinen Wert haben). Platzhalter nur `{{ai.<name>}}`, `{{lead.<feld>}}`,
`{{custom.<schlüssel>}}` und `{{accountSignature}}`.

### Mails anhängen und löschen (`sequence_edit`)

- `append_campaign_mail(campaign_id, body, subject?, delay_days?, delay_unit?)` hängt eine Mail ans Ende
  (Wartezeit Standard 1 Tag, mit `delay_unit=hours` allein 1 Stunde; höchstens 25 Mails). Neu schreiben: ganze Regeln. Der Abschied ist immer die
  letzte Mail: Eine Mail dahinter ändert, was er bedeutet; dann vorschlagen, die neue Mail vor den Abschied zu
  holen (Text des Abschieds in die neue letzte Mail, den alten Abschied umschreiben). Eine Dringlichkeits-Mail
  nur mit einem echten Grund des Nutzers. Ohne Vorschau: den Entwurf zeigen, Ja, dann anhängen.
  **Stehen Leads schon in Instantly, das vor dem Anhängen sagen und vor der Übertragung noch einmal:** Die neue Mail gilt
  nach der Übertragung für alle Leads der Instantly-Kampagne, deren Mailfolge noch läuft. Wer schon alle Mails hatte, bleibt ab MCP 4.123.0 fertig und bekommt sie nicht.
  Auf älteren Servern aktiviert Instantly laut seiner Doku auch fertige Leads wieder, auch lange nach der letzten Mail, außer nach einer Antwort
  oder mit Interesse. Ob Abgemeldete und Bounces dort ausgenommen sind, ist nicht belegt: dazusagen.
  Die Zahl nennt `leads_in_instantly` in der Vorschau von `transfer_mails_to_instantly`; wie viele davon fertig sind, steht dort nicht. Wer hier gesperrt, aber noch in der Instantly-Kampagne ist, bekommt die Mail auch: vorher dort entfernen lassen. Soll die Mail nur neue Leads erreichen, eine eigene Kampagne vorschlagen (`duplicate_campaign`).
- `delete_campaign_mail(campaign_id, mail)` ohne `confirm` ist die Vorschau: Varianten, die mitgehen, Mails,
  die aufrücken, ein Betreff, der weitergegeben wird, Variablen, die nur diese Mail nutzte
  (`orphaned_variables`). Nach dem Ja mit `confirm=true` und `mail_id` aus der Vorschau; `mail_moved` heißt, die
  Nummer meint inzwischen eine andere Mail: neue Vorschau. Für mehrere Löschungen je eine neue Vorschau.
  Verwaiste Variablen bleiben; löschen nur auf Wunsch.
- Mails umstellen gibt es nicht als Werkzeug: Vollersatz (die Zahlen in Instantly hängen danach an der
  falschen Mail) oder App.

### Varianten und Tests (`variant_edit`)

Erst `get_campaign_part(part="mail")` lesen: je Variante `id`, `letter`, `active`, `in_instantly`, `kind`
(`own`, `intro_test`, `subject_test`), `type`, und `test` (Stand des A/B-Tests).

- **Text oder Betreff einer Variante:** `update_mail_variant(campaign_id, mail, variant, variant_id, subject?,
  body?, preview?)`; für B bis Z immer `variant_id`, weil Buchstaben nachrücken. Jede Änderung startet den Test
  der Mail neu; ein neuer Betreff oder ein entfernter `{{ai.angebot_ausfuehrung}}` kann den Typ einer Variante
  von Mail 1 entfernen (`variant_type_lost`). Das vorher sagen. Eine geänderte Test-Kopie wird `own` und folgt
  A nicht mehr.
- **Schalten:** `update_mail_variant(…, active)`. Jede Mail behält eine aktive Variante (`last_active_variant`).
  Bei Mails in Instantly `confirm_instantly` (oben).
- **Variante anlegen** nur auf ausdrücklichen Wunsch: `add_mail_variant(campaign_id, mail, kind, subject?,
  body?)`, `kind` `own` (eigener Text), `copy` (A wörtlich, dann ändern; folgt späteren Änderungen an A nicht) oder `intro_test` (nur Mail 1, legt
  `intro_b` … mit dem Prompt von `intro` an). Die Variante ist sofort an, und der Test der Mail beginnt neu. Bei
  `intro_test` senden Leads mit fertigen Mails den Text von A, bis sie neu geschrieben sind (kostet). Vorher
  `part="variables"` lesen: Gibt es zum nächsten Buchstaben schon eine Variable aus einem früheren Test, überschreibt
  der Aufruf ihren Prompt ohne Rückfrage, und Leads mit altem Wert senden den alten Text. Nutzt keine Mail sie mehr, sie
  vorher löschen, nach Ja; nutzt sie noch eine Variante, keinen `intro_test` anlegen. Einen Betreff-Test baut das Werkzeug nicht; eine eigene Variante
  mit anderem Betreff geht. Jede Variante braucht genug Mails, bevor ein Unterschied etwas heißt: Das Ziel je Variante
  nennt `test.target` (bei zwei Varianten rund 2.550 Mails je Variante). Vorher gibt es kein Urteil und keinen Gewinner zum Festhalten; das vor dem Anlegen sagen. Mails in Instantly bekommen sie erst mit der nächsten
  Übertragung.
- **Variante löschen:** `delete_mail_variant(campaign_id, mail, variant)` ohne `confirm` ist die Vorschau
  (`moves_up`, `winner_variant_after`, `orphaned_variables`); nach dem Ja `confirm=true` mit `variant_id`. Hält
  Instantly die Variante, lehnt der Server mit `variants_locked` ab: dann nur abschalten.
- **Test beenden oder Gewinner:** `decide_variant_test(campaign_id, mail, action)`: `end` lässt genau eine
  Variante an (`variant`, Standard A), `record_winner` hält nur den Gewinner fest (nur Varianten aus
  `test.winner_choices`), `clear_winner` nimmt ihn zurück. Beenden und Gewinner sind zwei Schritte wie in der
  App: erst festhalten, dann beenden; nach dem Beenden lehnt der Server den Gewinner ab (`winner_not_eligible`). Beim
  Beenden immer `variant` mitgeben, sonst bleibt A an, auch wenn eine andere gewonnen hat. Festhalten allein schaltet
  nichts ab. Sind die Mails nicht in Instantly, speichert `end` sofort, ohne Vorschau. Zahlen frisch aus Instantly: `get_instantly_analytics(campaign_id, part="variants")` mit `instantly_status`.

### Einstellungen (`update_campaign_setting`)

Je Aufruf genau eine Einstellung, `preview` wie oben.

| `setting` | `value` | Beachten |
|---|---|---|
| `name` | 3 bis 255 Zeichen | |
| `language` | `de` oder `en` | Feste Texte, Prompts und geschriebene Mails behalten ihre Sprache (`fixed_texts_keep_language`): Ablauf „Anrede oder Sprache umstellen“ |
| `country` | ISO-Code (`DE`, `AT`, `CH`, `LI` …) oder `null` (ab MCP 4.100.0) | Land der Empfänger: Ablauf „Land umstellen“. Regeln hat die App nur für deutsche Mails an DE, AT, CH und LI. Ohne ein solches Land schreibt die KI wie bisher (Grußformel „Viele Grüße“, auch bei Sie). Ersetzt `swiss_spelling`: Das lehnt der Server mit `setting_replaced` ab, stattdessen `country` = `CH` |
| `greeting_word`, `greeting_comma`, `after_greeting`, `closing_du`, `closing_sie` | Text bis 60 Zeichen in einer Zeile, `true`/`false`, `lower`/`upper`, Text, Text; `null` folgt wieder dem Land (ab MCP 4.100.0) | Eigene Form der Kampagne über dem Land, nur auf Wunsch der Person. Das Grußwort ist eine Anweisung an die KI und erreicht nur neu geschriebene Mails. Komma weg, groß weiter und die eigene Grußformel setzt die App beim Versand, auch in schon geschriebenen Mails; ein Komma zurück und klein weiter erreichen nur neu geschriebene |
| `mail_form_proposal` | `accept` oder `decline`, dazu `proposal_hash` (ab MCP 4.100.0) | Übernimmt oder verwirft den Vorschlag aus einem Begrüßungs-Prompt in einem Aufruf (Abschnitt „KI-Variablen“). `mail_form_no_proposal`: Der Vorschlag hat sich geändert oder ist weg, Teil `settings` neu lesen |
| `salutation` | `du` oder `sie`, nur deutsche Kampagnen | Feste Texte und Prompts mit eigener Anrede behalten sie (`fixed_texts_keep_salutation`): Ablauf „Anrede oder Sprache umstellen“. Ohne gespeicherte Anrede steht im Teil `settings` `du`, auch wenn die Mails Sie schreiben; die wirksame nennt `get_copy_rules` mit `campaign_id` |
| `research_tier` | `basis`, `smart`, `deep` oder `null` (wie im Konto) | Ändert den Preis (`price_changes`), den neuen zeigt `quote_lead_run`. `research_tier_locked`: Werkzeuge oder Agent legen die Stufe fest; `deep` gibt es im Test nicht: Der Server lehnt mit `research_tier_unavailable` ab oder speichert es ohne Hinweis, und die Recherche läuft bis zum Ende des Tests als Smart. Gilt für neue Recherchen, bestehende bleiben |
| `research_instruction` | Text bis 20.000 Zeichen; leer oder `null` entfernt ihn | Das ist der Recherche-Auftrag. Die Sperrliste steht gleichlautend im `intro`-Prompt: beide ändern. Der Aufruf stellt die Werkzeuge der Recherche auf den Standard des Agenten, wie der Reiter Einstellungen; das vorher sagen. Dadurch kann auch die Recherche-Stufe und mit ihr der Preis wechseln: danach `quote_lead_run` |
| `recipients_per_company` | `1` oder `2` | Person 2 braucht das E-Mail-Power-up und kann je Lead eine weitere Adresse kosten. Bei verknüpfter Instantly-Kampagne schaltet `2` dort sofort den Firmen-Stopp ein, für alle Leads darin und ohne eigene Rückfrage (`also_changed`): vorher sagen und Ja abwarten. Dazu sagen: Person 2 geht danach von selbst nach Instantly, ohne eigene Prüfung und auch bei ausgeschalteter Automatik, frühestens einen Tag nach der ersten Mail an Person 1. `1` schaltet den Firmen-Stopp nicht wieder aus, hält aber zweite Personen zurück, die noch nicht übergeben sind |
| `qualification.target_customer_profile`, `.offer_summary`, `.fit_criteria`, `.disqualifiers`, `.additional_prompt`, `.taxonomy_instructions` | Text; `''` leert, `null` lehnt der Server ab | Stellt eigene Werkzeuge der Qualifizierung auf den Standard des Agenten. Bestehende Urteile bleiben nach den alten Kriterien. Zahl der Urteile nennen (`count_leads(place="campaign", campaign_id, view_id="all", facets=["campaign.qualification"])`); neu urteilen (`requalify_not_qualified`) kostet und läuft nur nach Angebot und Ja (`outreach-pipeline`). Es nimmt nur Leads mit dem Urteil „nicht passend“ ohne fertige Mail neu auf: Wer schon als passend gilt, bleibt es auch bei strengeren Kriterien und bekommt weiter Recherche und Mails |

Ton der Mails (`emailTone`), Zusatzanweisung der Mails, Seitenbudget und Ziele der Recherche und Agenten haben
kein Werkzeug: Vollersatz (`outreach-campaign`) oder App.

**Form der Mail lesen (ab MCP 4.100.0).** `get_campaign_part(part="settings")` nennt `country` und `mail_form`:
die eigenen Felder (`greeting_word`, `greeting_comma`, `after_greeting`, `closing_du`, `closing_sie`; `null`
folgt dem Land), `resolved` (die Form, die gilt: `greeting_word`, `greeting_comma`, `after_greeting`,
`ss_instead_of_sharp_s`, `closing` mit `du` und `sie`, `sign_off`, `country_has_rules`, `own_form`), `base` (die
Form des Landes ohne eigene Felder), `proposal` (ein offener Vorschlag mit `variable`, `sentence`,
`greeting_word`, `greeting_comma`, `after_greeting`, `hash`, sonst `null`) und `leads_in_instantly`. Die Zeile
„Viele Grüße“ über `{{accountSignature}}` in den Mails ist die Grußformel der App. Die App ersetzt sie beim
Versand durch die Grußformel der Form. Eine selbst geschriebene Zeile (etwa „Beste Grüße aus Bern“) lässt sie stehen, und ohne Land mit Regeln und ohne eigene Grußformel ersetzt sie nichts. Sie nicht von Hand ans Land anpassen.

Ändert ein Aufruf die Form (`country`, eigene Felder, `mail_form_proposal`) und sind Leads schon in Instantly,
lehnt der Server mit `confirm_mail_form_instantly` ab: Die Werte dieser Leads in Instantly bleiben, wie sie sind,
die Vorlage wechselt mit der nächsten Übertragung, ihre Mails können beide Formen mischen. Das der Person sagen und erst nach ihrem Ja denselben Aufruf mit `confirm_instantly: true` wiederholen.

### Anrede oder Sprache umstellen

Bei `writing_mails=true` oder aktiver Verarbeitung nicht beginnen. Warten und danach den Stand neu lesen. Ohne sichere Zuordnung keine Teiländerung. Diese Regel geht der Abkürzung für einen einzelnen Einstellungswert vor.

Meist mehr als ein Aufruf. Die Einstellung sagt den Agents, wie sie schreiben sollen; was fest dasteht,
bleibt. Der Hinweis `fixed_texts_keep_salutation` bzw. `fixed_texts_keep_language` kommt bei jeder Änderung
pauschal und ist kein Befund.

1. **Vorher lesen:** `part="variables"` und jede Mail (`part="mail"`, 1 bis `mail_count`). Alle Stellen sammeln,
   die die alte Anrede oder Sprache festschreiben: feste Sätze (auch Betreff und Grußformel) und jeden Prompt,
   der sie vorgibt, oft auch `hallo` und `intro` („immer du“, Beispielsätze), dazu Varianten.
2. **Nichts gefunden?** Dann ist es ein Aufruf: `update_campaign_setting` mit dem genannten Wert. Zeigt die
   Vorschau keine Folgen, ohne Liste und ohne zweites Ja (der Auftrag ist das Ja, Regel „Wann ein eigenes Ja
   nötig ist“); sonst die Folgen nennen und das Ja abwarten. Danach sagen, dass Mails und Prompts schon
   passten.
3. **Vorprüfung und Liste:** Mit `change_preview` alle betroffenen Teile einzeln mit `preview=true` vorprüfen, `stale_leads`, `way_out` und Schreibsperren beachten. Ohne Vorschau den geplanten Unterschied lokal zeigen. Vor der Zustimmung zusammen zeigen: welche Mails, Varianten und Prompts betroffen sind, und dass ohne
   sie du und Sie (bzw. zwei Sprachen) in einer Mail stehen. Ganze Regeln lesen. Ein Ja für das Ganze, oder er
   wählt aus.
4. **Umstellen:** Vor jeder Teiländerung auf Schreibsperre und veränderten Stand prüfen. Erst auf Zustimmung die betroffenen Mails, Varianten und Prompts ändern, die Einstellung zuletzt. Die Folge ist nicht atomar: bei Teilfehler sofort stoppen, erneut lesen und den bereits gespeicherten Stand benennen. In einem Prompt nur Anrede bzw.
   Sprache ändern, den Rest wörtlich lassen. `routing`: die Fassung der App zur neuen Anrede bzw. Sprache
   (`outreach-copy` → `../outreach-copy/references/routing-baustein.md`); ein eigener Routing-Prompt wird nur angepasst.
5. **Danach noch einmal lesen** und bestätigen, dass keine Stelle übrig ist. Dann Leads mit altem Stand.

### Land umstellen

Ab MCP 4.100.0. Ein Aufruf mit Vorbereitung. Gesperrt, solange die Kampagne Mails schreibt (`campaign_is_writing`).

1. **Vorher lesen:** `part="settings"` (`country`, `mail_form`) und `part="variables"`. Im `hallo`-Prompt die Sätze
   suchen, die Komma, ss oder ß oder ein Grußwort festschreiben (etwa „Die Zeile endet immer mit einem Komma.“).
   Sie stehen gegen die Form des neuen Landes.
2. **Sagen, was wirkt:** Komma weg, groß weiter, ss und die Grußformel von Land oder eigener Form gelten beim
   Versand, auch für schon geschriebene Mails. Ein Komma zurück, klein weiter und ein anderes Grußwort erreichen
   nur Mails, die danach geschrieben werden; ohne Land bleibt die Grußformel, wie sie in der Mail steht. Eigene
   Felder der Kampagne bleiben und gehen dem Land vor. Mit `leads_in_instantly` über 0: Die Werte dieser Leads
   in Instantly bleiben, die Vorlage wechselt mit der nächsten Übertragung, ihre Mails können beide Formen mischen.
3. **Umstellen:** `update_campaign_setting(campaign_id, setting="country", value=<Code oder null>)`, mit
   `change_preview` zuerst mit `preview: true`. Bei `confirm_mail_form_instantly` fragen und nach dem Ja mit
   `confirm_instantly: true` wiederholen.
4. **Prompt anbieten:** Die Sätze aus Schritt 1 als Änderung des `hallo`-Prompts anbieten (`update_ai_variable`),
   nur nach Ja. Den Rest des Prompts wörtlich lassen.
5. **Danach lesen:** `part="settings"` und `mail_form.resolved` zeigen. Einen offenen `mail_form.proposal` wie
   unter „KI-Variablen“ behandeln.

### KI-Variablen

- **Prompt, Titel, Beschreibung:** `update_ai_variable(campaign_id, name, prompt?, title?, description?,
  preview?)`. Der Prompt (10 bis 10.000 Zeichen) ersetzt den alten ganz; ein neuer `intro`-Prompt geht an jede
  Intro-Variante, die noch den alten trägt (`also_changed`). Er startet den Test jeder Mail mit Varianten neu, die die Variable nutzt; die Antwort sagt das nicht, also vorher sagen. Titel (höchstens 80) und Beschreibung (höchstens
  200) erreichen keinen Prompt und sind nicht gesperrt. Server vor MCP 4.27.0 ändern nur den Prompt.
- **Vorschlag zur Form** (`mail_form_proposal`, ab MCP 4.100.0): Verlangt ein Begrüßungs-Prompt eine andere
  Form (Grußwort, Komma, groß oder klein weiter), ändert der Prompt allein die Form nicht. Die Antwort von
  `update_ai_variable` trägt dann `mail_form_proposal` mit `variable`, `sentence`, `message`, `hash` und
  `take_over`. Der Person den Wunsch zeigen (`sentence`, `message`) und fragen, ob die Kampagne diese Form
  bekommt. Dann genau ein Aufruf: `update_campaign_setting(campaign_id, setting="mail_form_proposal",
  value=<"accept" oder "decline">, proposal_hash=<hash>)`. Nicht in einzelne Felder zerlegen. Bei
  `confirm_mail_form_instantly` eigens fragen, dann mit `confirm_instantly: true` wiederholen. Bei
  `mail_form_no_proposal` Teil `settings` neu lesen und zum neuen `mail_form.proposal` neu fragen.
- **Anlegen** (`campaign_manage`): `create_ai_variable(campaign_id, name, prompt, title?, description?)`, ans
  Ende der Reihenfolge, höchstens 25 je Kampagne. Name: 2 bis 50 Buchstaben ohne Umlaute, Ziffern und Unterstriche.
  `intro`, `intro_b` …, `intro_chance`, `betreff_b` … und `routing` haben eine feste Rolle: für eine gewöhnliche Variable einen anderen Namen nehmen. Neu schreiben: ganze Regeln. Die Variable wirkt erst, wenn
  `{{ai.<name>}}` in einer Mail steht (`update_campaign_mail`); Leads mit Mails haben noch keinen Wert, freigegebene können bis dahin mit einer Lücke hinausgehen. Deshalb erst die Mails übertragen, dann die Leads.
- **Löschen:** `delete_ai_variable(campaign_id, name)` ohne `confirm` ist die Vorschau; `ai_variable_in_use`:
  erst den Platzhalter aus den genannten Mails nehmen, auch aus abgeschalteten Varianten. Die Werte der Leads gehen
  mit und kommen nicht zurück. Ist `instantly_outdated` `true`, vor dem Löschen die Mails übertragen, sonst fehlt dem alten Text in Instantly der Wert.
- **Verschieben:** `move_ai_variable(campaign_id, name, position, preview?)`. Die Reihenfolge geht in den Prompt
  der KI, deshalb gesperrt beim Schreiben.
- **Umbenennen** gibt es nicht: neue Variable anlegen, Platzhalter in den Mails tauschen, alte löschen, nach
  einem Ja für alle drei Schritte. Rolle, Winkel und `offerRole` ändert nur der Vollersatz.

### „Angebot je Lead“ (`offer_per_lead_edit`)

Nur mit `offer_per_lead_edit`, verfügbarem Werkzeug und ausdrücklichem Wunsch. Sonst den Rückfall aus Schritt 0 verwenden. Erst `get_campaign_part(campaign_id, part="offer")` lesen: `offer_per_lead` mit
`available`, `on`, `cards`, `instruction`, `instruction_own`, `unavailable_reason`.

- **Nicht verfügbar:** `unavailable_reason` `offer_focuses` (die Kampagne nutzt Schwerpunkte), `form` (die Form
  des Einstiegs kennt kein Angebot je Lead). Ist `offer_per_lead` leer, ist die Kampagne nicht mit dem
  Assistenten eingerichtet (ohne Station, etwa Standard-Kampagnen aus dem Plugin) oder dort fehlt noch der Türöffner (dann im Assistenten der App ergänzen). Das dem Nutzer so sagen. Ohne Station geht es sonst nur über den Vollersatz mit vollständigen Antworten der Station, solange noch kein Lead Mails hat (`../outreach-copy/references/fuer-erfahrene.md`).
- **An oder aus:** `update_campaign_offer(campaign_id, offer_per_lead, preview=true)`. Die Vorschau nennt nur
  einen Teil (`effects`, `stale_leads`). Mit gehen Mail 1, Mail 3 und ihre Varianten, soweit dort noch die Sätze der App
  stehen, die Variablen `offer_text`, `angebot_ausfuehrung`, `offer_cta` und die Werte der Leads. **Ausschalten
  löscht diese Variablen samt den je Lead geschriebenen Texten,** wieder Anschalten holt sie nicht zurück:
  vorher sagen und eigens fragen. Karten und eigene Anweisung bleiben gespeichert. **Anschalten** macht ohne gespeicherte
  Karten die Vorschläge zu Karten und überschreibt einen eigenen Prompt von `angebot_ausfuehrung` ohne Rückfrage:
  ihn vorher mit `part="variables"` lesen und dem Nutzer zeigen. Nach dem Umschalten Mail 1 und Mail 3 lesen: Ein von Hand geänderter Satz bleibt stehen, dann fehlt in Mail 1 `{{ai.offer_text}}`, `{{ai.angebot_ausfuehrung}}` oder `{{ai.offer_cta}}`, und das Angebot je Lead wirkt nicht, obwohl der Aufruf gelungen ist.
  Schalter und Anweisung nie im selben Aufruf.
- **Eigene Anweisung:** `offer_prompt` (Regeln `["mail_1"]`); zurück zur Anweisung, die die Karten bauen:
  `use_built_instruction=true`. Das verwirft eine eigene Anweisung ohne weitere Rückfrage des Servers, auch eine
  direkt in der Variable bearbeitete: vorher den Nutzer fragen. Auch `offer_prompt` ersetzt
  die alte Anweisung ohne Rückfrage. Würde eine geänderte Karte eine von Hand
  geschriebene Anweisung ersetzen, lehnt der Server mit `confirm_own_prompt` ab: dem Nutzer sagen, dass seine Anweisung durch
  die gebaute ersetzt wird, und erst nach seinem Ja mit `confirm_own_prompt=true` wiederholen.
- **Karten:** `change_offer_card(campaign_id, action, card?, …, preview?)`, `action` `add`, `change` oder
  `remove`. Karte 1 ist das Haupt-Angebot (`noun`, `detail`), immer der Rückfall, nicht löschbar. Karten 2 bis 4
  sind höchstens drei weitere Angebote, je `phrase` (mit Artikel), `feature` (`booking`, `website_reviews`,
  `contact_form`, `project_pages`, `career_page`, `gallery`, `sales_roles`), `has` (die Website hat das Merkmal
  oder nicht), optional `noun`, `detail`, `note`. `add` braucht `phrase`, `feature` und `has`. Nur übergebene Felder ändern sich. Immer nur ein Aufruf zur Zeit, sonst geht eine Änderung verloren. Ist `cards` `null`, beginnt der erste Aufruf bei leeren Karten, und das Anschalten übernimmt danach keine Vorschläge mehr: gewünschte einzeln mit `add` anlegen. Inhalt der Karten nach
  `outreach-copy` → `../outreach-copy/references/fuer-erfahrene.md`, Teil 2. Karten lassen sich auch bei ausgeschaltetem Angebot
  je Lead ändern. `cards_full`: erst eine Karte entfernen, nach Ja.
- **Neue Vorschläge der Recherche** (`offer_suggestions`, ab MCP 4.72.0): `suggest_offer_cards(campaign_id)`
  kostet Credits. Der erste Aufruf (ohne `confirm_cost`) läuft nicht, sondern antwortet `status: "quote"` mit
  `cost.credits_estimate` und den bisherigen Vorschlägen. Das ist eine Schätzung: Gebucht wird der Verbrauch,
  höchstens das Dreifache davon. Beides nennen und erst nach dem Ja mit
  `confirm_cost=true` wiederholen. Jeder bestätigte Aufruf kostet neu: Nach einem Abbruch erst `part="offer"` lesen,
  ob die Vorschläge schon da sind. Ist `credits_estimate` `null`, zahlt der Workspace die KI mit dem eigenen
  Schlüssel, die Einrichtung ist schon bezahlt oder es gibt noch keine Schätzung: dann sagen, dass der Preis vorab nicht feststeht bzw. über den
  eigenen KI-Schlüssel läuft, nie eine Zahl erfinden, und trotzdem das Ja abwarten. Die Recherche schlägt den
  ganzen Einstiegs-Schritt neu vor (die Formen und die weiteren Angebote), nicht nur eine Karte. Die neuen
  Angebote stehen danach unter `offer_per_lead.suggestions` (die alten unter `previous_suggestions`);
  gespeicherte Karten und selbst geschriebene Antworten bleiben. Antworten der Einrichtung, die leer sind oder noch
  dem alten Vorschlag entsprechen, übernehmen den neuen, auch unveränderte Schwerpunkte können wechseln; der Name der Kampagne wechselt nur, solange sie noch ihren Platzhalter-Namen trägt. Die neuen Vorschläge können leer sein, die alten sind
  trotzdem weg: das vor dem Ja sagen. Die Vorschläge zeigen, der Nutzer wählt aus, und
  jeden gewählten Vorschlag nach seinem Ja einzeln mit `change_offer_card` übernehmen (Vorschau wie oben). Geht
  nur, solange die Einrichtung offen ist; danach lehnt der Server mit `setup_released` ab, dann Karten von
  Hand.
- **Welches Angebot ein Lead bekam** (`offer_chosen`, ab MCP 4.72.0): `get_lead_variables` nennt an der Zeile
  von `angebot_ausfuehrung` `offerChosen` (`{number, name}`). Hilft beim Prüfen nach einer Änderung der Karten.
- Danach: Leads mit altem Stand. Mails in Instantly behalten den alten Text bis zur Übertragung.
  Nach dem Ausschalten die Mails gleich übertragen: Bis dahin fehlt den Angebots-Platzhaltern in Instantly die Quelle, und neu
  übertragene Leads bleiben zurück oder bekommen eine Mail mit Lücke, bei automatischer Übertragung ohne weitere Frage.

### Verwaltung (`campaign_manage`)

- **Leads aus der Kampagne nehmen:** `remove_leads_from_campaign(campaign_id, lead_ids)` ohne `confirm` ist die
  Vorschau (wie viele in der Kampagne, wie viele schon in Instantly). Nur die Zugehörigkeit geht; Leads in der
  Instantly-Kampagne bleiben dort und bekommen weiter Mails, bis der Nutzer sie in Instantly entfernt. Mails und
  Urteil bleiben gespeichert und gelten wieder, wenn der Lead später zurück in die Kampagne kommt. Seine Freigabe geht ab MCP 4.127.0 dann zurück in die Prüfung,
  solange er nicht in Instantly ist. Auf älteren Servern gilt sie wieder, und der Lead kann ohne neue Prüfung nach Instantly gehen, bei automatischer Übertragung von selbst.
- **Kampagne löschen:** `delete_campaign(campaign_id)` ohne `confirm_delete` ist die Vorschau. Nicht umkehrbar, laufende Läufe enden;
  die verknüpfte Instantly-Kampagne sendet weiter, bis der Nutzer sie dort stoppt. Das zuerst erledigen und danach `sync_instantly` laufen lassen: Antworten und Abmeldungen einer zweiten Person kommen nach dem Löschen nicht mehr an. `delete_leads=true` nur auf
  ausdrücklichen Wunsch; es löscht nur Leads, die nichts anderes hält.
  Mit der Kampagne verschwindet auch der Vermerk, wer schon als Datei exportiert wurde: Diese Leads gelten danach als nie
  angeschrieben. Wer schon Mails bekommen hat, vorher mit `mark_leads_contacted` als kontaktiert markieren (`outreach-launch`, Phase 6).
- **Kampagne kopieren** im selben Workspace: `duplicate_campaign(campaign_id, include_leads?)`, wie in der App:
  Einstellungen, Station, Mails mit Varianten (ohne Gewinner und ohne Stand in Instantly), Variablen. Die Kopie
  heißt „… (Kopie)“ (umbenennen mit `update_campaign_setting`), Power-ups folgen den Standards des Workspace, auch kostenpflichtige: danach `list_power_ups` lesen und es sagen. Jeder Aufruf legt eine weitere Kopie an. Mit
  `include_leads` kommen alle Leads ohne Urteile und Mails mit, auch schon kontaktierte und gesperrte; die lässt ein Lauf aus. Alle anderen qualifiziert und schreibt ein Lauf dort neu, auch
  im Original abgelehnte und unpassende, und das kostet. **Der Vermerk „exportiert“ kommt nicht mit:** Wer aus einer Datei schon angeschrieben ist, bekäme eine zweite erste Mail. Diese Leads vorher mit `mark_leads_contacted` markieren. In einen anderen Workspace oder mit Umbau:
  `outreach-campaign` (Export, `create_campaign`).

## Vollersatz nur in drei Fällen

Der Vollersatz (`export_campaign_blueprint` → `edit_campaign`, Ablauf in `outreach-campaign`) ist nur noch der
Weg, wenn der Nutzer

1. eine leere Kampagne füllen lässt (Start-Satz aus der App),
2. eine Kampagne ausdrücklich neu aufsetzen will („richte die Kampagne neu ein für …“),
3. eine Kampagne kopiert, die nicht `duplicate_campaign` nimmt (anderer Workspace, mit Umbau).

Dazu als Rückfall, nicht als Wahl: wenn der Server den gezielten Weg nicht kennt (Fähigkeit fehlt) oder der
Wunsch kein Werkzeug hat (Spalte „ohne Werkzeug“ in `references/wuensche.md`). Dann sagen, dass die Kampagne
dafür als Ganzes ersetzt wird, oder den Weg in der App nennen. Mehrere kleine Änderungen sind kein Grund für
einen Vollersatz.

## Fehler

| Code | Handlung |
|---|---|
| `campaign_is_writing` | Sperre beim Schreiben (oben) |
| `campaign_not_found` | ID prüfen (`list_campaigns`); vielleicht ein anderer Workspace oder ein anderes Konto |
| `mail_not_found`, `mail_moved` | `get_campaign_part(part="sequence")` lesen; bei `mail_moved` neue Vorschau |
| `variant_not_found`, `variant_moved` | die Mail neu lesen und die Variante mit Buchstabe und `id` von jetzt ansprechen |
| `ai_variable_not_found` | die Meldung nennt die vorhandenen Namen |
| `ai_variable_in_use` | erst den Platzhalter aus den genannten Mails nehmen |
| `last_active_variant` | erst eine andere Variante einschalten |
| `variants_locked` | Instantly hält die Variante: abschalten statt löschen |
| `winner_not_eligible` | Test hat sein Ziel nicht erreicht, ist schon beendet oder ein Gewinner steht fest: Teil `mail` lesen (`test`) |
| `usage_limit_exceeded` | kein aktiver Plan oder beim Kopieren das Kampagnen-Limit erreicht: `purchase.blocker` erklären, wie bei `credits_exhausted` |
| `agent_unavailable` | der Standard-Agent des Kontos ist nicht nutzbar: in der App auf der Seite Agents prüfen |
| `create_failed` | bei `create_ai_variable`: Name vergeben oder schon 25 Variablen; bei `add_mail_variant` etwa leerer Betreff in Mail 1 |
| `lead_mutation_busy` | beim Herausnehmen von Leads oder Löschen der Kampagne mit Leads läuft gerade eine andere Änderung an den Leads (etwa ein Import): nichts geändert, kurz warten, einmal wiederholen |
| `variants_full`, `sequence_full`, `ai_variables_full`, `cards_full` | Grenze erreicht; erst etwas löschen, nach Ja |
| `confirm_instantly`, `confirm_pushed_sequence_change`, `confirm_own_prompt` | eigene Rückfrage an den Nutzer, erst nach Ja wiederholen |
| `confirm_mail_form_instantly` | Die Werte der Leads schon in Instantly bleiben, die Vorlage wechselt mit der nächsten Übertragung, ihre Mails können beide Formen mischen. Die Person fragen, nach dem Ja denselben Aufruf mit `confirm_instantly: true` wiederholen |
| `setting_replaced` | Die Einstellung gibt es nicht mehr. `swiss_spelling` heißt jetzt `country` = `CH` (Ablauf „Land umstellen“) |
| `mail_form_no_proposal` | Der Vorschlag hat sich geändert oder ist weg: Teil `settings` neu lesen, zum neuen Vorschlag neu fragen |
| `offer_per_lead_unavailable` | `unavailable_reason` nennen |
| `research_tier_locked`, `research_tier_unavailable` | dem Nutzer sagen, nicht wiederholen |
| `use_campaign_tool` | das genannte Werkzeug nehmen statt des Tunnels |
| `setup_open` | die Einrichtung ist offen: in der App fertig einrichten oder `release_campaign` nach Ja |
| `setup_released`, `released` | neue Vorschläge gibt es nur in der Einrichtung; Karten von Hand (`change_offer_card`) |
| `invalid_answers` | im Assistenten fehlen Firma, Angebot oder Zielgruppe; dort ergänzen lassen |
| `credits_exhausted`, `credit_wallet_blocked` | nichts lief. Trägt die Ablehnung `purchase` (ab `purchase_hint`): sagen, was fehlt, und nach der Regel im Skill `outreach` den Link nennen oder den `blocker` erklären; sonst `get_credit_balance` lesen. Nicht wiederholen, bevor der Nutzer sich meldet |
| `validation_failed`, `update_failed` | Meldung lesen, Wert korrigieren |
| `workspace_read_only` | nur lesen; ändern kann ein Mitglied oder Admin |
| `internal_error` | erst neu lesen, ob die Änderung schon da ist (Anhängen, Anlegen und Kopieren entstehen sonst doppelt), dann einmal wiederholen, danach Melde-Regel |

## Verwandt

- `outreach-campaign`: anlegen, leere Kampagne füllen, neu aufsetzen, Vollersatz, Setup-Check, Freigabe
- `outreach-copy`: Angebot, Bau des Blueprints und welcher Teil der Copy-Regeln der App wann, wenn neu geschrieben wird
- `outreach-pipeline`: Leads neu schreiben (Angebot, Ja, Start)
- `outreach-launch`: Instantly verknüpfen, Leads übertragen, Auswertung
