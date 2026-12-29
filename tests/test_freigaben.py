"""Kaufgrenzen und Gegenfälle der Kundenanleitungen, ohne Konto oder Netz."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/outreach/skills'
REF = SKILLS / 'outreach-data/references'
TOOLS = json.loads((ROOT / 'tests/vertrag_mcp.json').read_text(encoding='utf-8'))['werkzeuge']


class Freigaben(unittest.TestCase):
    def test_vorschau_ist_kein_kauf(self):
        text = (REF / 'rezepte.md').read_text(encoding='utf-8').split('## Firmensuche:')[1].split('\n## ')[0]
        for wort in ('free_preview_only', 'can_fetch: false', 'tell_the_user', 'credits_held', 'quote_changed',
                     'credits.search', 'credits.total', 'is_at_most', 'request_id', 'angefangenem Paket'):
            self.assertIn(wort, text)
        for tool in ('preview_company_search', 'quote_company_fetch', 'fetch_companies'):
            self.assertIn(tool, TOOLS)
        self.assertEqual(set(TOOLS['fetch_companies']['pflicht']), {'quote_hash', 'credits', 'request_id'})
        self.assertNotIn('approved_max_credits', TOOLS['fetch_companies']['eingaben'])
        self.assertIn('companies', TOOLS['quote_company_fetch']['eingaben'])
        self.assertNotIn('500 Firmen', text)

    def test_teilmenge_und_pause_haben_einen_eigenen_betrag(self):
        text = (REF / 'verarbeitung.md').read_text(encoding='utf-8')
        for feld in ('leads', 'approved_max_credits'):
            self.assertIn(feld, TOOLS['start_table_fill']['eingaben'])
        self.assertIn('approved_max_credits', TOOLS['control_table_fill']['eingaben'])
        for wort in ('left.max_credits', 'neue Ja', 'price_steps', 'test.max_credits', 'nothing_found'):
            self.assertIn(wort, text)
        tabelle = (REF / 'tabellen.md').read_text(encoding='utf-8')
        for wort in ('present', 'use_as', 'miss_costs', 'test_leads', 'approved_max_credits'):
            self.assertIn(wort, tabelle)
        self.assertNotIn('je gesuchtem Lead, auch ohne Treffer', tabelle)

    def test_kein_zweiter_kauf_bei_offenem_auftrag(self):
        text = (REF / 'datenkatalog.md').read_text(encoding='utf-8')
        self.assertIn('schliessend', text)
        self.assertIn('nicht neu bestellen', text)
        self.assertNotIn('noch einmal, dann kostenlos', text)

    def test_wirkung_vor_freigabe(self):
        for skill, felder in {'outreach': ('starts_call_list', 'confirm_close_handover', 'trial.max_credits'),
                              'outreach-launch': ('transfers_waiting', 'tell_before_the_yes'),
                              'outreach-personensuche': ('ambiguous_places', 'dropped_exclusions', 'per_second_stage_address'),
                              'outreach-pipeline': ('edited_mails_count', 'regenerate_edited_emails', 'not_in_offer'),
                              'outreach-generate': ('mail_edited_by_hand', 'replace_edited_mail')}.items():
            text = (SKILLS / skill / 'SKILL.md').read_text(encoding='utf-8')
            for feld in felder:
                self.assertIn(feld, text, skill)

    def test_kontaktpreis_nur_die_betroffene_pruefung_ruht(self):
        for skill in ('outreach', 'outreach-pipeline'):
            text = (SKILLS / skill / 'SKILL.md').read_text(encoding='utf-8')
            self.assertIn('over_amount_in', text)
        text = (REF / 'verarbeitung.md').read_text(encoding='utf-8')
        for wort in ('teurer als vereinbart', 'nur die Adressprüfung', 'auch wenn', 'laufende Läufe',
                     'agreed_credits_per_lead', 'max_credits_per_lead', 'ausdrücklichen Ja', 'stage', 'power_up_price_changed'):
            self.assertIn(wort, text)
