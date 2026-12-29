"""Kundenanleitungen zu Tabellen, Telefon und Wiederholungen. Nur lokale Texte."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/outreach/skills'
REF = SKILLS / 'outreach-data/references'
TOOLS = json.loads((ROOT / 'tests/vertrag_mcp.json').read_text(encoding='utf-8'))['werkzeuge']


def skill(name):
    return (SKILLS / ('outreach-' + name) / 'SKILL.md').read_text(encoding='utf-8')


class ZweitesPaket(unittest.TestCase):
    def test_anruf_nie_aus_dem_rohwert(self):
        for name in ('export', 'lists', 'close', 'leads-finden', 'data'):
            with self.subTest(name=name):
                text = skill(name)
                self.assertIn('`dial`', text)
                self.assertIn('kein Anruf', text)
        self.assertNotIn('Für das Nachtelefonieren hilft das beim Sortieren', skill('export'))
        self.assertNotIn('im CSV die letzten Spalten', skill('lists'))
        self.assertIn('no_call', skill('leads-finden'))
        self.assertIn('callNote', skill('lists'))
        self.assertIn('noCall', skill('close'))

    def test_feste_adresse_und_person(self):
        text = (REF / 'tabellen.md').read_text(encoding='utf-8')
        self.assertNotIn('"column": "Notiz alt"', text)
        for word in ('`contact:role`', '`person`', 'nur leeren', '`dial_in_details`', '`no_call`', '`call_note`', '`in_all`'):
            self.assertIn(word, text)
        delete = next(line for line in text.splitlines() if '"delete":' in line)
        self.assertIn('"column": "field:', delete)
        self.assertIn('"confirm": true', delete)
        self.assertIn('confirm', TOOLS['undo_table_change']['eingaben'])

    def test_erneute_arbeit_nur_nach_wahl(self):
        text = skill('pipeline')
        for flag, count in [('regenerate_rejected_emails', 'rejected_mails_count'), ('retry_without_result', 'without_result_count')]:
            self.assertIn(count, text)
            self.assertIn(flag + '=true', text)
            for tool in ('quote_lead_run', 'start_lead_run'):
                self.assertIn(flag, TOOLS[tool]['eingaben'])
        self.assertIn('trotzdem Credits kosten', text)
        self.assertIn('nicht mit `lead_run_id`', text)

    def test_nur_abgelehnte_aus_einer_ansicht(self):
        text = skill('pipeline')
        self.assertNotIn('Bei Auswahl per Filter allein für abgelehnte Mails', text)
        regel = next(z for z in text.splitlines() if 'campaign.mail_status' in z and 'rejected' in z)
        for wort in ('select_by_filter=true', 'campaign_status', 'filter', 'view_id', 'lead_ids', 'nur `email`'):
            self.assertIn(wort, regel)

    def test_deckel_ist_keine_freigabe(self):
        text = (REF / 'tabellen.md').read_text(encoding='utf-8')
        self.assertNotIn('ohne Ja höchstens', text)
        regel = next(z for z in text.splitlines() if '`max_credits_per_lead`' in z)
        self.assertIn('Preis nennen', regel)
        self.assertIn('Ja abwarten', regel)

    def test_leeren_und_ruecknahme_koennen_sofort_wirken(self):
        text = (REF / 'tabellen.md').read_text(encoding='utf-8')
        self.assertNotIn('Falsches leerst du', text)
        self.assertIn('Vor dem Leeren immer fragen', text)
        self.assertIn('`expected`', text)
        regel = next(z for z in text.splitlines() if '`undo_table_change`' in z and '`change_id`' in z)
        self.assertLess(regel.index('Ja'), regel.index('`undo_table_change`'))
        self.assertIn('sofort', regel)
        self.assertIn('`cells`', regel)

    def test_versatz_mailwirkung_export_und_profil(self):
        text = (REF / 'grenzen.md').read_text(encoding='utf-8')
        self.assertIn('`offset` 0', text)
        self.assertIn('`offset` 7', text)
        for name in ('failed', 'expired', 'export_not_found', 'pending', 'ready'):
            self.assertIn(f'`{name}`', text)
        self.assertIn('`approved_mails`', text)
        self.assertIn('`mail_notice`', text)
        self.assertIn('`mails_affected`', text)
        regel = next(z for z in (REF / 'datenkatalog.md').read_text(encoding='utf-8').splitlines() if 'hinweis_zuordnung' in z)
        self.assertIn('vor dem Ergebnis', regel)

    def test_loeschen_ist_nicht_aus_der_liste_nehmen(self):
        text = skill('lists')
        self.assertNotIn('Kein Bulk-Löschen', text)
        self.assertIn('`delete_leads`', text)
        self.assertIn('`remove_table_rows`', text)
        self.assertIn('`confirm_delete=true`', text)

    def test_beide_einstiege_bestaetigen_nur_die_gezeigte_vorschau(self):
        haupt = (SKILLS / 'outreach/SKILL.md').read_text(encoding='utf-8')
        eintrag = next(z for z in haupt.splitlines() if 'delete_leads(lead_ids)' in z)
        listen = skill('lists').split('**Endgültig aus dem Konto löschen:**')[1].split('**Beispiel:')[0]
        for name, text in [('outreach', eintrag), ('outreach-lists', listen)]:
            with self.subTest(name=name):
                for feld in ('Warnung', 'deletable_ids', 'kept_do_not_contact_ids', 'kept_running_ids',
                             'not_found', 'cancelled_jobs', 'dieselben IDs', '`confirmation_id`'):
                    self.assertIn(feld, text)
                self.assertLess(text.index('ohne `confirm_delete`'), text.index('ausdrücklichem Ja'))
                self.assertLess(text.index('ausdrücklichem Ja'), text.index('`confirm_delete=true`'))
                self.assertIn('neues Ja', text.split('`preview`')[1])
                self.assertIn('`already_confirmed` nicht wiederholen', text)
                self.assertIn('Fehlt die Kennung' if name == 'outreach' else 'Fehlt sie', text)
                self.assertIn('App verweisen', text)
                self.assertNotIn('bindet die Löschung nicht', text)
        self.assertIn('confirmation_id', TOOLS['delete_leads']['eingaben'])
        regel = skill('lists').split('## Löschregeln')[1].split('## Typische Abläufe')[0]
        self.assertIn('`delete_leads=true`', regel)
        self.assertNotIn('confirmation_id', regel)

    def test_ende_eines_jobs_erweitert_nicht_die_bestaetigte_loeschung(self):
        text = skill('lists').split('## Grenzen (ehrlich benennen)')[1]
        beispiel = text.split('**Beispiel: B wird vor dem Ja fertig.**')[1].split('\n\n')[0]
        schritte = [json.loads(teil) for teil in beispiel.split('`')[1::2] if teil.startswith('{')]
        self.assertEqual(schritte, [{'lead_ids': [41, 42]}, {'lead_ids': [41]},
                                    {'lead_ids': [41], 'confirm_delete': True, 'confirmation_id': 'del_nur_41'}])
        self.assertLess(beispiel.index('neue Vorschau'), beispiel.index('neues Ja'))
        self.assertLess(beispiel.index('neues Ja'), beispiel.index('confirm_delete'))

    def test_einstiege_ohne_feste_produkt_oder_modellnamen(self):
        for name in ('pipeline', 'lists', 'export'):
            for zeile in skill(name).splitlines():
                if zeile.startswith(('description:', '> **Live-Ansicht', 'Das MCP-Tool `start_lead_run`', '   - Ohne Shell')):
                    self.assertNotRegex(zeile, r'Claude|ChatGPT|Codex|Luna|Ember|claude\.ai')

    def test_private_werte_und_begrenztes_holen(self):
        text = (REF / 'grenzen.md').read_text(encoding='utf-8')
        for name in ('private_columns', 'unchecked_columns', 'with_private', 'private_in_file'):
            self.assertIn(name, text)
        self.assertIn('with_private', TOOLS['get_table']['eingaben'])
        for name in ('too_many_at_once', 'with_maps', 'nicht aufteilen'):
            self.assertIn(name, (REF / 'rezepte.md').read_text(encoding='utf-8'))
        self.assertIn('with_maps', TOOLS['fetch_companies']['eingaben'])
        for name in ('run_power_up', 'quote_company_search'):
            self.assertNotIn('quote_hash', TOOLS[name]['eingaben'])
