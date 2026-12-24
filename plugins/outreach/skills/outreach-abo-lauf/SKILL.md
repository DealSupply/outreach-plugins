---
name: outreach-abo-lauf
description: "Führt einen Abo-Lauf aus: Leads einer Kampagne mit Agents im eigenen Claude- bzw. ChatGPT-Abo verarbeiten statt auf dem Server (KI über Abo-Kontingent, Power-ups können Credits kosten). Wird von outreach-pipeline (Laufart Abo) und outreach-verify (Prüfen im Abo) geladen; direkt verwenden bei „abo-lauf als workflow“, „workflow für leads“, „leads im workflow verarbeiten“, „abo-lauf fortsetzen“. In Claude Code als ein Workflow: Haiku baut, Sonnet prüft eine Stichprobe. Nur in einem separaten Korrekturauftrag bessert Haiku nach und Sonnet prüft gegen."
---

# Abo-Lauf – Leads mit Agents im eigenen Abo verarbeiten

Der Abo-Lauf ist die zweite, gleichwertige Laufart neben dem Server-Lauf (`start_lead_run`). Gleich sind
Kampagne, Stufen, Lead-Auswahl, Bericht und der nächste Schritt (Stichprobe prüfen). Anders ist nur, wer
arbeitet: Statt der Kampagnen-Agents auf dem Server bearbeitet je Lead EIN Agent in deinem KI-Tool alle
Stufen. Die KI verbraucht nur Kontingent deines Abos. Der Lauf dauert etwas länger
(30 Leads ≈ 5 Minuten). Die Sitzung muss dabei offen bleiben.

Kommst du nicht über `outreach-pipeline`, zuerst dessen gemeinsame Schritte 0–2 erledigen (Umgebung und
Konfiguration, kein aktiver Lauf, Lead-Auswahl und Stufen). Dieser Skill beginnt mit fertiger Lead-Liste.
Ab MCP 4.32.0 kann sie aus einem Filter oder einer Ansicht der App kommen (`list_leads` mit `filter`
bzw. `view_id` und `run_stages`, vorher `count_leads`; `outreach-pipeline`, gemeinsamer Ablauf, Schritt 2).

## Grundregeln

- **Auftrag begrenzen:** Nur die vereinbarten IDs und Stufen bearbeiten. Ein Suchtest, ein Export oder ein Prüfauftrag ist kein Bauauftrag. Für vorhandene Mails im Prüfmodus ausschließlich `nur_pruefen: true`, keine Bauphase anmelden. Die Stichprobe endet mit Urteilen, auch bei Fehlern. Eine Korrektur ist ein eigener Auftrag nach Sichtung der Befunde (siehe unten), keine Freigabe.
- **Ein Lead pro Agent, immer.** Nie mehrere Leads in einen Agenten geben, Modelle verwechseln sonst Leads.
- **Modelle:** Der `lead-agent` läuft auf **Haiku** (baut und bessert nach), der `verify-agent` auf
  **Sonnet** (prüft). Wer gebaut hat, prüft nie selbst. Nie das Modell der Sitzung erben lassen: Opus
  verbraucht das Kontingent um ein Vielfaches. Nennt der Nutzer ein anderes Modell, nur das Bau-Modell ändern.
- **Die Steuerung kostet mehr als die Agents**, wenn jede Agent-Meldung einzeln in der Sitzung ankommt.
  Darum in Claude Code immer als **Workflow**: Die Sitzung startet ihn einmal und liest am Ende ein
  Ergebnis. Während er läuft, nichts weiter tun und nicht nachfragen; die Meldung kommt von selbst.
- Kein Status wird freigegeben: Der Lauf endet bei `pending_review`; freigeben entscheidet der Nutzer
  (`outreach-verify`).
- **Workspace:** Alle Aufrufe des Laufs tragen `campaign_id` und `lead_id` und laufen damit im Workspace
  der Kampagne. Den Agents keinen Workspace mitgeben (Workspace-Regel im Skill `outreach`). Vor dem
  Start den Workspace nennen.
- **Power-ups** (MCP ab 4.6.0): Vor dem Start `list_power_ups(campaign_id)` lesen und dem Nutzer
  nennen, was eingeschaltet ist, was ein Treffer kostet (`credits_per_hit`; fand erst die weitere Suche die Adresse, `credits_per_second_stage_hit`, falls gesetzt) und dass ein
  Aufruf ohne Treffer die Anbietergebühr in Credits kostet (gescheiterte Aufrufe und schon gespeicherte Antworten kosten nichts), höchstens `max_provider_cost_credits_per_call` je Aufruf. Bei `available: false` läuft ein Power-up trotz Schalter nicht. Mit eingeschalteten Power-ups bucht also auch der Abo-Lauf
  Credits. Ein aktiver Schalter ist keine Kostenzusage. Nur für bestätigte Werkzeuge, Stufen,
  Aufrufzahlen und Kostenobergrenzen je Lead den konkreten Rahmen als `powerUps` mitgeben.
  Lässt sich ein Gesamtbudget nicht sicher aufteilen, keine bezahlten Aufrufe parallel vergeben.
  Auch beim Einstieg aus der App keine Freigabe aus einem Schalter ableiten. Fehlt der Rahmen, vor dem Start die Wahl zwischen dem konkreten kostenbegrenzten Angebot und dem Lauf ohne Power-ups anbieten. Bei Wahl ohne Zusatzaufrufe auch in `stufen` ausdrücklich „ohne Power-ups“ angeben und im Bericht die ausgefallene Adressprüfung nennen. Dieselben Grenzen an alle Ersatzwege ohne Workflow weitergeben. Nur innerhalb dieses Rahmens arbeitet der `lead-agent`
  über `run_power_up` (Regeln dort). Ein Power-up nur mit ausdrücklicher Zustimmung des Nutzers per
  `set_power_up` einschalten, nie von sich aus. Jede Stufe hat ihren eigenen Schalter (`stage`:
  `research` oder `qualification`; `stage` immer mitgeben, denn ohne sie gilt je nach Stand des Servers nur die Recherche oder beim Ausschalten jede Stufe; Status immer aus `list_power_ups` und `stages` lesen, keine pauschale Voreinstellung annehmen). Will der Nutzer es ganz aus haben, jede Stufe abschalten, die in `stages` auf `true` steht, und danach in `stages` prüfen, dass keine mehr an ist, sonst kostet die andere weiter.
  Der Quali-Schalter prüft in Server-Läufen nach jedem passenden Urteil die Adressen des Leads; im
  Abo-Lauf erlaubt er `verify_email`, `find_person_email` nur der Recherche-Schalter. Im Bericht: Anzahl der Treffer und die gebuchten Credits
  (`credits` in den `run_power_up`-Antworten). Google-Bewertungen (`google_reviews`, ab MCP 4.16.0 laut
  `ping`) ist kein Werkzeug, sondern ein fester Schritt nur im Server-Lauf: Im Abo-Lauf wirkt es nicht und
  kostet nichts, das dem Nutzer so sagen. Liegen Bewertungen aus einem früheren Server-Lauf oder aus Leads
  finden schon am Lead (`lead.googleReviews`), nutzt der `lead-agent` sie und sucht nicht selbst danach.
  Der Werbe-Check (`ad_check`, ab MCP 4.79.0, nur falls gelistet) ist ebenso ein fester Schritt nur im Server-Lauf
  und wirkt und kostet im Abo-Lauf nichts.
  Personen-Leads aus der Personensuche (`lead.personKey`, ab MCP 4.16.0) haben oft noch keine Adresse; der
  Abo-Lauf sucht sie nicht von selbst. Vorher die E-Mail-Suche anbieten (`outreach-personensuche`), sonst
  endet der Lead ohne Mail.

## Ablauf

1. **Fortschritt anmelden** (wenn `outreach_progress` verfügbar): je einmal
   `outreach_progress(action="start", campaign_id, phase=…, total=<Leads>)` für die gebuchten Stufen
   (`qualification`, `research`, `email`). Das Band zählt die Schreibaufrufe der Agents selbst.
2. **Ausführen**, je nach Client. Für `nur_pruefen` ohne Workflow statt aller Bauwege direkt `outreach-verify` im Modus „nur Urteil“ nutzen.
   - **Claude Code (Werkzeug `Workflow` vorhanden):** das Skript unten mit `args` nur für den vereinbarten Auftrag starten.
   - **Ohne Workflow, mit Subagents** (Cowork, ältere Clients): je Lead ein `outreach:lead-agent` mit dem
     Auftrag aus `auftrag()` unten und `model: "haiku"`, `run_in_background: true`, höchstens 10 gleichzeitig,
     eine Welle je Nachrichtenblock. Danach die Stichprobe wie in `outreach-verify`.
   - **Ohne `outreach:lead-agent`:** `general-purpose` mit `model: "sonnet"` (andere Clients: das günstigste Modell mit Web-Zugriff) und den
     Sub-Agent-Vorlagen aus `outreach-qualify`, `outreach-research` und `outreach-generate` nacheinander,
     ohne angehängte Copy-Regeln (sie stehen je Lead in `lead.emailGeneration.systemPrompt`) und mit dem Hinweis, bei
     `not_qualified` aufzuhören.
   - **Ohne Subagents:** die Leads nacheinander in der Sitzung mit denselben Schritten.
3. **Bericht** wie in `outreach-pipeline` (gleiches Format für beide Laufarten). Dazu die
   `aufhänger=`-Angaben der `bau`-Zeilen mit `mail=gespeichert` auszählen: Zeigt mehr als ein Drittel
   dasselbe Anker-Thema (z. B. lauter Angstpatienten), im Bericht als systematischen Befund melden und
   vorschlagen, Sperrliste und `intro`-Prompt über `outreach-kampagne-aendern` nachzuschärfen (bei
   `nur_pruefen` fehlt die Angabe, dann entfällt die Zählung). Zeilen mit `grund=keine-adresse`
   (ab MCP 4.0.0: Lead ohne E-Mail importiert, Recherche fand keine eigene Adresse, keine Mail)
   zählen als „ohne Adresse“ und sind kein Fehler. Danach alle angemeldeten
   Phasen mit `outreach_progress(action="end", campaign_id, phase=…)` schließen, auch wenn alles gezählt
   scheint: Leads ohne Schreibaufruf (Recherche vorhanden, aussortiert, Fehler) hält das Band sonst offen.
   Nennen Agents einen Fehler, den sie nicht lösen konnten, nach dem Bericht einmal für alle zusammen
   nach der Melde-Regel im Skill `outreach` fragen (ab MCP 4.33.0); bei einem Ja je Fehlerbild eine
   Meldung mit `failed_call_id` aus `recent_failed_calls`, nie eine je Lead.
4. **Rennschutz:** Meldet ein Agent `lead_run_active`, läuft parallel ein Server-Lauf in dieser Kampagne. Umfasst er
   Qualifizierung oder Recherche, sperrt er Urteile und Recherchen für alle Leads der Kampagne, auch für Leads, die er
   gar nicht bearbeitet; Mail-Variablen sperrt er nur für Leads, deren Mail er noch vor sich hat.
   Abwarten (`get_lead_run_status`), dann nur offene Stufen nach „Abgebrochen? Fortsetzen“ prüfen.
5. **Ohne Adresse:** `no_contact_email` (Lead ohne Versandadresse) beendet einen Lead ohne Fehler; nicht
   erneut starten. Dasselbe gilt für `undeliverable_address` (Postfach der Versandadresse existiert laut
   Prüfung nicht, MCP ab 4.6.0); im Bericht als „Adresse unzustellbar“ zählen, und für `foreign_sending_address`
   (`grund=fremde-adresse`: Die Versandadresse gehört laut Recherche einer anderen Firma) als „fremde Adresse“.
   `grund=gesperrte-adresse` (`blocked_address`, ab MCP 4.129.0) heißt: Die Adresse gehört zu einem anderen, gesperrten Lead. Meldet ein Agent
   `wartet=ansprechpartner` (`still_waits`, ab MCP 4.142.0), ist die Mail gespeichert, geht aber nicht hinaus: im Bericht nennen,
   der Nutzer entscheidet in der App (`outreach-verify`, „Mail wartet nach neuem Ansprechpartner“). `freigabe=zurück` heißt: Die
   Recherche hat Versandadresse oder Ansprechpartner geändert, eine schon freigegebene Mail des Leads wartet wieder auf Freigabe. Im Bericht nennen.

## Workflow-Skript (Claude Code)

`args`:

| Feld | Bedeutung | Standard |
|---|---|---|
| `campaign_id` | Kampagne | – |
| `leads` | `[{ id, company }]` aus `list_leads`; im Listen- und Filter-Modus immer alle IDs aus `lead_ids` nehmen, denn `leads` zeigt ohne `limit` nur 10 Zeilen (höchstens 200). `company` darf fehlen | Pflicht |
| `server` | Name des Outreach-Servers, wenn mehrere verbunden sind (z. B. `dealsupply`) | leer |
| `stufen` | Einschränkung wie „nur Qualifizierung und Recherche“, auch mit „ohne Power-ups“ (z. B. „ohne Power-ups“ allein oder „nur Recherche, ohne Power-ups“); leer = alle Stufen. Für aussortierte Leads nach einer Änderung der Kriterien, nur mit Zustimmung des Nutzers: „neu urteilen, nur Qualifizierung“ bzw. „neu urteilen, nur Qualifizierung und Recherche“ (Auswahl und Regeln: `outreach-qualify`, Abschnitt „Neu urteilen“) | leer |
| `pruefen` | Größe der Stichprobe (0 = keine, Anzahl der Leads = alle) | 10, bei `nur_pruefen` alle |
| `nur_pruefen` | `true`: vorhandene Mail-Variablen nur lesen und beurteilen, nie ändern, ablehnen oder freigeben; `leads` auf die vereinbarte Stichprobe begrenzen | `false` |
| `powerUps` | Je Lead-ID der bestätigte Rahmen als Text, ohne Eintrag keine Power-up-Aufrufe | `{}` |
| `bauen`, `pruefer` | Modelle | `haiku`, `sonnet` |

```js
export const meta = {
  name: 'outreach-abo-lauf',
  description: 'Abo-Lauf: je Lead bauen oder vorhandene Mails prüfen, nur Urteile melden',
  phases: [{ title: 'Bauen' }, { title: 'Prüfen' }],
}
const { campaign_id, leads, server = '', stufen = '', nur_pruefen = false, bauen = 'haiku', pruefer = 'sonnet' } = args
const pruefen = args.pruefen ?? (nur_pruefen ? leads.length : 10)
const srv = server ? ` Server: ${server}.` : ''
const kopf = l => `Kampagne ${campaign_id}, Lead ${l.id}.${srv}`
const auftrag = l => `${kopf(l)}${stufen ? ` ${stufen}.` : ''} Power-ups: ${/ohne Power-ups/i.test(stufen) ? 'keine Aufrufe erlaubt' : args.powerUps?.[l.id] || 'keine Aufrufe erlaubt'}. Ohne Rückfragen bis zur Antwortzeile arbeiten.`
const zeile = (r, re, id) => String(r ?? '').split('\n').map(s => s.trim()).find(s => re.test(s) && s.split(/\s+/)[1] === `lead=${id}`)
// Stichprobe gleichmäßig über die Liste streuen
const abstand = pruefen > 0 ? Math.max(1, Math.floor(leads.length / pruefen)) : 0
const stichprobe = new Set(abstand ? leads.filter((_, i) => i % abstand === 0).slice(0, pruefen).map(l => l.id) : [])
const lead = (label, phase) => ({ agentType: 'outreach:lead-agent', model: bauen, label, phase })
const pruef = (label, phase) => ({ agentType: 'outreach:verify-agent', model: pruefer, label, phase })

const ergebnis = await pipeline(leads,
  l => nur_pruefen ? `PRÜFUNG lead=${l.id}` : agent(auftrag(l), lead(`Bauen ${l.id}`, 'Bauen'))
    .then(r => zeile(r, /^(OK|FEHLER) lead=/, l.id) ?? `FEHLER lead=${l.id} stufe=agent: keine passende Antwort`),
  async (bau, l) => {
    if (!stichprobe.has(l.id) || (!nur_pruefen && !/^OK .*mail=gespeichert/.test(bau))) return { bau }
    const urteil = zeile(await agent(`${kopf(l)} Modus: nur Urteil. Nur lesen, nichts ändern oder freigeben.`, pruef(`Prüfen ${l.id}`, 'Prüfen')), /^(URTEIL|FEHLER) lead=/, l.id)
    return { bau, urteil: urteil ?? `FEHLER lead=${l.id} stufe=prüfung: Urteil fehlt` }
  })
return ergebnis.map((r, i) => r ?? { bau: `FEHLER lead=${leads[i].id} stufe=workflow: abgebrochen` })
```

Je Lead kommt `{ bau, urteil? }` zurück. `PRÜFUNG` bezeichnet nur den Prüfauftrag, nie eine gespeicherte Mail. Fehlende oder zur falschen ID gehörende Antworten als offen zählen.

- `bau`: `OK lead=… fit=… recherche=… mail=…` bzw. `FEHLER …`. `fit=not_qualified` heißt aussortiert, `fit=offen` (`grund=nur-importdaten`) heißt ohne Urteil: Website ohne Evidenz und die Importdaten allein passen nicht; der Lead bleibt offen und geht mit diesem Grund an den Nutzer. Bei `fit=offen` mit `grund=fremde-adresse` gab der Server die Daten des Leads nicht heraus.
- `urteil` (nur Stichprobe): `URTEIL lead=… ergebnis=<freigeben|ablehnen|hinweis> art=…`.
- **Separater Folgeauftrag:** Erst die Urteile zeigen. Nur für ausdrücklich bestätigte Befunde `art=text|recherche|adresse` eine Runde Nachbessern und unabhängige Gegenprüfung nach `outreach-verify`, Schritt 4. Bei `UNVERÄNDERT`, offener Gegenprüfung, `art=fit` oder `art=recht` den Grund nennen und die Entscheidung dem Nutzer lassen.
- Derselbe Befund bei drei oder mehr Leads ist systematisch: statt Einzelkorrekturen die Ursache zeigen und eine Änderung über `outreach-kampagne-aendern` vorschlagen. Diese erlaubt keine Neugenerierung.

Der Workflow fährt so viele Agents gleichzeitig, wie der Rechner zulässt (meist 6–14). Mehr als etwa
200 Leads in einem Lauf: lieber den Server-Lauf vorschlagen, der ohne offene Sitzung weiterläuft.

## Abgebrochen? Fortsetzen

Nach einem Abbruch oder parallelen Server-Lauf zuerst je ursprünglicher ID die offenen Stufen, gespeicherten Variablen und bereits gebuchten Power-ups prüfen. Nur die Schnittmenge aus ursprünglichem Auftrag und tatsächlich offener Arbeit fortsetzen, nie neu hinzugekommene Filtertreffer. Bei unklarem Schreibstand oder verbrauchtem Kostenrahmen stoppen. Abgeschlossene
Qualifizierungsurteile sind final und werden übersprungen, eine vorhandene Recherche wird nur genutzt.

- Gleiche Sitzung: `Workflow({ scriptPath, resumeFromRunId })`. Fertige Agents kommen aus dem Cache.
  Ein Agent, der zurückgefragt statt gearbeitet hat, gilt dort als fertig: diesen Lead neu starten.
- Nie einen `lead-agent` ohne Stufenangabe auf Leads mit gespeicherten Mail-Variablen ansetzen: Er
  schreibt sie neu, und eine Freigabe oder Ablehnung endet damit. Zum Prüfen vorhandener Mails `nur_pruefen: true`.
- Neue Sitzung: offene Leads mit `list_leads` wie beim Start ermitteln (für die Mail-Stufe
  `campaign_status="processing"`; kam die Auswahl aus einem Filter oder einer Ansicht, denselben
  `filter` bzw. dieselbe `view_id` mit denselben `run_stages` erneut aufrufen, erledigte Leads fallen
  dann von selbst heraus) und nur diese in einem neuen Workflow laufen lassen. Nie Leads mit
  gespeicherten Mail-Variablen erneut bauen lassen, das überschreibt sie. Achtung bei abgelehnten Mails: Mit `run_stages` gelten sie weiter als offen und kommen in der Auswahl wieder mit. Vor dem Start aussortieren (`list_leads(campaign_id, campaign_status="rejected", fit_level="", research_status="", limit=200)` zeigt sie) und nur neu schreiben lassen, wenn der Nutzer das will.

## Verwandt

- Einstieg und Wahl der Laufart: `outreach-pipeline`
- Prüfen und Freigeben (auch im Abo): `outreach-verify`
- Einzelne Stufen: `outreach-qualify`, `outreach-research`, `outreach-generate`
