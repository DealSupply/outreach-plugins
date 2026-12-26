"""Funde aus dem Live-Test vom 25.12.2026: Kundendatei mit Name und Ort, werbende Shops, wem Dateiwerte gehören."""
import re
import unittest

from test_datenwege import ref, skill


def abschnitt(text, titel):
    stelle = text.index(titel)
    ebene = re.match(r'#+', titel).group(0)
    rest = text[stelle + len(titel):]
    ende = re.search(rf'^#{{1,{len(ebene)}}} ', rest, re.M)
    return rest[:ende.start()] if ende else rest


class LiveFunde(unittest.TestCase):
    def test_nur_name_und_ort_wird_abgeglichen_bevor_es_in_die_liste_kommt(self):
        text = abschnitt(ref('listenqualitaet.md'), '### Nur Name und Ort in der Datei')
        folge = ['Preis nennen', 'Abgleichen', '`import_leads`']
        self.assertEqual(sorted(text.index(w) for w in folge), [text.index(w) for w in folge])
        for wort in ('`found: true`', '„place_id“', 'offen', '„Ort, Deutschland“'):
            self.assertIn(wort, text)
        self.assertIn('Nur Name und Ort', skill('outreach-import'))
        self.assertIn('Nur Name und Ort', ref('datenkatalog.md'))

    def test_kein_falsches_versprechen_zu_werten_aus_der_datei(self):
        self.assertNotIn('ihre Werte bleiben', skill('outreach-data'))
        text = abschnitt(ref('listenqualitaet.md'), '### Wem die Werte aus der Datei gehören')
        for wort in ('gelten in der App als deine', 'nur nach einem Ja', 'selbst in der App hoch', 'Suchen'):
            self.assertIn(wort, text)
        self.assertIn('Werte aus seiner Datei', ref('tabellen.md'))

    def test_werbende_shops_in_drei_schritten(self):
        text = abschnitt(ref('rezepte.md'), '### Shopify-Shops, die gerade werben')
        folge = ['Werbebibliothek', '/collections/all?sort_by=best-selling', '/policies/legal-notice']
        self.assertEqual(sorted(text.index(w) for w in folge), [text.index(w) for w in folge])
        for wort in ('„page_name“', '„link_url“', 'Sitz', '.de'):
            self.assertIn(wort, text)

    def test_verlangte_angabe_darf_nachgelesen_werden(self):
        regel = 'ausdrücklich verlangte, nachprüfbare Angabe'
        self.assertIn(regel, skill('outreach-data').split('## Schritt 3:')[1].split('## Schritt 4:')[0])
        self.assertIn(regel, ref('listenqualitaet.md'))

    def test_personensuche_stimmt_mit_altem_und_neuem_server(self):
        text = skill('outreach-personensuche')
        for wort in ('Fehlt `loosened`', 'Schließ daraus nichts', '`has_more: true`', '„mehr als 1.000“', 'Steht `per_call` dabei (ältere Server)'):
            self.assertIn(wort, text)
        self.assertNotIn('`loosened` zuerst lesen', text)
        self.assertNotIn('`count` (alle Treffer)', text)


if __name__ == '__main__':
    unittest.main()
