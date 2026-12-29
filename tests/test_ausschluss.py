"""Der Abgleich mit einer Kundendatei, erfundene Firmen."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKRIPT = Path(__file__).resolve().parents[1] / 'plugins/outreach/skills/outreach-data/scripts/ausschluss.py'


class Ausschluss(unittest.TestCase):
    def lauf(self, kunden, leads, *mehr):
        with tempfile.TemporaryDirectory() as ordner:
            k, l = Path(ordner, 'k.csv'), Path(ordner, 'l.csv')
            k.write_text(kunden, encoding='utf-8-sig')
            l.write_text(leads, encoding='utf-8')
            return subprocess.run([sys.executable, '-I', SKRIPT, '--kunden', k, '--leads', l, *mehr], capture_output=True, text=True)

    def test_kunden_fallen_heraus_und_aehnliche_namen_nicht(self):
        r = self.lauf('Firma;E-Mail;Website\nAlt;chefin@kunde.example;\nBau;;https://www.müller-bau.example/start\nPrivat;lea@gmx.de;\nOhne;;\nProfil;;https://linkedin.com/company/x\n',
                      'Firma,Website,E-Mail\nA,filiale.kunde.example,\nB,xn--mller-bau-q9a.example,\nC,anderer-kunde.example,\nD,neu.example,tom@gmx.de\nE,,lea@gmx.de\nF,,\nG,https://linkedin.com/company/y,\n')
        d = json.loads(r.stdout)
        self.assertEqual([t['lead'] for t in d['ausschliessen']], ['A', 'B', 'E'], r.stdout + r.stderr)
        self.assertEqual((d['kunden_ohne_merkmal'], d['leads_ohne_merkmal']), (2, 2))

    def test_einzelne_domains_aus_dem_gespraech(self):
        r = self.lauf('Firma\nohne\n', 'Firma,Website\nA,kunde.example\n', '--zusatz', 'kunde.example')
        self.assertEqual(len(json.loads(r.stdout)['ausschliessen']), 1)

    def test_datei_ohne_merkmal_sagt_es_statt_nichts_zu_finden(self):
        self.assertEqual(self.lauf('Firma\nohne\n', 'Firma,Website\nA,kunde.example\n').returncode, 2)


if __name__ == '__main__':
    unittest.main()
