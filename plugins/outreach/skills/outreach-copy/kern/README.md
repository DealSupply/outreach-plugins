# Copy-Kern

Die software-freien Cold-Mail-Copy-Regeln für den Heartbeat-Skill ohne DealSupply:
Anatomie, Intro, Offer, Follow-ups, Betreff, Verbote, Selbstprüfung.

Für Kampagnen in DealSupply gilt allein der Wortlaut der App (`get_copy_rules`, siehe `outreach-copy`,
Abschnitt „Die Regeln aus der App“); kein Outreach-Skill liest diesen Kern als Regelquelle. Er bleibt nur
die Quelle für den Heartbeat-Skill, der ohne DealSupply arbeitet, und für das Prüfskript `check_copy.py`,
das `outreach-copy` als mechanische Hilfe nutzt.

| Datei | Inhalt |
|---|---|
| `copy-lehre.md` | die vollständige Copy-Lehre |
| `marketing-offer.md` | Offer-Karten A bis E, Tests, Offer-Bibliothek |
| `beispiele.md` | vollständige Sequenz und Entry Mails je Karte, zugleich Ausgabeformat |
| `check_copy.py` | Prüfskript für die mechanisch prüfbaren Regeln |

## Wer den Kern nutzt

- **Heartbeat-Skill `cold-mail-copy`** (Repo heartbeat-skills, Plugin `cold-mail-copy`): bekommt den
  Kern per `scripts/export-copy-kern.sh` als generierte Kopie unter `references/kern/` und
  `scripts/check_copy.py`.
- **`outreach-copy`** (dieser Skill): nutzt aus dem Kern nur `check_copy.py`. Seine Copy-Regeln liest er
  aus der App (`get_copy_rules`); `SKILL.md` und `references/copy-lehre.md` tragen keine eigene Fassung
  mehr (DS-399).

## Regeln ändern

1. Nur hier ändern, nie in der exportierten Kopie.
2. `python3 check_copy.py beispiele.md` muss ohne Fehler durchlaufen.
3. Export: `scripts/export-copy-kern.sh` (Ziel per `HEARTBEAT_SKILLS_PATH`, Standard
   `../heartbeat-skills`).
4. Abweichungen prüfen: `scripts/export-copy-kern.sh --check` (Exit-Code 1 bei Drift).
5. Eine Regel für Kampagnen in DealSupply ändert sich nur in der App (`CopywritingGuidelines`, über
   `get_copy_rules`), nicht hier und nicht in `outreach-copy`. Soll der Heartbeat-Skill dieselbe Änderung
   bekommen, sie hier nachziehen.
