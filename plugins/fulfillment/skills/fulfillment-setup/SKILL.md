---
name: fulfillment-setup
description: Prüft auf Wunsch die Voraussetzungen bei „Fulfillment einrichten“, „Demos einrichten“, „Netlify verbinden“, „RankM8 verbinden“ oder „funktioniert mein Fulfillment?“. Nur lesende Prüfung, keine automatische Installation persönlicher Skills oder Bereinigung.
---

# Fulfillment einrichten

Nur die ausdrücklich gewünschten Verbindungen prüfen. Für lokale Muster reichen Gespräch und Textausgabe, ohne Konto, Dateisystem oder Zusatzplugin. Die folgenden Einrichtungswege nur erklären, nichts installieren oder kostenpflichtig starten. Bei echten Antworten ist `outreach-inbox` der erste Schritt, nicht diese Verbindungsprüfung.

## 1. Umgebung erkennen

Claude Code (Shell und Dateisystem), Claude App / claude.ai / Cowork (keine Shell), ChatGPT
Desktop / Codex oder ein anderes KI-Werkzeug. In einem Satz nennen; was je Umgebung geht, steht in
`../fulfillment-referenzen/references/umgebungen.md`.

**Nur das lokale Videostudio gewünscht?** Direkt zu [demo-video](../demo-video/SKILL.md) und dort den Download der Vorabversion zeigen. Keine Kampagnen, Postfächer oder anderen Verbindungen prüfen. Das Studio ist ein eigenes Paket und wird beim Plugin-Update nicht installiert.

## 2. Outreach-Verbindung prüfen

- `list_campaigns` aufrufen (nur lesend).
  - **Antwort kommt:** Verbindung steht, Anzahl der Kampagnen nennen. Gibt es `list_workspaces` und
    mehr als einen Workspace, sie kurz nennen (Name, Rolle); `list_campaigns`
    zählt ohne `workspace` nur den Standard-Workspace. Vor einem echten Fall mit dem Nutzer klären, welcher gilt.
  - **Kein Outreach-Tool:** Die Verbindung ist optional. Für einen echten Fall anhand einer knappen Übersicht des Nutzers auswählen und den gesendeten Wortlaut samt aktueller Antwort erfragen. Keine automatische Speicherung.
- Ein Schreibrecht für `bulk_set_lead_attributes` ist für Vorschauen unnötig. Nie testweise schreiben.

## 3. Optionale Plugins im selben Marketplace

| Plugin | Zweck | Ohne Plugin |
|---|---|---|
| `outreach` | Übersicht mit `outreach-inbox`, Vorlagen, Copy-Regeln | Gespräch und belegter Verlauf, ohne App-Regeln nur fachliches Briefing |
| `datenbeschaffung` | Quellen für `demo-leadliste` | bereitgestellte öffentliche Firmendaten, kein Import |

## 4. Netlify (für das Veröffentlichen)

Frage: „Hast du ein Netlify-Konto?“ Ohne Konto werden Demos nach einer Stunde entfernt
(`../fulfillment-referenzen/references/netlify.md`).

- **Kein Konto:** auf netlify.com anlegen lassen. Der Gratisplan reicht für etwa 20
  Veröffentlichungen im Monat; bei mehr Demos den Personal-Plan erwähnen (`netlify.md`).
- **Connector (optional, empfohlen in claude.ai und Claude Code):** Netlify-Tools vorhanden? Wenn
  nein: claude.ai/App → Customize → Connectors → Netlify; Claude Code →
  `claude mcp add --transport http netlify https://netlify-mcp.netlify.app/mcp`, dann `/mcp`.
- **Ohne Connector:** Netlify Drop (Drag & Drop) reicht völlig.

## 5. RankM8 (optional, für `demo-seo`)

Nur nötig für Suchbegriffe, Positionen und lokale Suche. Erkennbar an den Tools `domain_keywords`
und `serp_search`. `quick_check` ist eine Messung, kein Veröffentlichungsauftrag. `share_quick_check` erzeugt einen zugänglichen Link und gehört nicht zur Einrichtung oder Vorschau.

- **Kein RankM8-Konto:** `demo-seo` liefert dann nur die Bausteine ohne Messdaten (Titel,
  KI-Suchmaschinen). Ein Konto gibt es auf rankm8.com.
- **Konto vorhanden, Tools fehlen:** Verbindung hinzufügen.
  - claude.ai / App: Customize → Connectors → eigenen Connector hinzufügen → Adresse
    `https://app.rankm8.com/_mcp/v1` → anmelden.
  - Claude Code: `claude mcp add --transport http rankm8 https://app.rankm8.com/_mcp/v1`, dann `/mcp`.
- Prüfen ohne Kosten: `list_projects` aufrufen. Antwort kommt = verbunden.

## 6. Doppelte Skill-Kopien erkennen

Frühere Installationen können als Kopien in `~/.claude/skills/`, `~/.agents/skills/`, `~/.codex/skills/` oder `.claude/skills/` im Projekt liegen. Bei Bedarf nur die betroffenen Namen und Unterschiede zeigen. Keine Kopien löschen oder überschreiben. Persönliche `mo-*`-Skills und Produktionsprofile gehören getrennt vom aktualisierbaren Plugin in einen eigenen Bereich. Skillbau und Installation sind getrennte Aufträge.

## 7. Updates

In Claude Code sind Updates fremder Marketplaces standardmäßig aus. Empfehlen: `/plugin` →
Marketplaces → `outreach-plugins` → Auto-Update einschalten. Sonst `fulfillment-update`.

## Abschluss

Kurz berichten, welche gewünschten Wege verfügbar sind, was ungeprüft blieb und wie der Nutzer ohne fehlende Werkzeuge weiterarbeiten kann. Keine anschließende Produktion oder Installation starten.
