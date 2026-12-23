---
name: outreach-autopilot
description: Use when user says "Autopilot", "Autopilot einrichten", "Autopilot einschalten", "Autopilot pausieren", "Kampagne von allein auffüllen", "automatisch Leads nachkaufen", "Nachschub automatisch", "Agent 24/7", "was hat der Autopilot gemacht", "Autopilot wartet", "Vorschlag des Autopiloten", "Testlauf des Autopiloten", or wants a campaign to keep itself supplied with new leads. Richtet den Autopiloten einer Kampagne ein (set_up_autopilot, suggest_autopilot_search_order), zeigt mit dem Testlauf, was er bringt (start_autopilot_trial), schaltet ihn (switch_autopilot), liest Zustand, Lagebild, Verbrauch und Eingang (get_autopilot) und beantwortet seine Vorschläge (answer_autopilot_proposal).
---

# Autopilot: die Kampagne füllt sich von allein nach

> **Workspace:** Es gilt die Workspace-Regel aus dem Skill `outreach`. Alle Werkzeuge dieses Skills nehmen eine `campaign_id` und laufen von selbst im Workspace der Kampagne.
>
> **Fehler und Wünsche:** Es gilt die Melde-Regel aus dem Skill `outreach`: Nach einem Fehler, den du nicht selbst lösen kannst, fragen, ob du ihn an DealSupply melden sollst, und erst nach einem Ja `report_feedback` mit `attach_last_failure=true` aufrufen. Einen Wunsch, den DealSupply nicht kann, als Wunsch melden anbieten.

Der Autopilot gehört zu genau einer Kampagne. Eingeschaltet schaut er mehrmals am Tag nach, wie lange der Vorrat an fertigen Leads beim heutigen Sendetempo noch reicht. Reicht er nicht, sucht er neue Firmen oder Personen, übergibt sie der Kampagne und lässt Qualifizierung, Recherche und Mails laufen, alles innerhalb eines Tagesbudgets. Er verlässt nie von allein sein maximales Gebiet und ändert nie von allein seine Filter: Braucht er mehr, wartet er und macht einen Vorschlag.

| Teil | Werkzeug | Kosten |
|---|---|---|
| Lesen | `get_autopilot` | nichts |
| Einrichten | `set_up_autopilot` | das Speichern nichts; bei eingeschaltetem Autopiloten kauft er danach nach dem neuen Stand |
| Suchauftrag vorschlagen lassen | `suggest_autopilot_search_order` | nichts oder ein Bruchteil eines Credits (`cost_credits`) |
| Testlauf | `start_autopilot_trial` | Credits, höchstens `trial.max_credits`, üblich oft weniger (`trial.usual_credits`) |
| Schalten | `switch_autopilot` | das Schalten nichts; eingeschaltet gibt er bis zum Tagesbudget aus |
| Vorschlag beantworten | `answer_autopilot_proposal` | nichts; ein angenommener Vorschlag lässt ihn weiterkaufen |

## Die drei Regeln

1. **Einschalten nur auf ausdrückliches Wort.** `switch_autopilot(action="enable")` und `"resume"` geben dem Autopiloten die Erlaubnis, jeden Sendetag von allein Credits auszugeben. Vorher Suchauftrag, maximales Gebiet, Tagesbudget, Art der Freigabe und Hinweise aus `warnings` kurz zusammenfassen und auf das Ja zu genau diesem Stand warten. Ein Ja von früher im Gespräch gilt nicht für einen geänderten Stand. Dasselbe Ja braucht bei `working` und `waiting` jede Änderung, die mehr ausgibt oder mehr verschickt: höheres Tagesbudget, größeres Gebiet, weitere Branchen oder Filter, `direct`. Er kauft danach von allein weiter.
2. **Kein Testlauf ohne Zustimmung zum Höchstbetrag.** Die Beträge aus `trial` nennen (Schritt 4), dann auf das Ja warten.
3. **Zahlen nur aus den Antworten.** Preise, Leads je Tag und Budgets nie schätzen. `get_autopilot` liefert sie unter `budget`, `situation` und `trial`.

Pausieren und Abschalten brauchen keine Rückfrage, wenn der Nutzer es verlangt: Sie stoppen Ausgaben.

**Während der Einrichtung (`setup`) gibt es nichts abzuschalten.** Dort kauft und verschickt er nichts von allein, `disable` antwortet `autopilot_state_changed`. Wird dabei die Instantly-Verknüpfung gelöst, bleibt die Einrichtung mit allen Eingaben stehen und nennt `no_instantly_link`: neu verknüpfen und weitermachen.

## Voraussetzungen

1. **Gibt es den Autopiloten hier?** Entscheidend ist die Tool-Liste, nicht die Version: Nur wenn `get_autopilot` darin steht, weitermachen. Sonst gilt der nächste Abschnitt.
2. Die Kampagne braucht eine fertige Einrichtung mit Sequenz und eine Verknüpfung mit Instantly. Ohne Instantly gibt es den Autopiloten nicht. Fehlt etwas, nennt `get_autopilot` es unter `readiness.blockers`.
3. `get_credit_balance`: `available` merken. Bei `account.subscription_required` zuerst einen Plan wählen lassen.

### Ohne Autopilot-Werkzeuge

Steht `get_autopilot` nicht in der Tool-Liste, oder antwortet ein Aufruf mit `Tool not found`, kein Autopilot-Werkzeug aufrufen und keinen Fehler melden. `ping` sagt, was der Grund ist:

- `version` unter 4.113.0: Dieser Server kennt den Autopiloten noch nicht.
- `version` ab 4.113.0: Der Autopilot ist für dieses Konto noch nicht freigeschaltet.

Dem Nutzer das in einem Satz sagen, ohne einen Termin zu versprechen, und den Weg von Hand anbieten: neue Leads suchen (`outreach-leads-finden` oder `outreach-personensuche`), dann ein Lauf (`outreach-pipeline`). Jeder Schritt braucht dort seine eigene Zustimmung. Den Autopiloten nie nachbauen, also keine eigene Schleife und keinen Zeitplan aus Suchen und Läufen.

Felder, die der Server nicht liefert, nicht erraten und nicht als 0 lesen: `trial.few_results` gibt es ab MCP 4.114.0, `trial.reach` ab 4.115.0, `trial.usual_credits` ab 4.116.0.

## Ablauf: einrichten

### 1. Stand lesen

`get_autopilot(campaign_id)`. `search_order.revision` und `guardrails.revision` merken, sie gehören in jede Änderung (Schritt 3). Bei `autopilot: null` gibt es noch keinen (`readiness.blockers` nennt dann `autopilot_missing` und dahinter, was der Kampagne selbst noch fehlt). Sonst steht unter `autopilot.state`, wo er ist:

| `state` | Bedeutung |
|---|---|
| `setup` | angelegt, noch nicht eingeschaltet |
| `working` | eingeschaltet, arbeitet |
| `waiting` | eingeschaltet, wartet auf etwas (`waiting_reason`) |
| `paused` | vom Nutzer angehalten |
| `off` | abgeschaltet, Einstellungen bleiben. `stop_reason` sagt, warum: `by_user` von Hand, `instantly_unlinked` die Verknüpfung der Kampagne wurde gelöst, `instantly_disconnected` das Instantly-Konto wurde getrennt. Bei den letzten beiden erst neu verknüpfen, dann auf das Wort des Nutzers wieder einschalten |

### 2. Suchauftrag klären

Fragen, wen der Autopilot suchen soll: **Firmen** (Google Maps, `search_kind="maps"`) oder **Personen** (`search_kind="people"`).

Den Auftrag nicht raten. Zwei Wege:

- **Vorschlag der App:** `suggest_autopilot_search_order(campaign_id, kind)`. Vorher sagen, dass er einen Bruchteil eines Credits kosten kann und der genaue Betrag erst danach feststeht, und auf ein Ja warten. Die App liest Angebot, Zielgruppe, Region und die Leads, die die Kampagne schon als passend beurteilt hat. `source` sagt, woher der Vorschlag kommt:
  - `linked_search`: übernommen aus der Suche, aus der die Leads der Kampagne stammen, kostenlos (nur Firmen).
  - `ai`: von der KI, kostet einen Bruchteil eines Credits (`cost_credits`).
  - `insufficient`: Die Kampagne sagt zu wenig. `missing` nennt, was fehlt (`audience`, `region`, `offer`). Den Nutzer danach fragen.
  - `unavailable`: gerade kein Vorschlag möglich, dann den Auftrag mit dem Nutzer von Hand klären.
  
  Für Firmen kommen `categories` (gesetzt), `further_categories` (könnten auch passen, als Angebot an den Nutzer), `start_areas`, `max_areas`, `filters`, `unresolved_trades` (hat der Katalog nicht) und `note` (Begründung). Für Personen kommen `people_filter`, `people_labels` und `unresolved`. Der Vorschlag speichert nichts.
- **Von Hand:** Branchen über `search_prospect_categories`, Gebiete über `search_prospect_areas`, Werte der Personenfilter über `search_people_filter_values` (Skills `outreach-leads-finden` und `outreach-personensuche`).

Dem Nutzer den Auftrag zeigen und sein Ja abwarten, dann speichern.

### 3. Speichern

`set_up_autopilot(campaign_id, …)` legt den Autopiloten an, falls es keinen gibt, und speichert, was du übergibst. Alles Weggelassene bleibt, wie es gespeichert ist. Ein Aufruf darf also einen einzelnen Teil setzen. Ausnahme: Das erste Speichern der Grenzen braucht `daily_budget_credits` und bei Firmen `max_areas` im selben Aufruf, sonst kommt `validation_failed`.

**Nichts überschreiben.** Listen ersetzen die gespeicherte Liste. Gibt es den Autopiloten schon, deshalb bei jeder Änderung den gelesenen Stand mitschicken: `search_order_revision` für den Suchauftrag, `limits_revision` für Gebiet, Tagesbudget und Freigabe. Hat inzwischen jemand in der App etwas geändert oder einen Vorschlag angenommen, lehnt der Server ab, statt die Änderung zu überschreiben:

- `autopilot_search_order_changed`, `autopilot_settings_changed`: `get_autopilot` lesen, dem Nutzer den neuen Stand zeigen und seine Änderung darauf aufsetzen. Nie einfach ohne Revision wiederholen.
- `search_order_saved: …`: Der Suchauftrag ist gespeichert, die Grenzen sind es nicht. Nur die Grenzen noch einmal senden, nachdem der genannte Grund behoben ist.
- `autopilot_not_ready` mit `prospect_unavailable`: Ohne Leads finden wird kein Autopilot angelegt.

**Firmen:**

```
set_up_autopilot(
  campaign_id=…,
  search_kind="maps",
  category_keys=["gcid:electrician"],
  start_areas=[{"area_key": "de:city:saarland:saarbruecken", "radius_km": 10}],
  exclude_chains=true,
  max_areas=[{"area_key": "de:state:saarland"}],
  daily_budget_credits=30,
  approval_mode="manual",
  start_send_rate_per_day=20
)
```

- `start_areas`: wo die Suche beginnt. Von dort geht der Autopilot Schritt für Schritt weiter.
- `max_areas`: das größte Gebiet, in dem er je suchen darf. Pflicht bei Firmen.
- `min_rating`, `min_reviews`: optional, `0` löscht den Wert wieder.
- Listen (`category_keys`, `start_areas`, `max_areas`) hängen nichts an: immer die ganze gewünschte Liste senden.

**Personen:**

```
set_up_autopilot(
  campaign_id=…,
  search_kind="people",
  people_filters={"lists": {"job_titles": {"include": ["Geschäftsführer"]}}},
  daily_budget_credits=30,
  approval_mode="manual"
)
```

- `people_filters` hat die Form von `create_people_search`. Mindestens ein Filter ist Pflicht.
- Personen haben kein Gebiet, `max_areas` entfällt.
- Personen kommen ohne E-Mail-Adresse. Die Kampagne braucht dafür das E-Mail-Power-up, sonst nennt `readiness.blockers` `email_finder_off` (`set_power_up`, Skill `outreach-campaign`).

**Grenzen:**

| Parameter | Bedeutung |
|---|---|
| `daily_budget_credits` | so viel darf er an einem Tag für Suche, Recherche und Mails zusammen ausgeben. Mit eigenem KI-Schlüssel (`own_ai_key`) zählen Suche und bezahlte Power-ups; die KI rechnet der Anbieter des Nutzers ab. Nicht als Garantie auf den Credit genau ausgeben: Ein Durchgang über Mitternacht zählt ganz zum Starttag, und die Wahl des nächsten Gebiets kommt mit Bruchteilen eines Credits dazu |
| `approval_mode` | `manual`: Der Nutzer gibt jede Mail frei. `direct`: Der Autopilot gibt die Mails seiner Leads frei und überträgt sie an Instantly, auch wenn die automatische Übertragung der Kampagne aus ist |
| `start_send_rate_per_day` | neue Leads, die Instantly am Tag anschreibt, als Startwert, bis der Autopilot das echte Tempo gemessen hat |
| `refill_below_workdays` | nachfüllen, sobald der Vorrat unter so viele Sendetage fällt (Standard 3) |
| `target_workdays` | auffüllen bis auf so viele Sendetage (Standard 7), muss über `refill_below_workdays` liegen |
| `backlog_limit` | bei `manual`: nichts mehr kaufen, sobald so viele Mails auf Freigabe warten (Standard 150) |

**Das Tagesbudget begründen.** Bei einer neuen Kampagne ist das Sendetempo unbekannt und `budget.full_supply` deshalb leer. Dann in dieser Reihenfolge: Gebiet, Startwert `start_send_rate_per_day` und ein mit dem Nutzer vereinbartes vorläufiges Budget zusammen speichern (in der Einrichtung kauft das nichts), danach `get_autopilot` lesen und das Budget mit ihm festlegen. `budget.full_supply` nennt, was den Versand voll versorgt (`daily_credits`, `leads_per_day`), `budget.plan_spread` verteilt die verfallenden Credits des Plans bis zum Verfall, `budget.credits_per_lead` den Preis je Lead. `situation.instantly.suggested_new_leads_per_day` ist, was die Instantly-Kampagne am Tag an neuen Leads zulässt, und der passende Startwert für `start_send_rate_per_day`. Dem Nutzer die Varianten nennen und ihn wählen lassen. `budget.minimum_daily_credits` ist die Untergrenze: Ein Durchgang holt mindestens zehn Leads, ein Tagesbudget darunter kauft nie etwas. Liegt der Wunsch des Nutzers darunter, das vor dem Speichern sagen und ein höheres Budget vereinbaren. Gespeichert wird es trotzdem; die Antwort trägt dann `warnings` mit `daily_budget_below_minimum`, und `budget.leads_per_day` ist ab MCP 4.116.0 gleich 0. Mit Power-ups oder Personen liegt die Untergrenze höher, deshalb immer den Wert aus der Antwort nehmen.

**Art der Freigabe.** Im Zweifel `manual`. `direct` nur setzen, wenn der Nutzer es ausdrücklich will, und ihm vorher diese Punkte sagen:

1. Kein Mensch liest die Mails, bevor sie rausgehen.
2. Auch ungeprüfte und unsichere E-Mail-Adressen werden angeschrieben, ohne weitere Rückfrage. Nur Adressen, die als nicht zustellbar bekannt sind, bleiben liegen. Wer das nicht will, schaltet für die Kampagne „nur zustellbare Adressen“ ein: `set_instantly_auto_push(campaign_id, only_deliverable=true)`, wenn `ping.features` `instantly_transfer` nennt, sonst im Reiter „Versand“ der App. Das gilt für alle Übertragungen der Kampagne und braucht sein Ja. Nur zusammen mit der Adressprüfung (Power-up E-Mail) empfehlen. Zurückgehaltene Leads stehen in `situation.supply.held_back`, zählen nicht als Vorrat, und der Autopilot kauft Ersatz. Lässt sich kaum eine Adresse bestätigen, wartet er mit `addresses_unconfirmed`, statt weiter Credits auszugeben.
3. Beim Umstellen von `manual` gibt er auch die wartenden Mails des laufenden Durchgangs frei (`situation.supply.pending_review` vorher nennen). Was ein Mensch freigegeben hat, überträgt er nicht: Es wartet auf die Übertragung durch den Nutzer (Skill `outreach-launch`; Zahl in `situation.supply.awaiting_transfer`) und zählt so lange als Vorrat. Steht `situation.supply.left_behind` über 0, blieben auch eigene Freigaben des Autopiloten liegen, zum Beispiel nach einer Pause: ebenfalls von Hand übertragen, er holt sie nur bei einer neuen Freigabe nach, außer die automatische Übertragung der Kampagne ist an.

### 4. Testlauf

`start_autopilot_trial(campaign_id)` sucht rund zehn Firmen oder Personen mit dem gespeicherten Auftrag und lässt die Kampagne sie beurteilen. Er ist die letzte Bedingung vor dem Einschalten.

1. `get_autopilot` → die Kosten nennen und auf das Ja warten:
   - `trial.max_credits` ist die Obergrenze. So viel Guthaben muss frei sein, auch wenn es meist weniger kostet.
   - Ist `trial.usual_credits` gesetzt, den üblichen Betrag dazu sagen, und mit `trial.usual_per_address_credits` den Aufschlag je gefundener E-Mail-Adresse: „höchstens 17,05 Credits, üblich rund 3,9, dazu 1 Credit je gefundener E-Mail-Adresse“. Die Zahlen sind ein Beispiel, immer die aus der Antwort nehmen.
   - `trial.max_credits: null`: Für diese Kampagne gibt es gerade keinen Preis, der Testlauf geht nicht.
2. `start_autopilot_trial(campaign_id)` → `status: "running"`.
3. Alle 20 bis 30 Sekunden `get_autopilot` lesen, bis `trial.status` `finished` ist. Das dauert meist ein paar Minuten, länger, wenn im Konto schon eine andere Suche läuft. Nicht schneller abfragen.
4. Ergebnis zeigen: `trial.companies` mit Firma oder Person, Ort, `fit_level` und Begründung (`summary`), dazu `trial.total`, `trial.judged`, `trial.fit_count`. Liegt `trial.total` unter `trial.entries`, das sagen.
5. `warnings` weitergeben. Sie verbieten das Einschalten nicht, der Nutzer soll sie aber vorher kennen:

| Hinweis | Bedeutung | Vorschlag |
|---|---|---|
| `trial_few_results` | der Auftrag findet wenig (unter `trial.minimum_results`; bei Personen zählt, wie viele der Filter erreicht) | weitere Branchen, größeres Gebiet oder lockerere Filter, dann neuer Testlauf |
| `trial_narrow_filter` | der Personenfilter reicht nur für wenige Sendetage (`trial.reach.reachable`, `trial.reach.send_days`) | weitere Stichworte, eine weitere Branche oder mehr Orte |

Eine Sache vor einem zweiten Testlauf sagen: Er nimmt einen bestandenen zurück, bis er selbst beurteilt ist, und kostet erneut.

Passen die Treffer nicht, den Suchauftrag mit dem Nutzer ändern (`set_up_autopilot`) und den Testlauf wiederholen. In der Einrichtung verwirft ein Wechsel zwischen Firmen und Personen einen bestandenen Testlauf. Später nicht: Dann vor dem Ja sagen, dass die neue Art nie getestet wurde.

| Antwort | Bedeutung | Was tun |
|---|---|---|
| `trial.outcome` `failed` | abgebrochen. `trial.failure_code` nennt den Grund, `trial.failure` manchmal einen Satz dazu; beide können leer sein | Grund weitersagen, beheben, neu starten. Ohne Grund Guthaben und `readiness.blockers` prüfen, nicht raten. `trial_price_changed` heißt: Preis oder Power-ups haben sich während des Testlaufs geändert; Kosten neu lesen und neu fragen, die gefundenen Leads bleiben |
| `trial.outcome` `no_verdict` | gefunden, aber keine Firma oder Person wurde beurteilt; der Testlauf gilt nicht als bestanden | Qualifizierung der Kampagne prüfen (Skill `outreach-campaign`), dann neu starten; der neue Testlauf kostet erneut |
| `trial.outcome` `nothing_found` | der Auftrag findet nichts | Auftrag weiter fassen |
| `trial.outcome` `deferred`, `timed_out` oder `paused` | nicht zu Ende gelaufen, zum Beispiel weil im Konto zwei Stunden lang eine andere Suche lief | nach einem neuen Ja noch einmal starten |
| `autopilot_cycle_running` | es läuft schon ein Durchgang | warten und `get_autopilot` lesen |
| `autopilot_not_in_setup` | der Autopilot ist nicht mehr in der Einrichtung | den Testlauf gibt es nur vor dem Einschalten, nicht wiederholen |
| Text nennt `max_leads` oder das Lead-Limit, auch mit `usage_limit_exceeded` | das Lead-Limit des Kontos lässt keine zehn neuen Leads zu | Platz schaffen oder Plan wechseln, Credits helfen nicht |
| `insufficient_credits`, oder der Text sagt `It needs … credits, … are available` | das Guthaben deckt den Höchstbetrag nicht | beide Zahlen nennen, Nachkauf nach der Regel aus `outreach` |
| `credit_wallet_blocked` | das Guthaben ist gesperrt | keinen Kauf vorschlagen, Regel aus `outreach` |
| `autopilot_not_ready` | es fehlt noch etwas, die Punkte stehen im Text | Punkte abarbeiten |

### 5. Einschalten

Zusammenfassen: wen er sucht, wo höchstens, wie viel am Tag, wie freigegeben wird, dazu offene Hinweise aus `warnings`. Auf das Ja warten. Dann `switch_autopilot(campaign_id, action="enable")`.

Bei `autopilot_not_ready` stehen die offenen Punkte im Text und unter `readiness.blockers`:

| Blocker | Bedeutung |
|---|---|
| `search_order_missing`, `max_area_missing`, `budget_missing` | in der Einrichtung fehlt dieser Teil |
| `trial_missing` | noch kein bestandener Testlauf |
| `setup_open`, `sequence_missing` | die Kampagne selbst ist nicht fertig (Skill `outreach-campaign`) |
| `no_instantly_link` | die Kampagne ist mit keiner Instantly-Kampagne verknüpft: mit `link_instantly_campaign` nach Vorschau und Ja (Skill `outreach-launch`), sonst in der App |
| `no_instantly_connection` | das Instantly-Konto ist nicht verbunden; das geht nur in der App |
| `plan_missing` | das Konto hat gerade keinen aktiven Plan: im Konto steht, was zu tun ist (eine offene Zahlung klären oder einen Plan wählen). Nicht raten, `get_credit_balance` lesen |
| `ai_blocked` | der Anbieter hat den KI-Zugang des Kontos gesperrt. Mit eigenem Schlüssel Guthaben und Limit dort prüfen, sonst melden |
| `feature_off` | der Autopilot ist für dieses Konto oder den Inhaber der Kampagne nicht freigeschaltet: das sagen, nichts wiederholen |
| `agent_unavailable` | die Kampagne nennt einen Agenten, den das Konto nicht hat |
| `email_finder_off` | Personen-Auftrag ohne E-Mail-Power-up |
| `prospect_unavailable` | Leads finden steht dem Konto gerade nicht zur Verfügung |

## Ablauf: begleiten

### Was hat er getan?

`get_autopilot(campaign_id, events=20)`:

- `situation`: Vorrat in Sendetagen (`days_of_supply`) gegen das Ziel (`target_workdays`), Sendetempo (`pace`), was fehlt (`shortfall_leads`), Engpass (`bottleneck`).
- `budget.today`: Tagesbudget, heute ausgegeben, heute noch frei. Der Testlauf zählt nicht dazu.
- `events`: die neuesten Einträge seines Eingangs, neueste zuerst. `kind` und `message_key` sagen, was geschah, `params` tragen die Zahlen, `reasoning` seine Begründung, `cost_credits` die Kosten. Dem Nutzer in eigenen Worten berichten, die Schlüssel nicht vorlesen. Vier Einträge brauchen einen Satz mehr:
  - `autopilot.event.run_finished` mit `low_yield: true`: Weniger als die Hälfte bekam eine Mail. `not_fit`, `no_address` und `categories` sagen, woran es lag; einen schärferen Suchauftrag vorschlagen.
  - `autopilot.event.search_continued`: Eine Suche fand weniger als geplant (`found` von `entries`) und geht in weiteren Orten weiter. Die Zahlen gelten nur für diese eine Suche.
  - `autopilot.event.cycle_failed`: ein abgebrochener Durchgang, `params.code` nennt die Ursache (zum Beispiel `plan_missing`, `lead_limit`, `run_quota` = Kontingent an Lead-Läufen des Plans aufgebraucht, `ai_blocked`). Einen unbekannten Code nicht deuten.
  - `autopilot.event.budget_reached`: Das Tagesbudget reicht heute für keinen weiteren Durchgang. Kommt das täglich, `budget.minimum_daily_credits` mit dem Tagesbudget vergleichen: Liegt es darunter, kauft er nie.
- `autopilot.next_beat_at`: wann er das nächste Mal nachschaut.

### Er wartet

Bei `state: "waiting"` sagt `waiting_reason`, worauf:

| `waiting_reason` | Bedeutung | Was hilft |
|---|---|---|
| `area_exhausted` | im maximalen Gebiet findet er nichts Neues mehr, oder die Personenfilter sind ausgeschöpft | einen Vorschlag annehmen oder Gebiet bzw. Filter mit `set_up_autopilot` erweitern; danach kauft er sofort wieder, also nur nach einem Ja |
| `review_backlog` | zu viele Mails warten auf Freigabe | Mails freigeben (Skill `outreach-verify`) |
| `credits_exhausted` | das Guthaben reicht nicht für das kleinste Nachfüllen (`budget.minimum_daily_credits`) oder ist gesperrt; es kann also über 0 stehen | Guthaben lesen und nach der Regel aus `outreach` erklären |
| `lead_limit` | das Lead-Limit des Kontos ist erreicht | Platz schaffen oder Plan wechseln, Credits helfen nicht |
| `plan_missing` | das Konto hat keinen aktiven Plan mehr | im Konto klären, was offen ist; ein Credit-Kauf hilft nicht |
| `ai_blocked` | der KI-Zugang des Kontos ist gesperrt; solange kauft er keine Leads | Sperre beim Anbieter des Schlüssels klären, sonst melden |
| `pace_unknown` | er kennt das Sendetempo nicht | `start_send_rate_per_day` setzen |
| `addresses_unconfirmed` | „nur zustellbare Adressen“ ist an, und von den Leads, die er zuletzt gekauft hat, lässt sich kaum eine Adresse bestätigen (mehr als 20 unbestätigt und weniger als etwa jede fünfte bestätigt; ohne Adressprüfung genügen mehr als 20) | Adressen prüfen lassen oder das E-Mail-Power-up einschalten; sind sie geprüft und trotzdem unsicher, mit der Person klären, ob der Filter aus soll |
| `setup_open` | die Einrichtung der Kampagne ist wieder offen | Kampagne fertigstellen |
| `instantly_error` | Instantly antwortet nicht wie erwartet oder die Verknüpfung fehlt | in der App prüfen |
| `prospect_unavailable` | Leads finden ist gerade nicht verfügbar | später wieder lesen |
| `run_blocked` | der Lead-Lauf kann nicht starten | `events` und `readiness.blockers` lesen (zum Beispiel `agent_unavailable`, `email_finder_off`, `feature_off`) |

Er arbeitet von allein weiter, sobald der Grund weg ist.

### Vorschläge

Unter `autopilot.proposals` stehen offene Vorschläge mit `id`, `kind`, `change` und `reasoning`:

- `new_area`: ein weiteres Gebiet zum maximalen Gebiet.
- `new_categories`: weitere Branchen zum Suchauftrag.

Dem Nutzer den Vorschlag mit der Begründung zeigen. Auf sein Wort `answer_autopilot_proposal(campaign_id, proposal_id, decision="accept" | "reject")`. Angenommen wird die Änderung übernommen und der Autopilot arbeitet sofort weiter, also kauft er wieder innerhalb des Tagesbudgets. Abgelehnt bleibt alles, wie es ist, und er wartet weiter.

| Antwort | Bedeutung |
|---|---|
| `autopilot_proposal_decided` | über den Vorschlag wurde schon entschieden |
| `autopilot_proposal_outdated` | der Vorschlag gehört zur Firmensuche, der Autopilot sucht inzwischen Personen |
| `autopilot_proposal_not_found` | den Vorschlag gibt es nicht (mehr) |
| `autopilot_max_areas_full` | das maximale Gebiet hat schon 50 Einträge; erst eins herausnehmen |

### Pausieren, fortsetzen, abschalten

`switch_autopilot(campaign_id, action=…)`:

- `pause`: Er beginnt sofort nichts Neues mehr. Was schon bezahlt ist (eine laufende Suche, ein laufender Lead-Lauf), läuft zu Ende. Das dem Nutzer sagen.
- `resume`: setzt fort und prüft die Bedingungen erneut. Braucht das Wort des Nutzers wie das Einschalten.
- `disable`: schaltet ab. Die Einstellungen bleiben, mit bestandenem Testlauf lässt er sich wieder einschalten. In `setup` nicht nötig (siehe oben).

`autopilot_state_changed` heißt, dass er nicht in dem Zustand ist, den die Aktion braucht: `get_autopilot` lesen und neu entscheiden.

### Einstellungen ändern

`set_up_autopilot` mit nur dem Teil, der sich ändert, geht auch bei eingeschaltetem Autopiloten. Zwei Grenzen:

- Der Wechsel zwischen Firmen und Personen geht nicht, während ein Durchgang läuft (`autopilot_cycle_running`). Später noch einmal versuchen oder vorher pausieren und warten, bis der Durchgang durch ist.
- Die Revisionen aus Schritt 3 gelten hier erst recht: Ein angenommener Vorschlag erweitert Gebiet oder Branchen, und eine alte Liste würde ihn zurücknehmen.

Ein gesenktes Tagesbudget gilt ab dem nächsten Kauf. Ein Lead-Lauf, der schon läuft, behält seinen Betrag.

## Fehler

| Code | Bedeutung | Was tun |
|---|---|---|
| `Tool not found` | der Server kennt den Autopiloten nicht oder er ist für das Konto nicht freigeschaltet | Abschnitt „Ohne Autopilot-Werkzeuge“ |
| `campaign_not_found` | Kampagne unbekannt oder in einem fremden Workspace | `list_campaigns` prüfen |
| `autopilot_not_found` | die Kampagne hat noch keinen Autopiloten | `set_up_autopilot` |
| `validation_failed` | eine Angabe passt nicht, der Text nennt das Feld | Angabe korrigieren |
| `autopilot_trial_not_priced`, `autopilot_not_priced` | für diese Kampagne gibt es gerade keinen Preis | später erneut versuchen, sonst melden |
| `workspace_read_only` | Betrachter im Workspace | nur `get_autopilot` geht |
| `insufficient_scope` | der Verbindung fehlt die Berechtigung | Verbindung neu einrichten (Skill `outreach-setup`) |

## Verwandte Skills

- `outreach-leads-finden`: Branchen und Gebiete für einen Firmen-Auftrag, einmalige Suchen von Hand.
- `outreach-personensuche`: Filter für einen Personen-Auftrag.
- `outreach-campaign`: Kampagne, Sequenz und Power-ups.
- `outreach-verify`: Mails prüfen und freigeben, wenn der Autopilot wegen wartender Freigaben steht.
- `outreach-launch`: Kampagne mit Instantly verknüpfen, „nur zustellbare Adressen“.
- `outreach-pipeline`: einzelne Läufe von Hand.
