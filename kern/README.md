# Copy-Kern

Die Cold-Mail-Copy-Regeln für den Heartbeat-Skill, der ohne DealSupply auskommt (einzelne Absätze
erklären, wie es in DealSupply ist):
Anatomie, Intro, Offer, Follow-ups, Betreff, Verbote, Selbstprüfung.

Der Kern liegt an der Wurzel des Repos und gehört zu keinem Plugin: Kein Kunde bekommt ihn mit
`outreach` ausgeliefert, und kein Outreach-Skill liest ihn. Für Kampagnen in DealSupply gilt allein der
Wortlaut der App (`get_copy_rules`, siehe `outreach-copy`, Abschnitt „Die Regeln aus der App“).

| Datei | Inhalt |
|---|---|
| `copy-lehre.md` | die vollständige Copy-Lehre |
| `marketing-offer.md` | Offer-Karten A bis E, Tests, Offer-Bibliothek |
| `beispiele.md` | vollständige Sequenz und Entry Mails für die Karten A, B, C und E, zugleich Ausgabeformat |
| `check_copy.py` | Prüfskript für die mechanisch prüfbaren Regeln |
| `test_check_copy.py` | Tests des Prüfskripts, auch gegen `beispiel-sequenz.md` aus `outreach-copy` |

## Wer den Kern nutzt

- **Heartbeat-Skill `cold-mail-copy`** (Repo heartbeat-skills, Plugin `cold-mail-copy`): bekommt den
  Kern per `scripts/export-copy-kern.sh` als generierte Kopie unter `references/kern/` und
  `scripts/check_copy.py`.
- Sonst niemand. `outreach-copy` liest seine Copy-Regeln aus der App und nutzt auch das Prüfskript nicht mehr.

## Regeln ändern

1. Nur hier ändern, nie in der exportierten Kopie.
2. `python3 -I kern/test_check_copy.py` und `python3 kern/check_copy.py kern/beispiele.md` müssen ohne
   Fehler durchlaufen.
3. Export: `scripts/export-copy-kern.sh` (Ziel per `HEARTBEAT_SKILLS_PATH`, Standard
   `../heartbeat-skills`).
4. Abweichungen prüfen: `scripts/export-copy-kern.sh --check` (Exit-Code 1 bei Drift).
5. Eine Regel für Kampagnen in DealSupply ändert sich nur in der App (`CopywritingGuidelines`, über
   `get_copy_rules`), nicht hier und nicht in `outreach-copy`. Soll der Heartbeat-Skill dieselbe Änderung
   bekommen, sie hier nachziehen.
