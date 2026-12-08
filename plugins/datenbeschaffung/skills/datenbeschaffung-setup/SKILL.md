---
name: datenbeschaffung-setup
description: Richtet das Plugin datenbeschaffung ein und prüft die Voraussetzungen. Verwenden bei „Datenbeschaffung einrichten“, „Apify verbinden“, „Apify-Token“, „Outscraper einrichten“, „funktioniert mein Scraping-Zugang“ oder direkt nach der Installation des Plugins. Prüft zuerst die Verbindung zu DealSupply, dem Standardweg (Leads finden, Personensuche, ähnliche Firmen ohne eigenes Apify-Konto). Apify (mit Warnung vor der Preisfalle im kostenlosen Plan, kostenloser Selbsttest) und Outscraper nur, wenn ein externer Weg gewählt ist oder kein DealSupply-Konto da ist. Räumt alte Skill-Kopien auf, ohne kostenpflichtige Läufe.
---

# Datenbeschaffung einrichten

Ziel: Alles steht, damit der Einstieg `datenbeschaffung` ohne Hänger durchläuft. **Nichts
Kostenpflichtiges** in diesem Ablauf – kein Actor-Lauf, kein Scrape, keine Verifizierung. Nur
kostenlose, lesende Prüfungen.

Die Details zu Konto, Token und Zugriffswegen stehen in
`../datenbeschaffung-referenzen/references/setup.md` und `zugriff.md`. Dieser Skill führt nur durch
die Prüfung, er wiederholt sie nicht.

**Standard ist DealSupply selbst:** Mit verbundenem DealSupply findet der Nutzer lokale Betriebe,
Entscheider, Firmen nach Beschreibung (ab MCP 4.51.0, etwa Onlineshops, Coaches und Berater mit
Firma, Software-Firmen) und ähnliche Firmen ohne eigenes Apify-Konto (`outreach-leads-finden`,
`outreach-personensuche`, `outreach-aehnliche-firmen`). Apify und Outscraper werden nur
eingerichtet, wenn ein externer Weg gebraucht wird (Weiche im Einstieg `datenbeschaffung`,
Phase 0) oder kein DealSupply-Konto da ist.

**Token bleiben beim Kunden:** Apify- oder Outscraper-Schlüssel nie im Chat abfragen, ausgeben oder
irgendwohin senden. Der Nutzer hinterlegt sie selbst (Apify-Connector, Umgebungsvariable, CLI-Login).

## 1. Umgebung erkennen

Claude Code (Shell und Dateisystem vorhanden), Claude App / claude.ai / Cowork (keine Shell) oder
ChatGPT Desktop / Codex. In einem Satz nennen; davon hängt der Apify-Zugriffsweg ab. Plugins gibt
es in den bezahlten Claude-Tarifen; die Skripte des Plugins (Bereinigung, Sperrliste, Datei für
Instantly) brauchen Python, also Claude Code, Codex oder die Claude-App mit eingeschalteter
Code-Ausführung. Fehlt das, sagen, welche Schritte die KI dann von Hand machen muss.

## 2. DealSupply-Verbindung prüfen (der Standardweg)

Mit DealSupply findet der Nutzer die meisten Zielgruppen in der App selbst, und Bestandsabgleich
und Import laufen direkt. Das Plugin funktioniert aber auch ohne DealSupply-Konto; dann endet jeder
Lauf mit einer Datei für Instantly und einer eigenen Sperrliste
(`../datenbeschaffung-referenzen/references/ohne-dealsupply.md`).

- `list_lists` aufrufen (nur lesend).
  - **Antwort kommt:** Verbindung steht, Anzahl der Listen nennen. `get_credit_balance` lesen: Bei
    `billing_mode: byok` gibt es Leads finden, Personensuche und ähnliche Firmen nicht, dann ist
    für neue Leads ein externer Weg nötig.
  - **Workspace:** Gibt es `list_workspaces`, aufrufen und den Workspace in einem Satz nennen. Bei
    mehreren fragen, in welchen importiert werden soll; ist es nicht der Standard, die Listen mit
    `list_lists(workspace=<uuid>)` neu zählen. Mit der Rolle `viewer` geht dort nur der Abgleich,
    kein Import. Fehlt das Tool (älterer Server), überspringen. Regel:
    `../datenbeschaffung-referenzen/references/dealsupply-mcp.md`, Abschnitt „Workspace“.
  - **Kein Outreach-Tool vorhanden:** fragen, ob der Nutzer ein DealSupply-Konto hat.
    - **Ja:** Das Plugin `outreach` aus demselben Marketplace installieren (bringt die Verbindung
      mit) und dort `outreach-setup` ausführen. Ohne Verbindung geht Datenbeschaffung trotzdem,
      aber ohne Bestandsabgleich; das Ergebnis kommt dann als CSV über die Oberfläche der App.
    - **Nein:** Modus ohne DealSupply. Nichts weiter einzurichten; sagen, dass für die Sperrliste
      ein Export aus dem eigenen CRM gebraucht wird (Bestandskunden, Ex-Kunden, Abmeldungen) und
      die Liste am Ende als Datei für Instantly kommt.

## 3. Apify-Zugang prüfen (nur für den externen Weg)

Nur, wenn der Nutzer kein DealSupply-Konto hat, sein Konto mit eigenem KI-Schlüssel rechnet oder
er eine Zielgruppe sucht, die DealSupply nicht abdeckt (vor allem Personenmarken auf Instagram und
Händler auf Amazon, Etsy, eBay; dazu Ziele außerhalb von Deutschland, Österreich und der Schweiz,
sehr große Mengen, oder DealSupply bringt auch mit anderen Filtern zu wenig). Onlineshops, Coaches
und Berater mit Firma und Software-Firmen findet DealSupply ab MCP 4.51.0 selbst (Firmen nach
Beschreibung); nur auf älteren Servern gehören Onlineshops ohne Maps-Eintrag noch hierher. Sonst
diesen Schritt und Schritt 4 überspringen und sagen, dass Apify erst gebraucht wird, wenn ein
externer Weg dazukommt.

**Zuerst die Preisfalle im kostenlosen Apify-Plan.** Bevor Apify eingerichtet wird, dem Nutzer
das in eigenen Worten sagen (Zahlen aus `../datenbeschaffung-referenzen/references/kosten.md`,
„Preisfalle“, und `apify-actors.md`). Mit DealSupply-Konto:

> Nimm für die Datenbeschaffung nicht den kostenlosen Apify-Plan. Dort kann ein Abruf teurer sein
> als in einem bezahlten: Google Maps kostet dort etwa das Doppelte des höchsten Tarifs, und
> Zusätze wie die Prüfung im Maps-Actor 0,10 $ je Treffer. Die 5 $ Startguthaben reichen für einen
> ersten Test; für die laufende Beschaffung brauchst du einen bezahlten Plan (Starter rund 39 $ im
> Monat). Deine Preisstufe steht in der Apify-Konsole unter Billing.

Ohne DealSupply-Konto prüft der Nutzer die Adressen selbst; dann zusätzlich sagen: Das Prüfen
einer Adresse kostet im kostenlosen Plan 0,10 $ statt 0,0006 $ im höchsten Tarif, 200 Adressen also
20 $ statt 12 Cent (in kleineren bezahlten Tarifen teils 20 bis 50 % mehr). Steht er noch im
kostenlosen Plan, das im Abschluss festhalten; `listen-qualitaet` prüft dort dann nur die riskanten
Adressen.

Dann den ersten verfügbaren Weg nehmen (Reihenfolge und Aufrufe: `zugriff.md`):

1. **Apify-MCP** vorhanden (`search-actors`, `call-actor` …)? → `search-actors` mit keywords
   „Google Maps“ ausführen. Treffer = verbunden.
2. **REST** mit `APIFY_TOKEN` in der Umgebung (Claude Code, Codex)? → `curl -s -o /dev/null -w "%{http_code}"
   -H "Authorization: Bearer $APIFY_TOKEN" "https://api.apify.com/v2/acts?limit=1"` → `200` = verbunden.
   Den Token dabei nie ausgeben.
3. **Apify-CLI** installiert? → `apify info` zeigt das Konto = verbunden.

Nichts davon: Den Nutzer durch `setup.md` führen (Konto anlegen, Token unter
https://console.apify.com/settings/integrations kopieren, Apify-Connector verbinden bzw. Token als
Umgebungsvariable setzen). Danach erneut prüfen.

Der E-Mail-Verifier für `listen-qualitaet` (ohne DealSupply-Konto, mit DealSupply nur in Ausnahmen) ist ebenfalls ein
Apify-Actor; ein eigener Zugang ist nicht nötig. Nach dem Selbsttest den Nutzer fragen, in welchem Apify-Plan er ist (Konsole →
Billing), und bei „kostenlos“ die Preisfalle oben noch einmal kurz nennen.

## 4. Outscraper (optional, nur für den externen Weg)

Nur nötig für sehr große Volumina (`outscraper-bulk`, ab etwa 10.000 Leads). Frage: „Planst du
Beschaffungen in dieser Größe?“

- **Ja:** prüfen, ob `OUTSCRAPER_API_KEY` gesetzt ist (nur ob vorhanden, nicht den Wert zeigen).
  Fehlt er, auf das Outscraper-Konto des Nutzers verweisen; der Schlüssel bleibt bei ihm.
- **Nein:** überspringen.

## 5. Alte Skill-Kopien aufräumen (nur Claude Code, Codex, Cursor)

Frühere Installationen per `npx skills add` liegen als Kopien z. B. in `~/.claude/skills/`,
`~/.agents/skills/`, `~/.codex/skills/` oder im Projektordner unter `.claude/skills/`.

1. Ordner suchen mit den Namen `datenbeschaffung*`, `weg-*`, `listen-qualitaet`,
   `impressum-enrichment`, `kontaktseiten-fallback`, `enrichment-waterfall`, `outscraper-bulk`.
2. Liste zeigen und fragen, ob sie gelöscht werden sollen.
3. Erst nach Bestätigung löschen, danach in Claude Code `/reload-plugins`.

## 6. Updates

In Claude Code sind Updates fremder Marketplaces standardmäßig aus. Empfehlen: `/plugin` →
Marketplaces → `outreach-plugins` → Auto-Update einschalten. Sonst `datenbeschaffung-update`.

## Abschluss

Kurz berichten: Umgebung, Modus (mit oder ohne DealSupply), DealSupply-Verbindung ja/nein
(Workspace, Anzahl Listen, Abrechnung), Apify-Zugang ja/nein/nicht nötig und über welchen Weg,
Apify-Plan (kostenlos oder bezahlt), Outscraper ja/nein/nicht nötig, aufgeräumte Kopien, Auto-Update ja/nein. Danach weiter
mit dem Einstieg `datenbeschaffung`.
