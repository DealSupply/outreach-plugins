"""Funde der großen Prüfung vom 25.12.2026, je Fund ein Test."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/outreach/skills'
DATEN = SKILLS / 'outreach-data'


def lies(pfad):
    return (SKILLS / pfad).read_text(encoding='utf-8')


def beschreibung(skill):
    return re.search(r'^description: (.*)$', lies(f'{skill}/SKILL.md'), re.M).group(1)


class GrossePruefung(unittest.TestCase):
    def test_pruefung_kommt_vor_ansprechpartner_und_email(self):
        schritt6 = lies('outreach-data/SKILL.md').split('## Schritt 6')[1].split('## Schritt 7')[0]
        self.assertRegex(schritt6, r'(?s)Ansprechpartner oder E-Mail.*Prüfung vorher an.*nur die passenden')

    def test_angeschriebene_werden_genannt_und_mitgefuehrt(self):
        teil = lies('outreach-data/references/listenqualitaet.md').split('## Prüfen lassen')[1].split('\n## ')[0]
        self.assertIn('angeschrieben', teil)
        self.assertIn('not_started', teil)

    def test_jede_genannte_faehigkeit_kennt_der_server(self):
        vertrag = json.loads((ROOT / 'tests/vertrag_mcp.json').read_text(encoding='utf-8'))
        # campaign_setup ist angekündigt, der Skill nennt dort den Weg ohne sie.
        kennt = set(vertrag['faehigkeiten']) | {'campaign_setup'}
        fehlt = []
        for datei in SKILLS.rglob('*.md'):
            for zeile in datei.read_text(encoding='utf-8').splitlines():
                for name in re.findall(r'`ping\.features`(?: den Eintrag)? `([a-z_]+)`|`([a-z_]+)` in `ping\.features`', zeile):
                    fehlt += [f'{datei.name}: {n}' for n in name if n and n not in kennt]
        self.assertEqual(fehlt, [])

    def test_rolle_wird_immer_gesetzt(self):
        for datei in ('SKILL.md', 'references/tabellen.md'):
            self.assertIn('management', lies(f'outreach-data/{datei}'), datei)

    def test_adressen_zur_liste_fuehren_zum_richtigen_skill(self):
        self.assertNotIn('"E-Mail-Adressen suchen"', beschreibung('outreach-personensuche'))
        self.assertIn('quote_table_fill', lies('outreach-personensuche/SKILL.md'))
        self.assertIn('E-Mail-Adressen zu meiner Liste', beschreibung('outreach-data'))

    def test_kein_lesen_zum_aussortieren_in_den_nachschlageseiten(self):
        for datei in DATEN.rglob('*.md'):
            self.assertNotRegex(datei.read_text(encoding='utf-8'), r'jede Website ansehen|DealSupply-Belegen prüfen', datei.name)
        self.assertIn('die richtige Website einer Firma', lies('outreach-data/SKILL.md'))

    def test_liste_steht_vor_dem_ersten_kauf(self):
        # Echter Lauf vom 25.12.2026: Die Liste kam erst nach dem Kauf.
        self.assertIn('**Zuerst die Liste, vor dem ersten Kauf:**', lies('outreach-data/SKILL.md'))

    def test_handynummern_werden_nicht_versprochen(self):
        self.assertIn('**Telefon ist die Nummer der Firma.** Die einer Person nur laut Angebot', lies('outreach-data/SKILL.md'))
        self.assertIn('Handynummer', lies('outreach-data/references/grenzen.md'))
        teil = lies('outreach-data/references/listenqualitaet.md').split('### Direkte Nummer des Ansprechpartners')[1].split('\n## ')[0]
        for wort in ('in diesem Konto nicht gibt', '`max_credits`', 'LinkedIn', 'Im Zweifel keine Nummer', 'noch vergeben', 'Nie versprechen'):
            self.assertIn(wort, teil)
        self.assertNotRegex(teil, r'\d+([.,]\d+)? Credits?')

    def test_pruefkampagne_fragt_vor_dem_einzigen_platz(self):
        teil = lies('outreach-data/references/listenqualitaet.md').split('## Prüfen lassen')[1].split('\n## ')[0]
        self.assertIn('campaign_limit', teil.split('create_campaign')[0])
        self.assertIn('dieselbe Kampagne', teil)

    def test_unlesbare_umlaute_werden_nie_geraten(self):
        # Simuliertes Gespräch vom 25.12.2026: Claude ergänzte Umlaute „sinngemäß“ und nannte Kunden ohne Website nicht.
        kopf = lies('outreach-data/SKILL.md').split('## Schritt 2')[0]
        self.assertRegex(kopf, r'Unlesbare Umlaute nie raten.{0,60}Windows-1252')
        self.assertRegex(kopf, r'Kunden ohne Website.{0,60}(Zahl|nennen)')
        self.assertIn('Windows-1252', lies('outreach-import/SKILL.md'))

    def test_datei_zum_ergaenzen_loest_den_skill_aus(self):
        # Simuliertes Gespräch vom 25.12.2026: „Ich hab hier 12 Firmen als CSV. Ergänze Telefon …“ lud den Skill nicht.
        text = beschreibung('outreach-data')
        self.assertRegex(text, r'CSV.{0,40}ergänze')
        self.assertNotIn('outreach-import für eine fertige Datei', text)
        self.assertLessEqual(len(text), 1024)

    def test_skizze_der_recherche_nennt_nur_echte_eingaben(self):
        self.assertNotRegex(lies('outreach-research/SKILL.md'), r'write_lead_details\((research|decisionMaker|status)=')

    def test_frage_nach_welchen_firmen_loest_den_skill_aus(self):
        # Echter Lauf vom 25.12.2026: „Welche Firmen haben … gekauft?“ lud den Skill nicht, die Antwort gab ungefragt Rechtshinweise.
        self.assertIn('„welche Firmen …?“', beschreibung('outreach-data'))

    def test_bleibt_dran_statt_um_weiter_zu_bitten(self):
        # Echte Läufe vom 25.12.2026: Claude fragte dreimal in zehn Sekunden und ließ den Kunden dann „weiter“ schreiben.
        text = lies('outreach-data/SKILL.md')
        self.assertRegex(text, r'(?s)Dranbleiben.{0,260}bis es fertig ist')
        self.assertRegex(text, r'Nicht um „weiter“ bitten')

    def test_fragen_nach_kaeufern_und_plattformen_loesen_den_skill_aus(self):
        text = beschreibung('outreach-data')
        self.assertIn('„wer hat … gekauft“', text)
        self.assertLessEqual(len(text), 1024)

    def test_omr_als_weg_fuer_software(self):
        teil = lies('outreach-data/references/rezepte.md')
        self.assertRegex(teil, r'OMR Reviews.{0,400}nur die ersten rund 50')

    def test_ein_ja_deckt_genau_einen_start(self):
        # Gleiche Regel wie start_table_fill und open_data_order auf dem Server.
        for datei in ('SKILL.md', 'references/tabellen.md', 'references/datenkatalog.md'):
            text = lies(f'outreach-data/{datei}')
            self.assertIn('**Ein Ja deckt genau einen Start.**', text, datei)
            self.assertRegex(text, r'solange du es (in diesem Gespräch|hier) noch siehst.{0,20}höchstens 24 Stunden(,? nachdem| danach)', datei)
            self.assertNotIn('sind zwei Schritte', text, datei)
            self.assertNotRegex(text, r'verbraucht vom Ja|verbraucht davon|noch nicht verbraucht', datei)
        self.assertIn('Ein Gesamtbetrag allein reicht nur für den ersten', lies('outreach-data/SKILL.md'))
        # Echter Lauf vom 25.12.2026: Ersatzfirmen waren nötig, sie brauchen vorab einen eigenen Betrag.
        self.assertRegex(lies('outreach-data/SKILL.md').split('## Schritt 0')[0], r'Preis nennen:.{0,80}bis zu 3 Ersatzfirmen 1,5')
        self.assertIn('`vor_dem_ja_sagen` schon kennt', lies('outreach-data/references/datenkatalog.md'))
        for name in ('outreach-personensuche', 'outreach-leads-finden', 'outreach-aehnliche-firmen'):
            self.assertIn('gilt das Ja von dort auch hier, für genau einen Start', lies(f'{name}/SKILL.md'))

    def test_excel_datei_mit_umlauten(self):
        with tempfile.TemporaryDirectory() as ordner:
            k, l = Path(ordner, 'k.csv'), Path(ordner, 'l.csv')
            k.write_text('Firma;Straße;Webseite\nMüller Bau;Königsallee 1;https://www.müller-bau.example\n', encoding='cp1252')
            l.write_text('Firma,Website\nA,xn--mller-bau-q9a.example\nB,neu.example\n', encoding='utf-8')
            r = subprocess.run([sys.executable, '-I', DATEN / 'scripts/ausschluss.py', '--kunden', k, '--leads', l], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr[-200:])
        self.assertEqual([t['lead'] for t in json.loads(r.stdout)['ausschliessen']], ['A'])
        self.assertIn('export_leads', lies('outreach-data/references/listenqualitaet.md').split('## Ausschließen')[1].split('\n## ')[0])

    def test_feldname_einer_quelle_wird_nie_geraten(self):
        # Gespräch C am 25.12.: 24 Credits für fünf leere Zellen, weil der Weg zum Feld geraten war.
        teil = lies('outreach-data/references/tabellen.md').split('## Eine Angabe, für die es keine Suche gibt')[1].split('\n## ')[0]
        self.assertRegex(teil, r'`path` nie raten')
        self.assertLess(teil.index('`run_data_tool`'), teil.index('fünf testen'))
        self.assertIn('kostenlos nachlesen', teil)
        self.assertNotIn('"path": "followers"', teil)
        # Im zweiten Durchgang hat Claude die Unterlage nicht geöffnet: Die Regel steht deshalb auch im Hauptteil.
        schritt6 = lies('outreach-data/SKILL.md').split('## Schritt 6')[1].split('## Schritt 7')[0]
        self.assertRegex(schritt6, r'zwei Schritte \(Schritt 4\)[^\n]*`path` nie raten')
        plan = next(z for z in lies('outreach-data/SKILL.md').splitlines() if z.startswith('| Spalte aus einer Datenquelle'))
        self.assertLess(plan.index('eine Antwort ansehen'), plan.index('`quote_table_fill`'))

    def test_erst_die_kartensuche_klaeren_dann_namen_und_mails(self):
        self.assertRegex(lies('outreach-data/SKILL.md'), r'jedes Mal, auch ohne Fund[^\n]*Namen und E-Mails erst danach')
        schritt = lies('outreach-leads-finden/SKILL.md').split('### 8. Weitersuchen')[1].split('### 9.')[0]
        self.assertIn('nenn dieses Angebot trotzdem dazu', schritt)
        self.assertIn('Ansprechpartner und E-Mails erst suchen, wenn der Nutzer entschieden hat', schritt)


if __name__ == '__main__':
    unittest.main()
