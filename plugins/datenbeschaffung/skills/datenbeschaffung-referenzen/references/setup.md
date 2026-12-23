# Setup — Apify verbinden und Selbsttest

> Der Kunde scrapt mit **eigenem Apify-Konto** außerhalb von DealSupply. Der Token bleibt beim Kunden:
> nicht im Chat abfragen oder ausgeben und nirgends in DealSupply hinterlegen.

> Die EINE Setup-Referenz. Jeder Weg-Skill verweist hierher, keiner wiederholt sie.
> Zuletzt geprüft: 2026-08-19.

## Was gebraucht wird

| Was | Wo | Kosten |
|---|---|---|
| Bezahlter Claude-Tarif (oder Codex, ChatGPT Desktop) | claude.ai | Plugins gibt es nur in den bezahlten Tarifen; die Skripte brauchen Python (Claude Code, Codex, Claude-App mit Code-Ausführung) |
| Apify-Account | apify.com | Free-Plan: 5 $ Startguthaben (reicht für die ersten Piloten). Starter ~39 $/Monat für laufende Beschaffung. **Preisfalle im Free-Plan:** Prüfen einer Adresse 0,10 $ statt 0,0006 $, Maps etwa doppelt so teuer (`kosten.md`) |
| API-Token | **https://console.apify.com/settings/integrations** (genau diese URL — kein anderer Pfad) | — |
| DealSupply-MCP verbunden | Seite „MCP & Skills“ der App (`/mcp`) | — (optional: Vorab-Abgleich + direkter Import per `import_leads`; ohne DealSupply-Konto endet der Lauf mit einer Datei für Instantly, `ohne-dealsupply.md`) |

Arbeitet der Nutzer in mehreren Workspaces der App, laufen Abgleich und Import im gewählten
Workspace (`dealsupply-mcp.md`, Abschnitt „Workspace“). Vor dem ersten Abgleich klären, welcher es ist.

## Die drei Zugriffswege auf Apify

In dieser Reihenfolge prüfen — der erste verfügbare gewinnt. Details und Aufruf-Muster: `zugriff.md`.

1. **Apify-MCP** (`mcp.apify.com`) — der Standardweg in Claude (Desktop-Connector oder Claude Code).
2. **REST-API** mit `Authorization: Bearer <token>` — funktioniert in jeder Umgebung, die HTTP kann.
3. **Apify-CLI** (`npm i -g apify-cli && apify login`): für Terminal-Umgebungen, aber nur zum Abholen fertiger Ergebnisse.
   Für einen bezahlten Lauf Weg 1 oder 2 mit Kostendeckel nehmen (`zugriff.md`, Weg C).

## Selbsttest (Pflicht, bevor Geld ausgegeben wird)

Eine kostenlose Metadaten-Abfrage beweist, dass der Zugang steht:

- MCP: `search-actors` mit keywords "Google Maps" → liefert Treffer? Verbunden.
- REST: `curl -H "Authorization: Bearer <token>" https://api.apify.com/v2/acts?limit=1` → HTTP 200? Verbunden.
- CLI: `apify info` → zeigt den Account? Verbunden.

Schlägt der Selbsttest fehl: Token neu von der Integrations-Seite kopieren (häufigster Fehler:
abgelaufener oder falsch kopierter Token), MCP-Verbindung in der Oberfläche neu autorisieren.

## Modellwahl (für Claude-Umgebungen)

Für Scrape-Läufe reicht das Standard-Modell — die Arbeit machen die Actors, nicht das Modell.
Kein Grund für das teuerste Modell; wichtig ist ein Modell mit Tool-Unterstützung.

## Was NICHT gebraucht wird

- Kein Outscraper-Account (nur für sehr große Volumina, siehe `outscraper-bulk`-Skill)
- Kein LinkedIn-Account und keine Cookies (unsere LinkedIn-Empfehlung arbeitet ohne — Sperr-Risiko null)
- Kein Clay/PhantomBuster-Abo
