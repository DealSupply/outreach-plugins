"""Prüft die lokale Weiche und die Regeln in beiden Textpfaden, ohne Kontozugriff."""
import itertools
from pathlib import Path
import runpy
import unittest


OUTREACH = Path(__file__).resolve().parents[1] / 'plugins' / 'outreach'
CAMPAIGN = OUTREACH / 'skills/outreach-campaign'
HELPER = runpy.run_path(str(CAMPAIGN / 'scripts/setup_route.py'))
TOOLS = ('start_campaign_setup', 'get_campaign_setup', 'update_campaign_setup',
         'read_setup_website', 'suggest_setup_openers', 'generate_campaign_setup')
BASE = ('campaign_part_edit', 'edit_lock', 'change_preview', 'way_out', 'stale_leads',
        'campaign_manage', 'lead_mails', 'variant_edit', 'sequence_edit',
        'instantly_status', 'instantly_link', 'instantly_transfer')


def entscheiden(**werte):
    kontext = dict(intent='new', tools=[*TOOLS, 'release_campaign'],
                   features=[*BASE, 'campaign_setup'], can_read=True, can_write=True, workspace_ok=True)
    return HELPER['route'](**{**kontext, **werte})


def fortsetzen(**werte):
    stand = dict(intent='resume', campaign_id=123, setup_path='assistant', setup_state='open')
    return entscheiden(**{**stand, **werte})


class Einrichtung(unittest.TestCase):
    def test_alle_128_kombinationen_von_merkmal_und_werkzeugen(self):
        self.assertEqual(set(TOOLS), HELPER['REQUIRED'])
        for aktiv in [False, True]:
            for n in range(7):
                for kombination in itertools.combinations(TOOLS, n):
                    with self.subTest(aktiv=aktiv, sichtbar=kombination):
                        optionen = dict(features=[*BASE, 'campaign_setup'] if aktiv else BASE,
                                        tools=[*kombination, 'release_campaign', 'quote_signal_search'])
                        komplett = aktiv and n == 6
                        self.assertEqual(entscheiden(**optionen), 'offer_start' if komplett else 'blueprint')
                        self.assertEqual(fortsetzen(**optionen), 'read_same_id' if komplett else 'app_only')

    def test_signale_sind_keine_einrichtung(self):
        self.assertEqual(entscheiden(features=BASE, tools=['start_signal_search','get_campaign_part']), 'blueprint')
        self.assertEqual(entscheiden(features=None), 'blueprint')
        self.assertEqual(entscheiden(tools=None), 'blueprint')
        self.assertEqual(entscheiden(intent='local', tools=[], features=[], can_read=False), 'briefing')

    def test_nie_an_berechtigungen_vorbei(self):
        for variante in [dict(can_read=False), dict(workspace_ok=False), dict(workspace_matches=False),
                         dict(error='insufficient_scope'), dict(error='workspace_read_only'),
                         dict(error='access_denied'), dict(error='workspace_mismatch'), dict(error='campaign_not_found')]:
            with self.subTest(fall=variante):
                self.assertEqual(entscheiden(**variante), 'stop_access')
                self.assertEqual(fortsetzen(**variante), 'stop_access')
        self.assertEqual(entscheiden(can_write=False, tools=[]), 'read_only')
        self.assertEqual(fortsetzen(can_write=False, ready=True), 'read_only')

    def test_wiedereinstieg_und_konkurrierende_wege(self):
        self.assertEqual(entscheiden(intent='custom'), 'blueprint')
        self.assertEqual(entscheiden(intent='resume'), 'check_existing')
        self.assertEqual(entscheiden(intent='named', campaign_id=42, setup_path='ai'), 'named_blueprint')
        self.assertEqual(fortsetzen(intent='named'), 'read_same_id')
        self.assertEqual(fortsetzen(intent='new'), 'read_same_id')
        self.assertEqual(fortsetzen(missing=['region']), 'ask_missing')
        self.assertEqual(fortsetzen(setup_state='released'), 'existing_only')
        self.assertEqual(fortsetzen(error='released'), 'existing_only')
        self.assertEqual(fortsetzen(campaign_id=0), 'check_existing')
        self.assertEqual(entscheiden(intent='change', campaign_id=42), 'existing_only')

    def test_unbekanntes_startergebnis_und_abbruch(self):
        self.assertEqual(entscheiden(start_unclear=True), 'check_existing')
        self.assertEqual(entscheiden(error='station_disabled'), 'check_existing')
        self.assertEqual(fortsetzen(error='setup_not_found'), 'check_existing')
        self.assertEqual(fortsetzen(error='station_disabled'), 'check_existing')
        self.assertEqual(fortsetzen(error='setup_not_found', setup_path=None), 'existing_only')
        for grund in ('insufficient_credits', 'hand_edited', 'confirm_pushed_sequence_change', 'variants_transferred', 'timeout'):
            self.assertEqual(fortsetzen(error=grund), 'stop_error')

    def test_keine_zweite_erzeugung_oder_stille_freigabe(self):
        self.assertEqual(fortsetzen(active=True), 'wait')
        self.assertEqual(fortsetzen(error='generation_running'), 'wait')
        self.assertEqual(fortsetzen(missing=[]), 'read_same_id')
        self.assertEqual(fortsetzen(missing=[], generated=False), 'offer_generation')
        self.assertEqual(fortsetzen(missing=[], active=None, generated=False), 'read_same_id')
        self.assertEqual(fortsetzen(generation_failed=True, missing=[]), 'review_errors')
        self.assertEqual(fortsetzen(generated=True, missing=[]), 'review_errors')
        self.assertEqual(fortsetzen(generated=True, missing=[], ready=True), 'offer_release')
        self.assertEqual(fortsetzen(generated=True, missing=[], ready=True, tools=TOOLS), 'app_only')
        self.assertEqual(fortsetzen(missing=[], ready=True), 'read_same_id')

    def test_einrichtungsdoku_bleibt_konsistent(self):
        einstieg = (CAMPAIGN / 'SKILL.md').read_text()
        referenz = (CAMPAIGN / 'references/einrichtung.md').read_text()
        for tool in TOOLS:
            self.assertIn(tool, einstieg)
            self.assertIn(tool, referenz)
        self.assertIn('campaign_setup', einstieg)
        self.assertIn('Die Versionsnummer allein genügt nie', einstieg)
        self.assertIn('Kein Vorab-Flag', referenz)
        self.assertIn('credits', referenz)
        self.assertIn('release.ready=true', referenz)
        self.assertNotIn('ab MCP 4.69.0 über die Einrichtung', einstieg)


class Intro(unittest.TestCase):
    def test_planfelder_und_schluss_in_beiden_wegen(self):
        for pfad in ['agents/lead-agent.md', 'agents/verify-agent.md',
                     'skills/outreach-generate/SKILL.md', 'skills/outreach-verify/SKILL.md']:
            with self.subTest(pfad=pfad):
                anleitung = (OUTREACH / pfad).read_text()
                for begriff in ('__kandidaten', '__ausschluss', '__wahl', 'FOLGESATZ', 'Hauptvariante A', 'kein_abschluss'):
                    self.assertIn(begriff, anleitung)
                self.assertIn('optional', anleitung.lower())

    def test_aktuelle_und_aeltere_prompts(self):
        anleitung = (OUTREACH/'agents/verify-agent.md').read_text()
        for ausdruck in ('HARD LIMITS', 'INTRO TAGS', 'FOLLOW-UP SENTENCE', 'INTRO-VARIANTEN UND TAGS', 'copy-regeln-fehlen'):
            self.assertIn(ausdruck, anleitung)
        self.assertIn('keinen festen Schluss', anleitung)
        self.assertIn('keinen leeren Rückfall', (OUTREACH/'agents/lead-agent.md').read_text())


if __name__ == '__main__':
    unittest.main()
