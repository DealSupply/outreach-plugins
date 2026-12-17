"""Lokale Vertragsprüfungen zwischen Beratung, Kampagnenänderung und Versand."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins' / 'outreach'


def text(name):
    return (PLUGIN / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8')


class Kompatibilitaet(unittest.TestCase):
    def test_einzelauftrag_bleibt_beim_aenderungsskill(self):
        router = text('outreach')
        self.assertIn('`outreach-kampagne-aendern`', router.split('## Quellenvergleich')[0])
        self.assertIn('`outreach-offer`', router)
        self.assertIn('`outreach-kampagne-aendern`', text('outreach-campaign'))
        self.assertIn('`outreach-kampagne-aendern`', text('outreach-copy'))
        self.assertIn('`outreach-kampagne-aendern`', text('outreach-launch'))
        self.assertNotIn('Der Vollersatz bleibt der Weg für alles andere', text('outreach-campaign'))

    def test_regeln_nur_aus_der_app(self):
        self.assertTrue((ROOT/'kern/check_copy.py').is_file())
        self.assertFalse((PLUGIN/'skills/outreach-copy/kern').exists())
        self.assertIn('Ohne die Regeln der App wird keine Copy geschrieben', text('outreach-copy'))
        self.assertIn('copy-regeln-fehlen', (PLUGIN/'agents/lead-agent.md').read_text(encoding='utf-8'))
        self.assertIn('get_copy_rules', (ROOT/'plugins/fulfillment/skills/demo-kampagne/SKILL.md').read_text(encoding='utf-8'))
        for skill in PLUGIN.glob('skills/*/SKILL.md'):
            self.assertNotIn('check_copy.py', skill.read_text(encoding='utf-8'), skill)

    def test_zusaetzliche_funktionen_haben_einen_rueckfall(self):
        eintraege = {}
        for zeile in text('outreach-kampagne-aendern').split('## Schritt 0:')[1].split('## Ablauf')[0].splitlines():
            if zeile.startswith('| `'):
                key, weg, ersatz = zeile.strip('|').split('|')
                eintraege[key.strip(' `')] = (weg, ersatz)
        for name, tool in {
            'instantly_create':'create_instantly_campaign', 'lead_delete':'delete_leads',
            'offer_per_lead_edit':'update_campaign_offer', 'offer_suggestions':'suggest_offer_cards',
            'field_fallbacks':'set_field_fallback', 'lead_value_edit':'correct_lead_value',
            'approval_reset':'reset_lead_approval', 'offer_block_review':'review_offer_block',
            'address_check':'start_address_check', 'research_redo':'redo_research',
        }.items():
            with self.subTest(name=name):
                weg, ersatz = eintraege[name]
                self.assertIn(tool, weg)
                self.assertNotIn(tool, ersatz)
                self.assertTrue(ersatz.strip())
        self.assertIn('`purchase_hint`', text('outreach'))
        self.assertIn('`lead_value_edit`', text('outreach-verify'))
        self.assertIn('ohne den Namen den Parameter nie senden', text('outreach-pipeline'))

    def test_quoten_ohne_bewertung(self):
        # DS-608 (Xeno 17.12.2026): no skill rates the reply rates for the customer, nor reads the rating fields.
        for datei in PLUGIN.rglob('*.md'):
            inhalt = datei.read_text(encoding='utf-8')
            with self.subTest(datei=datei.relative_to(ROOT)):
                self.assertNotRegex(inhalt, r'10 % Antworten, davon 10 % positiv')
                self.assertNotRegex(inhalt, r'Messung mit wenigen Kontakten als vorläufig')
                self.assertNotRegex(inhalt, r'`(meets_benchmark|meaningful_from)`')
        self.assertIn('nicht bewerten', text('outreach-analytics'))

    def test_maps_konto_und_versionsgrenzen(self):
        maps = text('outreach-leads-finden')
        ohne = maps.split('### 10.')[1].split('### 11.')[0]
        self.assertIn('4.76.0', ohne)
        self.assertIn('den Parameter nicht senden', ohne)
        signale = maps.split('### 11.')[1]
        self.assertIn('Fehlen sie', signale)
        self.assertIn('automatische Ablage', signale)
        self.assertIn('4.76.0', text('outreach-import'))
        self.assertIn('`credits.per_reviewed_place`', maps)

    def test_entscheidungen_nicht_aus_fehlenden_daten_ableiten(self):
        review = text('outreach-verify')
        self.assertNotIn('oder ohne das Werkzeug', review)
        self.assertIn('den Stand in der App klären', review)
        self.assertIn('nur mit `approval_reset`', review)
        self.assertIn('Startprüfung', text('outreach-kampagne-aendern'))
        launch = text('outreach-launch')
        self.assertLess(launch.index('**3e. Vorschau'), launch.index('**3f. Leads übertragen'))
        self.assertIn('Schritt 3f', text('outreach-export'))
        self.assertIn('Freigabe oder Adressprüfung', launch)

    def test_manifestpaare_und_referenzen(self):
        for plugin in ('datenbeschaffung', 'fulfillment', 'outreach'):
            ordner = ROOT/'plugins'/plugin
            a, b = (json.loads((ordner / rel).read_text(encoding='utf-8')) for rel in ('plugin.json','.claude-plugin/plugin.json'))
            for k in ('name','version','description'):
                self.assertEqual(a[k], b[k])
            for datei in ordner.glob('skills/*/SKILL.md'):
                s = datei.read_text(encoding='utf-8')
                for pfad in re.findall(r'`(\.\./[^ `]+\.md|(?:references|scripts)/[^ `]+\.(?:md|py))`',s):
                    self.assertTrue((datei.parent / pfad).is_file(), (datei, pfad))
                self.assertNotRegex(s, r'(?m)^(<<<<<<<|=======|>>>>>>>)')


if __name__ == '__main__':
    unittest.main()
