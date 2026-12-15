"""Prüft die mitgelieferten Quellen, die Suche und Aktualisierungsfälle ohne Konto oder Netz."""
from copy import deepcopy
import json
from pathlib import Path
import re
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / 'plugins/outreach/skills'
KURS = SKILLS / 'outreach-kurs'
REF = KURS / 'references'
PRUEFUNG = runpy.run_path(str(ROOT / 'scripts/kursstand.py'))
SUCHE = PRUEFUNG['HILFE']
BESTAND = json.loads((REF / 'bestand.json').read_text(encoding='utf-8'))
KAPITEL = SUCHE['lesen']()
DATEN = {k['id']: k for k in KAPITEL}


class Videotexte(unittest.TestCase):
    def test_alle_texte_und_zeitziele(self):
        self.assertEqual(PRUEFUNG['inhalt'](KAPITEL, BESTAND), DATEN)
        self.assertEqual(sum(len(k['teile']) for k in KAPITEL), 519)
        self.assertEqual([sum(k['art'] == art for k in KAPITEL)
                          for art in ('Grundkurs', 'Anleitung', 'Onboarding')], [15, 33, 1])
        self.assertEqual(len({v['video'] for v in BESTAND.values()}), len(KAPITEL))
        for k in KAPITEL:
            self.assertRegex(BESTAND[k['id']]['video'], '^[a-f0-9]{64}$')
            self.assertGreater(len(k['teile']), 2)
            self.assertTrue(all(t['text'].strip() for t in k['teile']))

    def test_index_und_referenzen(self):
        index = (REF / 'index.md').read_text(encoding='utf-8')
        self.assertEqual(index, PRUEFUNG['index'](DATEN, BESTAND))
        for k in KAPITEL:
            self.assertEqual(index.count('(kapitel/' + k['id'] + '.md)'), 1)
        for datei in KURS.rglob('*.md'):
            text = datei.read_text(encoding='utf-8')
            self.assertNotRegex(text, r'(?i)fireflies|/api/public/|/Users/|/private/tmp/|[?&](token|signature|expires)=')
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if link.startswith('https://'):
                    self.assertTrue(link.startswith('https://app.dealsupply.ai/public/kurs'))
                else:
                    self.assertTrue((datei.parent / link).is_file(), link)

    def test_onboarding_hat_keine_erfundenen_zeitlinks(self):
        intro = DATEN['onboarding']
        self.assertEqual(intro['link'], 'https://app.dealsupply.ai/public/kurs/onboarding')
        self.assertEqual({teil['link'] for teil in intro['teile']}, {intro['link']})
        text = ' '.join(t['text'] for t in intro['teile'])
        self.assertIn('Mit den kleinsten Plänen', text)
        self.assertNotIn('neunundvierzig Euro', text)

    def test_kein_unbemerkter_textverlust_oder_falsches_sprungziel(self):
        for art in ('loeschen', 'zeit', 'link', 'text'):
            probe = deepcopy(KAPITEL)
            teile = probe[0]['teile']
            if art == 'loeschen':
                teile.pop()
            elif art == 'zeit':
                teile[1]['zeit'] = '00:00'
            elif art == 'link':
                teile[1]['link'] = probe[1]['link']
            else:
                teile[1]['text'] = 'Anderer Stand.'
            with self.subTest(fall=art), self.assertRaises(ValueError):
                PRUEFUNG['inhalt'](probe, BESTAND)

    def test_jeder_titel_fuehrt_zum_richtigen_film(self):
        for k in KAPITEL:
            with self.subTest(kapitel=k['id']):
                treffer = SUCHE['suche'](k['titel'])[0]
                self.assertEqual(treffer['titel'], k['titel'])
                self.assertEqual(treffer['zeit'], '00:00')
                self.assertTrue((KURS / treffer['referenz']).is_file())

    def test_typische_lernfragen(self):
        faelle = [
            ('Wie richte ich die Felder in Close ein?', 'Close verbinden', '00:40'),
            ('Close Smart Views', 'Close verbinden', '00:52'),
            ('Ab wann kommen Leads in Close?', 'Close verbinden', '01:06'),
            ('Instantly verknüpfen', 'An Instantly übergeben', '00:47'),
            ('Wie kommen meine Leads zu Instantly?', 'An Instantly übergeben', '00:57'),
            ('Auto-Push', 'An Instantly übergeben', '01:05'),
            ('Wie starte ich den Versand in Instantly?', 'In Instantly starten', '02:01'),
            ('Signatur in Instantly', 'In Instantly starten', '00:26'),
            ('Kampagne freigeben', 'Kampagne einrichten', '01:41'),
            ('Wo kann ich eine Mail freigeben?', 'Prüfen und freigeben', '00:38'),
            ('Wie finde ich einen Türöffner?', 'Das Angebot für deine erste Mail', '00:09'),
            ('Marketing-Offer', 'Das Angebot für deine erste Mail', '00:09'),
            ('Website Vorschau', 'Türöffner bauen lassen', '00:00'),
            ('Wie finde ich ähnliche Firmen?', 'Ein Lead im Detail', '01:24'),
            ('Wie reagiere ich auf eine Abwesenheitsnotiz?', 'Absagen, Beschwerden und Blockliste', '00:09'),
            ('Wie reagiere ich auf eine Beschwerde?', 'Absagen, Beschwerden und Blockliste', '00:32'),
            ('Wie viele Mails pro Tag schicken?', 'Domains, Postfächer und Aufwärmen', '00:10'),
            ('Wann wärme ich die Postfächer auf?', 'Postfächer in Instantly aufwärmen', '00:31'),
            ('Google Maps', 'Lokale Betriebe finden', '00:00'),
            ('ChatGPT Developer Mode', 'Einrichten in ChatGPT', '00:23'),
        ]
        for frage, titel, zeit in faelle:
            with self.subTest(frage=frage):
                result = SUCHE['suche'](frage)[0]
                self.assertEqual((result['titel'], result['zeit']), (titel, zeit))
                self.assertTrue(result['link'].endswith('&t=' + str(SUCHE['sekunden'](zeit))))

    def test_suchgrenzen(self):
        for frage in ('', 'wo wie ich', 'Kubernetes Deployment', 'Anzeigen mit Meta Ads'):
            self.assertEqual(SUCHE['suche'](frage), [])
        ergebnis = SUCHE['suche']('Instantly', 'Anleitung')
        self.assertGreater(len(ergebnis), 0)
        self.assertLessEqual(len(ergebnis), 3)
        self.assertTrue(all(x['kurs'] == 'Anleitung' for x in ergebnis))

    def test_katalogwechsel_ohne_abruf_von_medien(self):
        key = next(k for k in DATEN if k.startswith('grundkurs-'))
        daten, bestand = {key: DATEN[key]}, {key: BESTAND[key]}
        zeile = {'id': key, 'titel': daten[key]['titel'], 'videoUrl': 'lokal',
                 'dauerSekunden': bestand[key]['sekunden'], 'stellen': {}}
        pruefen = lambda zeilen, hasher=None: PRUEFUNG['abgleich']({'kurs': {'videos': zeilen}}, daten, bestand, hasher)
        self.assertEqual(pruefen([zeile]), [])
        self.assertIn('nicht mehr öffentlich', pruefen([{**zeile, 'videoUrl': None}])[0])
        self.assertIn('neu', pruefen([zeile, {**zeile, 'id': 'neu'}])[0])
        self.assertIn('Laufzeit', pruefen([{**zeile, 'dauerSekunden': 1}])[0])
        self.assertIn('Titel', pruefen([{**zeile, 'titel': 'Neu'}])[0])
        self.assertIn('Video geändert', pruefen([zeile], lambda url: 'anderer Film')[0])
        with self.assertRaises(ValueError):
            pruefen([zeile, zeile])

    def test_fremde_medien_werden_abgewiesen(self):
        for pfad in ('https://example.org/test', '//example.org/api/public/kurs', '/api/handbuch/kurs', 'file:///test'):
            with self.subTest(pfad=pfad), self.assertRaises(ValueError):
                PRUEFUNG['abruf'](pfad)

    def test_kurs_bleibt_beratung(self):
        router = (SKILLS / 'outreach/SKILL.md').read_text()
        self.assertLess(router.index('`outreach-kurs`'), router.index('## Erst prüfen'))
        for skill in ('outreach-offer', 'outreach-icp', 'outreach-verify', 'outreach-instantly', 'outreach-close'):
            self.assertIn('`outreach-kurs`', (SKILLS / skill / 'SKILL.md').read_text())
        text = (KURS / 'SKILL.md').read_text()
        for begriff in ('kein Arbeitsauftrag', 'keine Videostelle erfinden', 'get_copy_rules',
                        'kein Pflichttermin', 'Keine echte Übertragung', 'keine Werkzeuge zum Kundenkonto'):
            self.assertIn(begriff.casefold(), text.casefold())


if __name__ == '__main__':
    unittest.main()
