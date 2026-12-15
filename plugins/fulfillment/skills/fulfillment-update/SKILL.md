---
name: fulfillment-update
description: Erklärt bei „Fulfillment aktualisieren“, „fulfillment updaten“ oder „neue Version des Fulfillment-Plugins“ das Update des Standardplugins. Persönliche mo-*-Skills getrennt mit fulfillment-skill-builder versionieren.
---

# Fulfillment aktualisieren

Nur den passenden Weg für die gewünschte Installation nennen. Vor einem ausdrücklich beauftragten Plugin-Update prüfen, ob persönliche Dateien, Profile oder lokale Änderungen betroffen wären. Bei Unsicherheit oder Konflikt stoppen. Keine anderen Plugins oder Profile nebenbei ändern.

**Persönliche Skills nie überschreiben.** `mo-*` und ihre Produktionsprofile außerhalb des Plugin-Ordners behalten. Für eine fachliche Änderung mit `fulfillment-skill-builder` eine neue Version separat erstellen, Unterschiede zeigen und mit zwei unterschiedlichen synthetischen Fällen prüfen. Die bisherige Version bleibt nutzbar. Installation oder Aktivierung nur als separater Auftrag. Ohne Dateizugriff beide Stände als getrennte Kopiervorlagen behandeln.

| Umgebung | Aktualisieren |
|---|---|
| Claude Code | `/plugin marketplace update outreach-plugins` (immer mit dem Namen). Zeigt `/plugin` → „Installed“ danach noch die alte Version: dort „Update now“ oder `claude plugin update fulfillment@outreach-plugins`. Dann `/reload-plugins` oder neue Sitzung |
| Claude App / claude.ai / Cowork | Customize → Plugins → Marketplace `outreach-plugins` → „Check for updates“ bzw. „Sync automatically“ |
| Codex | `codex plugin marketplace upgrade outreach-plugins`, danach neue Session |
| ChatGPT Desktop | App neu starten |
| Cursor & andere (Skills ohne Plugin) | Neue Kopie separat bereitstellen, vor jeder Installation Namen und Unterschiede prüfen |

Auto-Update nur für unveränderte Standardinstallationen ohne persönliche Dateien erwägen. Es gilt für den Marketplace und kann weitere Plugins betreffen.

- **Projekt-Scope:** Liegt das Plugin nur in einem Projekt, `claude plugin update fulfillment@outreach-plugins
  --scope project` in diesem Projekt ausführen.
- **Mehrere Profile:** Wer Claude Code mit mehreren Konfigurationsprofilen nutzt (eigene
  Konfigurationsordner, etwa über `CLAUDE_CONFIG_DIR`), hat in jedem Profil eigene Plugins. Nur das ausdrücklich gewählte Profil berücksichtigen.
- **Alte Quelle:** Das Repo hieß bis Oktober 2026 `RankM8/outreach-plugins`; GitHub leitet weiter.
  `claude plugin marketplace list` zeigt die Quelle. Bei Fehlern Ursache klären, nicht den Marketplace entfernen oder Plugins neu installieren.

## Was sich geändert hat

Die Änderungen stehen in `CHANGELOG.md` im Repo `DealSupply/outreach-plugins`. Nenne dem Nutzer die
Punkte seit seiner installierten Version, wenn er danach fragt.

## Wenn danach noch alte Skills auftauchen

Doppelte oder veraltete Skills stammen meist aus früheren `npx skills add`-Kopien →
`fulfillment-setup`, Schritt 6 (doppelte Kopien erkennen).
