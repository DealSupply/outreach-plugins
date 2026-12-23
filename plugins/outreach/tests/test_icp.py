"""Synthetische Vertrags- und Zählproben ohne Konto oder Netz."""
from io import StringIO
import json
from pathlib import Path
import runpy
import subprocess
import sys
import unittest


SKILLS = Path(__file__).resolve().parents[1] / 'skills'
ICP = SKILLS / 'outreach-icp'
SCRIPT = ICP / 'scripts/vergleich.py'
vergleich = runpy.run_path(str(SCRIPT))['vergleichen']
KOPF = 'firma;stand;vorbild;merkmal;beleg\n'


def auswerten(*zeilen):
    return vergleich(StringIO(KOPF + '\n'.join(zeilen)))


class Wunschkunden(unittest.TestCase):
    def test_beispiel_aus_der_anleitung(self):
        csv = (ICP / 'references/quellen.md').read_text().split('```csv\n')[1].split('```')[0]
        probe = subprocess.run([sys.executable, '-I', '-B', str(SCRIPT)], input=csv,
                               text=True, capture_output=True, check=True)
        ergebnis = json.loads(probe.stdout)
        self.assertEqual(ergebnis['firmen'], 5)
        g = ergebnis['gruppen']
        self.assertEqual(g['wunschkunden']['M1']['ja'], 2)
        self.assertEqual(g['wunschkunden']['M2']['unbekannt'], 1)
        self.assertEqual(g['andere_gewonnene']['firmen'], 1)
        self.assertEqual(g['verloren']['firmen'], 1)
        self.assertEqual(g['interesse']['firmen'], 1)
        self.assertNotIn('F1', probe.stdout)

    def test_datei_aus_excel_mit_zeichen_am_anfang(self):
        # Excel setzt bei „CSV UTF-8“ ein unsichtbares Zeichen vor die erste Spalte, auch vor Anführungszeichen.
        for kopf in (KOPF, '"firma";"stand";"vorbild";"merkmal";"beleg"\n'):
            probe = subprocess.run([sys.executable, '-I', '-B', str(SCRIPT)], capture_output=True,
                                   input=b'\xef\xbb\xbf' + (kopf + 'F1;gewonnen;ja;M1;ja\n').encode())
            self.assertEqual(probe.returncode, 0, probe.stderr)
            self.assertEqual(json.loads(probe.stdout)['firmen'], 1)

    def test_firma_nur_einmal_und_unbekannt_nicht_nein(self):
        daten = auswerten('F1;gewonnen;ja;M1;ja', 'F1;gewonnen;ja;M1;ja',
                          'F1;gewonnen;ja;M1;?', 'F2;gewonnen;ja;M1;?', 'F3;gewonnen;ja;M2;nein')
        self.assertEqual(daten['firmen'], 3)
        self.assertEqual(daten['gruppen']['wunschkunden']['M1'],
                         {'ja': 1, 'nein': 0, 'unbekannt': 2, 'widerspruch': 0})

    def test_ungeklaerte_faelle_bleiben_separat(self):
        g = auswerten('F1;gewonnen;ja;M1;ja', 'F1;verloren;?;M1;nein',
                      'F2;gewonnen;ja;M1;ja', 'F2;gewonnen;nein;M1;ja',
                      'F3;gewonnen;?;M1;ja', 'F4;unklar;?;M1;nein')['gruppen']
        self.assertEqual(g, {'widerspruch': {'firmen': 2},
                             'wahl_offen': {'firmen': 1, 'M1': {'ja': 1, 'nein': 0, 'unbekannt': 0, 'widerspruch': 0}},
                             'unklar': {'firmen': 1, 'M1': {'ja': 0, 'nein': 1, 'unbekannt': 0, 'widerspruch': 0}}})

    def test_widerspruch_gilt_nur_fuer_das_betroffene_merkmal(self):
        g = auswerten('F1;gewonnen;ja;M1;ja', 'F1;gewonnen;ja;M1;nein', 'F1;gewonnen;ja;M2;ja')['gruppen']
        self.assertEqual(g['wunschkunden']['M1']['widerspruch'], 1)
        self.assertEqual(g['wunschkunden']['M2']['ja'], 1)

    def test_interesse_und_antwort_sind_keine_abschluesse(self):
        for stand in ('lead', 'offen', 'antwort', 'interesse', 'verloren', 'unklar'):
            with self.subTest(stand=stand):
                self.assertNotIn('wunschkunden', auswerten(f'F1;{stand};?;M1;ja')['gruppen'])
                with self.assertRaises(ValueError):
                    auswerten(f'F1;{stand};ja;M1;ja')

    def test_rohdaten_und_unlesbare_eingaben_abweisen(self):
        for falsch in ('', 'Firma;Stand', KOPF + 'Vertraulich;gewonnen;ja;M1;ja',
                       KOPF + 'F1;lead;?;=Formel;nein', KOPF + 'F1;gewonnen;?;M1;vielleicht'):
            with self.assertRaises(ValueError) as fehler:
                vergleich(StringIO(falsch))
            self.assertNotIn('Vertraulich', str(fehler.exception))

    def test_einstieg_und_uebergabe(self):
        text = (ICP / 'SKILL.md').read_text()
        for name in ('outreach', 'outreach-business', 'outreach-targeting', 'outreach-offer',
                     'outreach-aehnliche-firmen', 'outreach-analytics'):
            self.assertIn('`outreach-icp`', (SKILLS / name / 'SKILL.md').read_text())
        for regel in ('Ohne bisherige Kunden', 'keine Leseerlaubnis', 'Kundengespräch v1',
                      'Mehr wie die besten Kunden', 'Gleiche Aufgabe, andere Branche',
                      'Konkreter Kaufanlass', 'keine Suchfreigabe', 'datenbeschaffung-pilot'):
            self.assertIn(regel, text)
        quelle = (ICP / 'references/quellen.md').read_text()
        for eintrag in ('tunnel_off', 'close_read', 'instantly_read', 'list_similar_companies',
                        'find_similar_companies', 'Tageslimit', 'keine automatische Wiederholung'):
            self.assertIn(eintrag, quelle)


if __name__ == '__main__':
    unittest.main()
