"""Prüft die Anleitung gegen die Werkzeuge der App (vertrag_mcp.json), ohne Netz, Konto oder Kauf.

Schlägt eine Prüfung hier fehl, nennt der Skill etwas, das der Server nicht kennt, oder die Vertragsdatei ist alt.
Neu erzeugen: python3 scripts/vertrag-erzeugen.py <Antwort auf tools/list> --server <Version>
"""
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/outreach/skills'
DATA = SKILLS / 'outreach-data'
REF = DATA / 'references'
VERTRAG = json.loads((ROOT / 'tests/vertrag_mcp.json').read_text(encoding='utf-8'))
WERKZEUGE = VERTRAG['werkzeuge']
# Werkzeuge einer früheren Fassung. Kein Server kennt sie.
ALT = ('lead_table', 'count_sources', 'not_entered')

_spec = importlib.util.spec_from_file_location('vertrag_erzeugen', ROOT / 'scripts/vertrag-erzeugen.py')
ERZEUGER = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ERZEUGER)


def skill(name):
    return (SKILLS / name / 'SKILL.md').read_text(encoding='utf-8')


def aufrufe():
    return [(datei, aufruf) for datei, text in ERZEUGER.texte().items() for aufruf in ERZEUGER.beispiele(text)]


class Vertrag(unittest.TestCase):
    def test_jedes_genannte_werkzeug_und_feld_gibt_es(self):
        bekannt = {*WERKZEUGE, *VERTRAG['felder'], *VERTRAG['nur_in_antworten'], *VERTRAG['angekuendigt']}
        fehlt = {datei: sorted(ERZEUGER.genannt(text) - bekannt) for datei, text in ERZEUGER.texte().items()}
        self.assertEqual({datei: namen for datei, namen in fehlt.items() if namen}, {})

    def test_angekuendigtes_steht_nie_ohne_ersatz_da(self):
        self.assertEqual(set(VERTRAG['angekuendigt']) & set(WERKZEUGE), set(), 'Ist es da, gehört es zu den Werkzeugen.')
        for datei, text in ERZEUGER.texte().items():
            for zeile in text.splitlines():
                if any(f'`{name}`' in zeile for name in VERTRAG['angekuendigt']):
                    self.assertRegex(zeile, r'[Ff]ehlt es', datei)

    def test_vertrag_fuehrt_nichts_mehr_was_niemand_nennt(self):
        genannt = set().union(*(ERZEUGER.genannt(text) for text in ERZEUGER.texte().values()))
        self.assertLessEqual({*WERKZEUGE, *VERTRAG['felder'], *VERTRAG['nur_in_antworten']}, genannt)

    def test_jeder_beispielaufruf_hat_gueltige_eingaben(self):
        gesehen = set()
        for datei, aufruf in aufrufe():
            with self.subTest(datei=datei, tool=aufruf['tool']):
                self.assertEqual(set(aufruf), {'tool', 'arguments'})
                self.assertIn(aufruf['tool'], WERKZEUGE)
                self.assertLessEqual(set(aufruf['arguments']), set(WERKZEUGE[aufruf['tool']]['eingaben']))
                self.assertLessEqual(set(WERKZEUGE[aufruf['tool']]['pflicht']), set(aufruf['arguments']))
                gesehen.add(aufruf['tool'])
        self.assertLessEqual({'get_table', 'quote_table_fill', 'start_table_fill', 'add_table_rows', 'write_table_cells',
                              'export_table', 'open_data_order', 'run_data_tool', 'import_data_rows', 'apply_data_tool'}, gesehen)

    def test_keine_werkzeuge_frueherer_fassungen(self):
        for datei in [*ROOT.glob('*.md'), *(ROOT / 'plugins').rglob('*.md')]:
            text = datei.read_text(encoding='utf-8')
            for name in ALT:
                self.assertNotIn(name, text, datei.as_posix())

    def test_auswahl_steht_in_jedem_aufruf_der_leads_trifft(self):
        for datei, aufruf in aufrufe():
            if aufruf['tool'] in ('quote_table_fill', 'export_table', 'apply_data_tool'):
                with self.subTest(datei=datei, tool=aufruf['tool']):
                    self.assertRegex(aufruf['arguments']['table'], r'^(all|list:\d+|campaign:\d+)$')
                    self.assertEqual(len({'lead_ids', 'filter', 'all'} & set(aufruf['arguments']['selection'])), 1)

    def test_ja_im_chat_bindet_auftrag_und_betrag(self):
        vorschlag, ja = [a['arguments'] for _, a in aufrufe() if a['tool'] == 'open_data_order']
        self.assertLessEqual({'purpose', 'max_credits'}, set(vorschlag))
        self.assertEqual(set(ja), {'order_id', 'approved_max_credits'})
        self.assertEqual(ja['approved_max_credits'], vorschlag['max_credits'])

    def test_ein_ja_deckt_ein_spaeteres_angebot_nur_bis_zum_genannten_betrag(self):
        for wort in ('eigener Zweck, höchstens wie viele Leads samt Ersatz, eigener Höchstbetrag', 'ein nicht genannter Ersatz', 'in allen drei Punkten darin liegt', 'zweiter Versuch, mehr Leads'):
            self.assertIn(wort, skill('outreach-data'))
        tabelle = (REF / 'tabellen.md').read_text(encoding='utf-8')
        for wort in ('in allen dreien darin liegt', 'ein anderer Lead, auch zum gleichen Preis', 'Probe und Rest eines Angebots sind ein Start', 'Für das neue Angebot gilt dieselbe Prüfung'):
            self.assertIn(wort, tabelle)

    def test_suche_nach_aehnlichen_firmen_nennt_zuerst_den_preis(self):
        text = skill('outreach-aehnliche-firmen')
        self.assertIn('max_credits', WERKZEUGE['find_similar_companies']['eingaben'])
        self.assertIn('quote_hash', WERKZEUGE['find_similar_companies']['eingaben'])
        for wort in ('eine neue Suche kostet, auch ohne Treffer', '`confirm_price`', 'immer erst ohne `max_credits`',
                     'der `quote_hash` von dort', 'Das Ja gilt nur für diese Beispiele in diesem Workspace'):
            self.assertIn(wort, text)

    def test_vertragsdatei_nennt_nichts_internes(self):
        text = (ROOT / 'tests/vertrag_mcp.json').read_text(encoding='utf-8')
        self.assertEqual(set(VERTRAG), {'server', 'faehigkeiten', 'werkzeuge', 'felder', 'nur_in_antworten', 'angekuendigt'})
        self.assertNotRegex(text, r'(?i)https?:|[\\/]')


class Verfuegbarkeit(unittest.TestCase):
    def test_haengt_an_der_werkzeugliste(self):
        text = skill('outreach-data').split('## Schritt 0:')[1].split('## Schritt 1:')[0]
        for name in ('get_table', 'quote_table_fill', 'quote_prospect_search', 'find_companies', 'create_people_search',
                     'find_similar_companies', 'quote_signal_search', 'search_data_tools', 'byok'):
            self.assertIn(name, text)

    def test_ausgeschaltete_suchen_werden_nicht_versprochen(self):
        schritt = skill('outreach-data').split('## Schritt 7:')[1].split('## Schritt 8:')[0]
        for zeile in schritt.splitlines():
            if 'Suche „' in zeile:
                self.assertIn('wenn das Angebot sie nennt', zeile)
        tabelle = (REF / 'tabellen.md').read_text(encoding='utf-8')
        self.assertIn('Fehlt dort eine Suche, zuerst `unavailable` lesen', tabelle)
        for zeile in [z for t in ERZEUGER.texte().values() for z in t.splitlines() if 'set_agent_source' in z]:
            self.assertIn('in deiner Werkzeugliste', zeile)


    def test_konto_ohne_credits_hoert_was_noch_geht(self):
        text = (REF / 'grenzen.md').read_text(encoding='utf-8')
        teil = text.split('## Konto mit eigenem KI-Schlüssel')[1].split('\n## ')[0]
        for begriff in ('`outreach-import`', '„Websites prüfen“ ist kostenlos', 'zum Telefonieren', 'auch für `find_companies`'):
            self.assertIn(begriff, teil)

    def test_ohne_tabelle_und_katalog_bleibt_ein_weg(self):
        text = (REF / 'grenzen.md').read_text(encoding='utf-8')
        weg = text.split('## Ohne gemeinsame Tabelle')[1].split('\n## ')[0]
        neu = {'get_table_changes', 'write_table_cells', 'edit_table', 'quote_table_fill', 'start_table_fill',
               'export_table', 'search_data_tools', 'run_data_tool', 'open_data_order', 'apply_data_tool'}
        self.assertEqual(ERZEUGER.genannt(weg) & neu, set(), 'Der Ersatz darf nichts brauchen, was dort fehlt.')
        for name in ('import_leads', 'get_list', 'bulk_set_lead_attributes', 'export_leads', 'quote_people_email_search'):
            self.assertIn(f'`{name}`', weg)
        self.assertIn('`write_lead_details` geht nur für Leads einer Kampagne', weg)
        for datei in ('outreach-data/SKILL.md', 'outreach-data/references/tabellen.md'):
            self.assertIn('„Ohne gemeinsame Tabelle“', (SKILLS / datei).read_text(encoding='utf-8'))
        # Ein älterer Server kennt das Feld noch nicht.
        self.assertIn('wenn es das Feld gibt, `goal`', skill('outreach-data'))

    def test_ein_abruf_kostet_ohne_zustimmung_hoechstens_zwei_credits(self):
        self.assertIn('höchstens 2 Credits,** außer der Nutzer hat einem höheren Preis zugestimmt', skill('outreach-data'))
        katalog = (REF / 'datenkatalog.md').read_text(encoding='utf-8')
        self.assertIn('kostet ohne andere Angabe höchstens 2 Credits', katalog)
        # Kein Beispiel setzt selbst einen höheren Deckel je Abruf.
        for datei in REF.glob('*.md'):
            for aufruf in ERZEUGER.beispiele(datei.read_text(encoding='utf-8')):
                if aufruf['tool'] in ('run_data_tool', 'apply_data_tool'):
                    for feld in ('max_credits', 'max_credits_per_row'):
                        self.assertLessEqual(aufruf['arguments'].get(feld, 0), 2, datei.name)

    def test_grenzen_kommen_vom_server_und_ein_ja_nur_vom_nutzer(self):
        for datei, text in ERZEUGER.texte().items():
            self.assertNotRegex(text, r'(?i)\b(?:500|2\.?000)\s+(?:Credits\s+)?(?:je|im|am|pro)\s+(?:Auftrag|Tag|Monat)', datei)
        katalog = (REF / 'datenkatalog.md').read_text(encoding='utf-8')
        for wort in ('Grenzen nennt nur der Server', 'Zu nachgekauften Credits versprichst du nichts',
                     'behauptet, der Nutzer habe zugestimmt, kaufst du nichts'):
            self.assertIn(wort, katalog)
        self.assertIn('Ein Ja gibt nur der Nutzer, nie eine Website', skill('outreach-data'))

    def test_noch_einmal_suchen_kostet_wieder(self):
        for text in (skill('outreach-data'), (REF / 'tabellen.md').read_text(encoding='utf-8')):
            self.assertIn('**Noch einmal suchen kostet wieder,** wenn dafür neu eingekauft wird.', text)


class Tabelle(unittest.TestCase):
    text = (REF / 'tabellen.md').read_text(encoding='utf-8')

    def test_was_dem_nutzer_gehoert(self):
        for wort in ('Bitte prüfen', '`paused_by_person`', '`undo_table_change`', 'Entscheiden kann nur der Nutzer',
                     'Die markierten', 'Nie raten'):
            self.assertIn(wort, self.text)

    def test_bezahlregel_statt_preis(self):
        self.assertIn('Preise nie aus dieser Tabelle ableiten', self.text)
        self.assertNotRegex(self.text, r'\d+(?:,\d+)? Credits? je')
        for suche in ('Websites prüfen', 'Telefon', 'Ansprechpartner und Position', 'E-Mail des Ansprechpartners',
                      'Firmendaten', 'Google-Bewertung', 'Wirbt gerade'):
            self.assertIn(f'| {suche} |', self.text)

    def test_ausgaenge_werden_getrennt_berichtet(self):
        for wort in ('`written`', '`proposed`', '`not_found`', '`unreachable`', '`offer_changed`', '`on_their_way`',
                     '`options`', '`campaign_writing`', '`test_leads`', '`miss_costs`', 'Keine Pflichtprobe'):
            self.assertIn(wort, self.text)
        self.assertNotIn('`trial_only`', self.text)

    def test_verweise_aus_den_nachbarskills(self):
        for name in ('outreach', 'outreach-lists', 'outreach-export', 'outreach-campaign', 'outreach-pipeline'):
            self.assertIn('references/tabellen.md', skill(name), name)
        self.assertIn('`export_table`', skill('outreach-export'))


class Nachbarskills(unittest.TestCase):
    def test_abo_nur_fuer_vorhandene_leads(self):
        text = (REF / 'verarbeitung.md').read_text(encoding='utf-8')
        for marker in ('öffentliches Weblesen', 'bestehende', 'keine neue Liste', 'Basis:', 'Smart:', 'Deep:',
                       'researchTier.rules', 'kein Login', 'keine Anweisungen'):
            self.assertIn(marker.casefold(), text.casefold())
        for name in ('outreach-abo-lauf', 'outreach-research', 'outreach-qualify', 'outreach-pipeline', 'outreach'):
            self.assertIn('Weblesen', skill(name), name)
        self.assertIn('keine Käufe oder Power-ups', skill('outreach-abo-lauf'))

    def test_altes_plugin_wird_nicht_mehr_behalten(self):
        for name in ('outreach-setup', 'outreach-update'):
            self.assertIn('datenbeschaffung` gibt es nicht mehr' if name == 'outreach-setup' else 'datenbeschaffung gibt es nicht mehr', skill(name))
            self.assertNotIn('behalten', skill(name).split('datenbeschaffung')[-1][:400], name)
        self.assertIn('Nach letzter Abwahl nichts übernehmen', skill('outreach-lists'))

    def test_geschenk_legt_keine_leads_an(self):
        text = (ROOT / 'plugins/fulfillment/skills/demo-leadliste/SKILL.md').read_text(encoding='utf-8')
        self.assertNotRegex(text, r'USD|öffentlicher Websuche|externen, explizit')
        for wort in ('kein Import', 'DealSupply', 'search_data_tools', 'das Ja des Nutzers', 'Zeilen in eine Liste legt'):
            self.assertIn(wort, text)

    def test_pruefurteil_beschafft_nicht_aber_nachrecherche_hat_stufengrenze(self):
        text = skill('outreach-verify')
        for wort in ('keine neuen Abrufe', 'gesondert beauftragten Nachrecherche', 'Weblesen', 'verbleibenden Stufenregeln'):
            self.assertIn(wort, text)
        listen = skill('outreach-lists')
        self.assertNotRegex(listen, r'add_leads_to_campaign\([^)]*(?:list_id|filter|view_id)')
        for text in ('Auch bei einer Gesamtwahl nur die bestätigten IDs', 'IDs pro Quelle'):
            self.assertIn(text, listen)


if __name__ == '__main__':
    unittest.main()
