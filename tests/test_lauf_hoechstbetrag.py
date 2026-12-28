"""Ein Server-Lauf startet nur mit dem Höchstbetrag, zu dem der Nutzer Ja gesagt hat (DS-860), auch auf Servern ohne das Feld."""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / 'plugins/outreach/skills'


def lies(pfad):
    return (SKILLS / pfad).read_text(encoding='utf-8')


class LaufMitHoechstbetrag(unittest.TestCase):
    def test_wer_den_hash_mitgibt_gibt_auch_den_betrag_mit(self):
        fehlt = []
        for datei in sorted(SKILLS.rglob('*.md')):
            for absatz in re.split(r'\n\s*\n|\n(?=\s*(?:[-|]|\d+\.) )', datei.read_text(encoding='utf-8')):
                start = re.search(r'start_lead_run', absatz) and re.search(r'quote_hash', absatz)
                if start and 'approved_max_credits' not in absatz:
                    fehlt.append(f'{datei.relative_to(SKILLS)}: {absatz.strip()[:90]}')
        self.assertEqual([], fehlt)

    def test_reihenfolge_angebot_betrag_ja_start(self):
        regel = self.regel()
        orte = [regel.index(wort) for wort in ('quote_lead_run', 'affordable_count', 'Ja abwarten', 'start_lead_run')]
        self.assertEqual(sorted(orte), orte)

    def test_server_ohne_das_feld(self):
        regel = self.regel()
        self.assertRegex(regel, r'Fehlt das Feld[^.]*: `max_credits`[^.]*nur `quote_hash`')
        self.assertIn('byok', regel)

    def test_nie_mehr_als_bestaetigt(self):
        self.assertRegex(self.regel(), r'Nie einen höheren Betrag')

    def test_ablehnung_ist_kein_ja(self):
        zeile = next(z for z in lies('outreach-pipeline/SKILL.md').splitlines() if '| `quote_required` |' in z)
        self.assertRegex(zeile, r'nichts gestartet')
        self.assertRegex(zeile, r'neues Ja')

    def test_fortsetzen_braucht_ein_eigenes_ja_und_beide_werte(self):
        absatz = next(z for z in lies('outreach-pipeline/SKILL.md').splitlines() if z.startswith('**Fortsetzen kostet'))
        orte = [absatz.index(wort) for wort in ('quote_lead_run(lead_run_id', 'affordable_count', 'Ja abwarten', 'an `resume_lead_run` mitgeben')]
        self.assertEqual(sorted(orte), orte)
        self.assertRegex(absatz, r'diesen Betrag und den `quote_hash` desselben Angebots an `resume_lead_run`')
        self.assertRegex(absatz, r'genau ein Fortsetzen')
        self.assertRegex(absatz, r'Nennt das Angebot das Feld nicht[^.]*weglassen')

    def test_jeder_fortsetzen_aufruf_nennt_beide_werte(self):
        for zeile in lies('outreach-pipeline/SKILL.md').splitlines():
            if re.search(r'`resume_lead_run\(', zeile):
                self.assertIn('approved_max_credits', zeile, zeile[:60])
                self.assertIn('quote_hash', zeile, zeile[:60])

    def test_verdecktes_guthaben_und_datenquellen(self):
        self.assertRegex(self.regel(), r'`agent_sources\.max_credits` als `approved_agent_sources_max_credits`')
        self.assertRegex(self.regel(), r'`credits_visible: false`[^.]*.*nicht starten')

    def test_erst_recherchieren_nimmt_den_betrag_des_neuen_angebots(self):
        for skill in ('outreach-pipeline', 'outreach-kampagne-aendern'):
            text = lies(f'{skill}/SKILL.md')
            self.assertNotRegex(text, r'research_first\.(quote_hash|approved_max_credits)', skill)
            self.assertRegex(text, r'von der obersten Ebene', skill)

    def test_eigener_schluessel_ohne_das_feld_nennt_die_power_ups(self):
        self.assertRegex(self.regel(), r'`own_ai_key: true`[^;]*`max_credits` 0[^;]*; dann `max_credits_per_lead` × `affordable_count`')

    def test_fortsetzen_nennt_den_ganzen_rest(self):
        absatz = next(z for z in lies('outreach-pipeline/SKILL.md').splitlines() if z.startswith('**Fortsetzen kostet'))
        self.assertRegex(absatz, r'erst nach einem Nachkauf')
        self.assertIn('with_work_credits', absatz)

    def regel(self):
        treffer = [z for z in lies('outreach-pipeline/SKILL.md').splitlines() if '**Höchstbetrag und Ja' in z]
        self.assertEqual(1, len(treffer))
        return treffer[0]


if __name__ == '__main__':
    unittest.main()
