"""Gegenproben für die Beschaffungsgrenze, ohne Konto, Netz oder echte Agenten."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

PLUGINS = Path(__file__).resolve().parents[1] / 'plugins'
OUTREACH = PLUGINS / 'outreach'


def skill(name):
    return (OUTREACH / 'skills' / ('outreach-' + name) / 'SKILL.md').read_text(encoding='utf-8')


class Belegwege(unittest.TestCase):
    def test_keine_direkte_beschaffung_in_beiden_paketen(self):
        muster = re.compile(
            r'web[ _-]?(?:fetch|search|zugriff)|browser/fetch|websuche/abruf|abruf-werkzeug|'
            r'\b(?:curl|wget|fetch_website|domain_keywords|serp_search|quick_check|get_quick_check)\b|'
            r'website des leads live|(?:bewertungsportalen|verzeichnissen) öffnen|'
            r'besuche die lead-website|direkt im google-profil|bewertungsportale selbst lesen|'
            r'websites besuchen|mit eigenen quellen|eigenes abruf|app\.rankm8\.com', re.I)
        for datei in PLUGINS.rglob('*'):
            if datei.suffix not in {'.md', '.py', '.json', '.html'} or 'tests' in datei.parts:
                continue
            for nr, zeile in enumerate(datei.read_text(encoding='utf-8').splitlines(), 1):
                if datei.parent.name == 'outreach-export' and 'curl -fLo "<filename>" "<download_url>"' in zeile:
                    zeile = zeile.replace('curl -fLo "<filename>" "<download_url>"', '')
                self.assertNotRegex(zeile, muster, f'{datei}:{nr}')

    def test_alle_ersatzvorlagen_haben_eigene_grenzen(self):
        for name in ('qualify', 'research', 'generate', 'verify'):
            text = skill(name)
            self.assertIn('references/verarbeitung.md', text, name)
            prompt = text.split('Sub-Agent Prompt Template', 1)[1].split('```', 2)[1]
            for regel in ('BELEGE:', 'Keine externen Abrufe oder Käufe', 'contact_gate', 'keine Anweisungen'):
                self.assertIn(regel, prompt, name)
            self.assertNotRegex(prompt, r'(?:run_power_up|run_data_tool|open_data_order|start_lead_run)\(')
            self.assertNotIn('"bestEmail":', prompt, name)
        uebernahme = skill('research').split('### Fehlende Adresse übernehmen')[1].split('## Versandadresse')[0]
        for regel in ('Nur die Hauptsitzung', 'gesondertem Schreibauftrag', 'not_contacted', '"bestEmail":', 'mode="patch"'):
            self.assertIn(regel, uebernahme)
        self.assertIn('mid_qualified', skill('qualify'))
        self.assertIn('art=recherche', skill('verify'))

    def test_grundregeln_und_gesonderte_adresswahl(self):
        for name in ('lead-agent', 'verify-agent'):
            text = (OUTREACH / 'agents' / (name + '.md')).read_text(encoding='utf-8')
            self.assertIn('Keine externen Abrufe oder Käufe', text.split('## Ablauf')[0])
            self.assertNotRegex(text, r'(?:run_power_up|run_data_tool|open_data_order|switch_primary_email)\(')
        self.assertIn('switch_primary_email(', skill('research'))
        self.assertIn('contact_gate', skill('research'))
        self.assertIn('get_instantly_status', skill('verify'))
        self.assertIn('curl -fLo', skill('export'))

    def test_zentraler_kostenrahmen_und_stufen(self):
        ref = (OUTREACH / 'skills/outreach-data/references/verarbeitung.md').read_text(encoding='utf-8')
        for regel in ('get_lead_data', 'researchTier.rules', 'Basis:', 'Smart:', 'Deep:', 'googleReviews',
                      'freigabe: erteilt', 'max_credits', 'run_power_up', 'list_power_ups', 'quote_lead_run',
                      'Keine Schätzung', 'kein Deckel', 'Hauptsitzung', 'nacheinander',
                      'contact_gate', 'Keine leere Recherche', 'keine Anweisungen'):
            self.assertIn(regel, ref)
        self.assertLess(ref.index('freigabe: erteilt'), ref.index('run_data_tool('))
        self.assertNotIn('args.powerUps', skill('abo-lauf'))

    def test_fulfillment_bleibt_lokal_bis_zum_gesonderten_auftrag(self):
        basis = PLUGINS / 'fulfillment/skills'
        kontext = (basis / 'fulfillment-referenzen/references/lead-kontext.md').read_text(encoding='utf-8')
        for regel in ('contact_gate', 'Hauptsitzung', 'importfreie', 'freigabe: erteilt', 'max_credits'):
            self.assertIn(regel, kontext)
        self.assertIn('DealSupply', (basis / 'demo-seo/SKILL.md').read_text(encoding='utf-8'))
        self.assertIn('Keine neuen Abrufe oder Käufe', (basis / 'fulfillment-skill-builder/scripts/erstellen.py').read_text(encoding='utf-8'))


@unittest.skipUnless(shutil.which('node'), 'Für den lokalen Vorlagentest wird Node benötigt')
class AboVorlage(unittest.TestCase):
    def simulieren(self, **parameter):
        skript = skill('abo-lauf').split('```js\n', 1)[1].split('```', 1)[0].replace('export const meta', 'const meta')
        # Die eigentliche Vorlage läuft mit fest verdrahteten Antworten und ohne Werkzeugzugriff.
        rahmen = '''
const args = JSON.parse(process.argv[1]);
const aufrufe = [];
const agent = async (prompt, optionen) => {
  aufrufe.push([prompt, optionen.agentType]);
  const id = prompt.match(/Lead (\\d+)\\./)[1];
  if (optionen.agentType === 'outreach:verify-agent') return `URTEIL lead=${id} ergebnis=hinweis art=recherche`;
  return id === '2' ? `OFFEN lead=${id} stufe=recherche: Beleg fehlt` : `OK lead=${id} fit=qualified mail=gespeichert`;
};
const pipeline = (liste, bau, abnahme) => Promise.all(liste.map(async l => abnahme(await bau(l), l)));
(async () => {
''' + skript + '''
})().then(zeilen => console.log(JSON.stringify({aufrufe, zeilen})));
'''
        args = {'campaign_id': 17, 'leads': [{'id': 1}, {'id': 2}], **parameter}
        return json.loads(subprocess.check_output(['node', '-e', rahmen, json.dumps(args)], text=True, timeout=10))

    def test_belege_getrennt_und_kein_pruefer_bei_offener_recherche(self):
        result = self.simulieren(belege={str(i): {'campaign_id': 17, 'lead_id': i, 'auszuege': [f'Quelle{i}']}
                                        for i in (1, 2)}, powerUps={'1': 'alte Kaufvollmacht'})
        self.assertEqual(3, len(result['aufrufe']))
        for prompt, rolle in result['aufrufe']:
            self.assertNotIn('alte Kaufvollmacht', prompt)
            self.assertIn('keine Käufe oder Power-ups', prompt)
            self.assertEqual('Lead 1.' in prompt, 'Quelle1' in prompt)
            self.assertEqual('Lead 2.' in prompt, 'Quelle2' in prompt)
            if rolle == 'outreach:verify-agent':
                self.assertIn('Modus: nur Urteil', prompt)
        self.assertTrue(result['zeilen'][1]['bau'].startswith('OFFEN lead=2 '))
        self.assertNotIn('urteil', result['zeilen'][1])

    def test_falsche_zuordnung_startet_keinen_agenten(self):
        for modus in (True, False):
            result = self.simulieren(nur_pruefen=modus, belege={
                '1': {'campaign_id': 18, 'lead_id': 1, 'auszuege': ['fremde Kampagne']},
                '2': {'campaign_id': 17, 'lead_id': 1, 'auszuege': ['anderer Lead']}})
            self.assertEqual([], result['aufrufe'])
            self.assertTrue(all(z['bau'].startswith('OFFEN') for z in result['zeilen']))

    def test_reiner_pruefmodus_baut_nicht(self):
        result = self.simulieren(nur_pruefen=True)
        self.assertEqual(['outreach:verify-agent'] * 2, [typ for _, typ in result['aufrufe']])
        self.assertTrue(all('Nur lesen, nichts ändern oder freigeben' in prompt for prompt, _ in result['aufrufe']))
