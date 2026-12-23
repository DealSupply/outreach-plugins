"""Der Autopilot-Skill: Rückfall ohne Werkzeuge, Zustimmung, Beträge und Schutz vor dem Überschreiben."""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / 'plugins' / 'outreach' / 'skills'
SKILL = (SKILLS / 'outreach-autopilot' / 'SKILL.md').read_text(encoding='utf-8')
WERKZEUGE = ('get_autopilot', 'set_up_autopilot', 'suggest_autopilot_search_order', 'start_autopilot_trial', 'switch_autopilot', 'answer_autopilot_proposal')
# AutopilotWaitingReason und AutopilotBlocker der App.
WARTEGRUENDE = ('setup_open', 'review_backlog', 'credits_exhausted', 'lead_limit', 'plan_missing', 'instantly_error', 'area_exhausted', 'prospect_unavailable', 'run_blocked', 'ai_blocked', 'pace_unknown', 'addresses_unconfirmed')
OFFENE_PUNKTE = ('feature_off', 'plan_missing', 'setup_open', 'sequence_missing', 'agent_unavailable', 'ai_blocked', 'no_instantly_link', 'no_instantly_connection', 'prospect_unavailable', 'email_finder_off', 'search_order_missing', 'max_area_missing', 'budget_missing', 'trial_missing')


def abschnitt(titel):
    teil = SKILL.split('\n' + titel + '\n', 1)[1]
    ebene = titel.split(' ')[0]
    return re.split(r'\n#{1,%d} ' % len(ebene), teil, maxsplit=1)[0]


class Autopilot(unittest.TestCase):
    def test_ohne_werkzeuge_wird_nichts_aufgerufen_und_nichts_nachgebaut(self):
        ohne = abschnitt('### Ohne Autopilot-Werkzeuge')
        for satz in ('kein Autopilot-Werkzeug aufrufen', '4.113.0', 'nicht freigeschaltet', 'nie nachbauen', '`outreach-leads-finden`', '`outreach-pipeline`'):
            self.assertIn(satz, ohne)
        self.assertIn('Entscheidend ist die Tool-Liste, nicht die Version', SKILL)
        self.assertNotIn('4.48', SKILL)

    def test_wegweiser_und_einrichtung_nennen_den_skill(self):
        self.assertIn('`outreach-autopilot`', (SKILLS / 'outreach' / 'SKILL.md').read_text(encoding='utf-8'))
        setup = (SKILLS / 'outreach-setup' / 'SKILL.md').read_text(encoding='utf-8')
        for werkzeug in WERKZEUGE:
            self.assertIn(f'`{werkzeug}`', setup)
            self.assertIn(werkzeug, SKILL)

    def test_jeder_wartegrund_und_jeder_offene_punkt_ist_erklaert(self):
        for grund in WARTEGRUENDE:
            self.assertIn(f'`{grund}`', abschnitt('### Er wartet'))
        for punkt in OFFENE_PUNKTE:
            self.assertIn(f'`{punkt}`', abschnitt('### 5. Einschalten'))

    def test_testlauf_nennt_alle_betraege_vor_dem_ja(self):
        vor_dem_start = abschnitt('### 4. Testlauf').split('2. `start_autopilot_trial(campaign_id)`')[0]
        for feld in ('trial.max_credits', 'trial.usual_credits', 'trial.usual_per_address_credits'):
            self.assertIn(feld, vor_dem_start)
        for hinweis in ('trial_few_results', 'trial_narrow_filter'):
            self.assertIn(hinweis, abschnitt('### 4. Testlauf'))

    def test_aenderungen_tragen_die_gelesene_revision(self):
        speichern = abschnitt('### 3. Speichern')
        for satz in ('search_order_revision', 'limits_revision', 'Nie einfach ohne Revision wiederholen', 'search_order_saved'):
            self.assertIn(satz, speichern)

    def test_direkt_nennt_ungepruefte_adressen_und_das_mindestbudget(self):
        speichern = abschnitt('### 3. Speichern')
        for satz in ('ungeprüfte und unsichere E-Mail-Adressen', 'only_deliverable=true', 'minimum_daily_credits', 'daily_budget_below_minimum', 'held_back', 'Was ein Mensch freigegeben hat, überträgt er nicht'):
            self.assertIn(satz, speichern)

    def test_mehr_ausgeben_braucht_ein_ja_auch_bei_laufendem_autopiloten(self):
        regeln = abschnitt('## Die drei Regeln')
        for satz in ('höheres Tagesbudget', 'größeres Gebiet', '`direct`', 'gibt es nichts abzuschalten'):
            self.assertIn(satz, regeln)

    def test_lead_limit_und_guthaben_sind_unterscheidbar(self):
        testlauf = abschnitt('### 4. Testlauf')
        for satz in ('`max_leads`', 'It needs … credits', '`credit_wallet_blocked`', '`trial.failure_code`'):
            self.assertIn(satz, testlauf)


if __name__ == '__main__':
    unittest.main()
