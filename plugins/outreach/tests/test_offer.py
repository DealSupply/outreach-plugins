"""Lokale Vertragsprüfung für die Beratung und ihre synthetischen Beispiele."""
import json
import re
import unittest
from pathlib import Path


PLUGINS = Path(__file__).resolve().parents[2]
SKILLS = PLUGINS / 'outreach/skills'
OFFER = SKILLS / 'outreach-offer'
FULFILLMENT = PLUGINS / 'fulfillment/skills'
DEMO = FULFILLMENT / 'fulfillment-referenzen/references'


def lesen(pfad):
    return pfad.read_text(encoding='utf-8')


class Angebot(unittest.TestCase):
    def test_einstieg_vor_setup(self):
        router = lesen(SKILLS / 'outreach/SKILL.md')
        self.assertLess(router.index('`outreach-offer`'), router.index('`outreach-setup`'))
        skill = lesen(OFFER / 'SKILL.md')
        self.assertTrue(skill.startswith('---\nname: outreach-offer\ndescription: '))
        for datei in ['start.md', 'beispiele.md', 'durchlauf.md']:
            self.assertIn('references/' + datei, skill)
            self.assertTrue((OFFER / 'references' / datei).is_file())

    def test_drei_werkstuecke_ein_favorit_und_eine_probe_je_zielgruppe(self):
        faelle = lesen(OFFER / 'references/beispiele.md').split('\n## ')[1:]
        self.assertEqual(len(faelle), 6)
        for fall in faelle:
            with self.subTest(fall=fall.splitlines()[0]):
                zeilen = [z.split('|')[1:-1] for z in fall.splitlines() if z.startswith('| ')][1:]
                self.assertEqual(len(zeilen), 3)
                self.assertEqual(len({z[0] for z in zeilen}), 3)
                self.assertEqual(sum('Favorit:' in z[0] for z in zeilen), 1)
                for werk, nutzen, weg in zeilen:
                    self.assertTrue(werk.strip() and nutzen.strip())
                    self.assertRegex(weg, r'\d+ Min\., .+')
                self.assertEqual(fall.count('**Probe:**'), 1)
                self.assertIn('„', fall.split('**Probe:**')[1])

    def test_reziprozitaet_vor_aufwand_und_kein_zweites_interview(self):
        skill = lesen(OFFER/'SKILL.md')
        self.assertLess(skill.index('Reziprozität'), skill.index('## 1.'))
        self.assertLess(skill.index('Traumkunden'), skill.index('Aufwand erst jetzt'))
        for begriff in ('Leichte Annahme', 'Wirtschaftlicher Nutzen', 'Genaue Zielgruppe',
                        'Passende Referenz', 'Neuer Lösungsweg', 'Eigenwert',
                        'Brücke zur bezahlten Leistung', 'individuelle Lieferbarkeit'):
            self.assertIn(begriff, skill)
        self.assertIn('Bei feststehendem Angebot direkt zu Schritt 3', skill)
        self.assertIn('keine Offer-Karten der App', skill)
        self.assertIn('keine Karten A, B oder C', lesen(SKILLS/'outreach-copy/SKILL.md'))

    def test_jedes_beispiel_hat_drei_blickwinkel_und_begruendete_wahl(self):
        gewinner = set()
        for fall in lesen(OFFER/'references/beispiele.md').split('\n## ')[1:]:
            with self.subTest(fall=fall.splitlines()[0]):
                ideen = [z.split('|')[1].strip() for z in fall.splitlines() if z.startswith('| ')][1:]
                self.assertCountEqual([idee.split(':')[0] for idee in ideen],
                                      ['Geschenk', 'Geschäftschance', 'Überraschungseffekt'])
                gewinner.add(next(idee.split(':')[0] for idee in ideen if 'Favorit:' in idee))
                self.assertLess(fall.index('**Warum dieser Favorit:**'), fall.index('**Probe:**'))
        self.assertEqual(len(gewinner), 3)

    def test_bei_anderem_geschaeftsziel_aendert_sich_das_geschenk(self):
        faelle = lesen(OFFER/'references/beispiele.md').split('\n## ')[1:]
        web, studio = faelle[0], faelle[4]
        self.assertIn('Favorit: Dachsanierungsplaner', web)
        self.assertIn('gesamtes Dach neu eindecken', web.split('**Probe:**')[1])
        self.assertIn('Favorit: Zwei Wege auf der Startseite', lesen(OFFER/'references/durchlauf.md'))
        self.assertIn('Favorit: Rückgewinnungsaktion', studio)
        for teil in ('Kurze Pause:', 'Längere Pause:', 'Zielseite:'):
            self.assertIn(teil, studio.split('**Probe:**')[1])

    def test_einstieg_ohne_plugin_hat_dieselbe_auswahllogik(self):
        prompt = lesen(OFFER/'references/start.md').split('```text')[1].split('```')[0]
        for begriff in ('Reziprozität', 'Traumkunden', 'Geschäftschance', 'Überraschungseffekt',
                        'Ohne Referenz', 'ohne Alternativen', 'Brücke zum bezahlten Auftrag'):
            self.assertIn(begriff, prompt)
        self.assertEqual(prompt.split('\nOffer-Briefing v1\n')[1].strip(),
                         lesen(OFFER/'SKILL.md').split('```text\nOffer-Briefing v1\n')[1].split('```')[0].strip())

    def test_uebergabe_und_wahrheit(self):
        for pfad in [OFFER/'SKILL.md', OFFER/'references/start.md', SKILLS/'outreach-copy/SKILL.md', SKILLS/'outreach-campaign/SKILL.md']:
            self.assertIn('Offer-Briefing v1', lesen(pfad))
        skill = lesen(OFFER/'SKILL.md')
        copy = lesen(SKILLS/'outreach-copy/SKILL.md')
        for wort in ['get_copy_rules', 'parts=["intro"]', 'parts=["mails"]', 'Textmuster für dieselbe Zusage']:
            self.assertIn(wort, copy)
        for wort in ['Wahl (bestätigt oder offen)', 'Keine Fragen oder Warnungen zum Produktionsstand', 'Deswegen … erstellt', 'Ich bin gerade noch an den letzten Feinheiten', 'mit einem konkreten Detail']:
            self.assertIn(wort, skill)
        self.assertIn('keine Behauptung über den tatsächlichen Stand', skill)

    def test_ausgefuelltes_briefing_deckt_alle_felder_ab(self):
        def felder(pfad):
            block = lesen(pfad).split('```text\nOffer-Briefing v1\n')[1].split('```')[0]
            return [zeile.split(':', 1)[0] for zeile in block.splitlines()]

        muster = felder(OFFER/'SKILL.md')
        self.assertEqual(len(muster), 10)
        self.assertEqual(muster, felder(OFFER/'references/durchlauf.md'))

    def test_auswahl_vor_formulierung(self):
        offer = lesen(OFFER/'SKILL.md').split('---\n')[1]
        copy = lesen(SKILLS/'outreach-copy/SKILL.md').split('---\n')[1]
        self.assertIn('Offer schärfen', offer)
        self.assertNotIn('Offer schärfen', copy)
        self.assertIn('gewähltes Marketing-Offer formulieren', copy)
        router = lesen(SKILLS/'outreach/SKILL.md').split('## Erst prüfen')[0]
        self.assertIn('`outreach-copy`', router)
        self.assertIn('Kampagnenänderung', router)

    def test_beispiel_erst_probe_dann_auswahl(self):
        beispiel = lesen(OFFER/'references/durchlauf.md')
        antwort = beispiel.split('## Das sieht der Nutzer direkt danach')[1]
        positionen = [antwort.index(teil) for teil in (
            'Was braucht dein Dach?', '1. **Favorit:', '2. **', '3. **',
            '**Entscheidungsfrage:**', '**Wahl im Beispiel:**',
            'Offer-Briefing v1', 'Lieber Nummer zwei', 'Drei Fotos für deine Schadensmeldung',
        )]
        self.assertEqual(positionen, sorted(positionen))

    def test_briefing_funktioniert_ohne_vorherigen_chat(self):
        block = lesen(OFFER/'references/durchlauf.md').split('```text\nOffer-Briefing v1\n')[1].split('```')[0]
        for feld in block.splitlines():
            self.assertTrue(feld.partition(':')[2].strip(), feld)
        self.assertNotRegex(block.lower(), r'siehe oben|obige|wie erwähnt|wie besprochen')
        self.assertIn('Was braucht dein Dach?', block)
        self.assertIn('Fiktive Branchenprobe', block)
        self.assertIn('Lieferfrist offen', block)

    def test_keine_aktionsauftraege_im_kopiertext(self):
        prompt = lesen(OFFER/'references/start.md').split('```text')[1].split('```')[0]
        self.assertIn('Offer-Briefing v1', prompt)
        self.assertIn('keine externen Aktionen', prompt)
        self.assertNotRegex(prompt, r'create_campaign|edit_campaign|start_lead_run|outreach:|https?://')

    def test_vorlagen_nach_kampagne_und_feedback(self):
        skill = lesen(OFFER/'SKILL.md')
        self.assertLess(skill.index('## 5. Offer-Briefing'), skill.index('## 6. Persönlicher Skill nur auf Wunsch'))
        self.assertLess(skill.index('Richtungsfeedback'), skill.index('references/vorlagen.md'))
        self.assertIn('assets/vorlagen.html', skill)
        self.assertTrue((OFFER/'assets/vorlagen.html').is_file())
        self.assertIn('Erst nach Rückmeldung', lesen(OFFER/'references/start.md'))
        self.assertIn('**Rückmeldung:**', lesen(OFFER/'references/durchlauf.md'))

    def test_vorlagen_ausgefuellt_und_unterschiedlich(self):
        doku = lesen(OFFER/'references/vorlagen.md')
        web, ads = [json.loads(s) for s in re.findall(r'```json\n(.*?)\n```', doku, re.S)]
        self.assertEqual((web['typ'], ads['typ']), ('web', 'ads'))
        for block in (web, ads):
            self.assertTrue(all(isinstance(v, str) and v.strip() for v in block.values()))
            self.assertIn('Fiktives', block['quelle'])
        for key in ('weg', 'frage'):
            self.assertNotEqual(web[key+'0'], web[key+'1'])
        for key in ('wahl0', 'wahl1'):
            self.assertGreaterEqual(len(set(web[key].splitlines())), 2)
        for key in ('kopf', 'text', 'bild'):
            self.assertEqual(len({ads[key+str(i)] for i in range(3)}), 3)
        for i in range(3):
            self.assertLessEqual(len(ads[f'kopf{i}']), 40)
            self.assertLessEqual(len(ads[f'kurz{i}']), 30)
        self.assertEqual(len({ads[f'szene{i}'] for i in range(4)}), 4)

    def test_vorschau(self):
        for name in ['fulfillment','demo-ausliefern']:
            self.assertIn('persoenliche-demo.md', lesen(FULFILLMENT/name/'SKILL.md'))
        text = lesen(DEMO/'persoenliche-demo.md')
        for punkt in ['Keine Nachrichten', 'erneut prüfen', 'Empfängerwechsel', 'Abwesenheit', 'Anhang', 'MP4 ersetzt keinen', 'action_pending=true', 'POST /emails/reply` sendet', 'szenenprobe.html']:
            self.assertIn(punkt, text)
        html = lesen(DEMO/'szenenprobe.html')
        self.assertIn("default-src 'none'", html)
        self.assertNotRegex(html, r'https?://|fetch\(|localStorage|<form\b')
        self.assertEqual([int(a)*60+int(b) for a,b in re.findall(r'^\| (\d\d):(\d\d) \|', text, re.M)], [0,30,90,180])

    def test_keine_privatquellen(self):
        for datei in [*OFFER.rglob('*.md'), DEMO/'persoenliche-demo.md', DEMO/'szenenprobe.html']:
            self.assertNotRegex(lesen(datei), r'fireflies|/Users/|[\w.+-]+@[\w.-]+\.[a-z]+|[–—]')


if __name__ == '__main__':
    unittest.main()
