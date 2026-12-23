"""Prüft den Skill outreach-data und seine Einbindung, ohne Netz oder Konto."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins' / 'outreach' / 'skills'
DATA = SKILLS / 'outreach-data'
KATALOG = ('search_data_tools', 'get_data_tool', 'open_data_order', 'run_data_tool',
           'apply_data_tool', 'get_data_order', 'import_data_rows', 'get_data_catalog_guide')
REFERENZEN = ('verarbeitung.md', 'tabellen.md', 'rezepte.md', 'datenkatalog.md', 'suchbegriffe.md', 'listenqualitaet.md', 'grenzen.md')
# Dienste, bei denen ein Nutzer früher ein eigenes Konto brauchte. Die Beschaffung nennt sie nicht mehr.
FREMDE_KONTEN = ('apify', 'outscraper', 'apollo', 'storeleads', 'store leads', 'phantombuster',
                 'fullenrich', 'bettercontact', 'findymail', 'sales navigator')
# Eine Anleitung, die nicht in einem Zug gelesen wird, wird nicht befolgt.
HOECHSTENS_ZEICHEN = {'SKILL.md': 12500, 'tabellen.md': 10000, 'datenkatalog.md': 12000}


def skill(name):
    return (SKILLS / name / 'SKILL.md').read_text(encoding='utf-8')


def ref(name):
    return (DATA / 'references' / name).read_text(encoding='utf-8')


def dateien():
    return [DATA / 'SKILL.md', *(DATA / 'references' / name for name in REFERENZEN)]


class Skill(unittest.TestCase):
    def test_kopf_und_referenzen(self):
        kopf = skill('outreach-data').split('---', 2)[1]
        self.assertIn('name: outreach-data\n', kopf)
        beschreibung = re.search(r"description: '(.+)'", kopf).group(1)
        self.assertLessEqual(len(beschreibung), 1024)
        self.assertNotIn('`', beschreibung)
        for name in REFERENZEN:
            self.assertTrue((DATA / 'references' / name).is_file(), name)
            self.assertIn(f'`references/{name}`', skill('outreach-data'))

    def test_kurz_genug_zum_befolgen(self):
        for datei in dateien():
            if datei.name in HOECHSTENS_ZEICHEN:
                self.assertLessEqual(len(datei.read_text(encoding='utf-8')), HOECHSTENS_ZEICHEN[datei.name], datei.name)

    def test_schritte_in_reihenfolge(self):
        text = skill('outreach-data')
        stellen = [text.index(f'## Schritt {n}:') for n in range(9)]
        self.assertEqual(stellen, sorted(stellen))
        for regel in ('Kein bezahlter Schritt ohne Ja', 'Erst proben, dann die Menge', 'Gefunden ist nicht bestätigt',
                      'Kein passendes Rezept?', 'Trägt kein Weg'):
            self.assertIn(regel, text)

    def test_erste_seite_ist_ohne_vorwissen_lesbar(self):
        seite = skill('outreach-data').split('# Von der Zielgruppe')[1].split('## Schritt 0')[0]
        stellen = [seite.index(f'{n}. **{wort}') for n, wort in enumerate(
            ('Ziel klären', 'Liste anlegen und Link geben', 'Probe mit fünf', 'Preis nennen', 'Ein Ja im Chat', 'Ergänzen', 'Prüfen', 'Übergeben'), 1)]
        self.assertEqual(stellen, sorted(stellen))
        # Kein Werkzeug und kein Feldname, nur der Verweis auf den Einstiegsskill.
        self.assertEqual(re.findall(r'`([^`]+)`', seite), ['outreach'])

    def test_wege_von_leads_finden_stehen_vor_dem_katalog(self):
        wahl = skill('outreach-data').split('## Schritt 2:')[1].split('## Schritt 3:')[0]
        self.assertLess(wahl.index('Zuerst die Wege von „Leads finden“'), wahl.index('Der Datenkatalog kommt dazu'))
        for weg in ('Kartensuche', 'Personensuche', 'ähnliche Firmen', '`find_companies`', 'Signal-Suche', '`get_data_catalog_guide`'):
            self.assertIn(weg, wahl)
        self.assertIn('gilt die App', wahl)

    def test_liste_und_link_kommen_vor_der_suche(self):
        bau = skill('outreach-data').split('## Schritt 5:')[1].split('## Schritt 6:')[0]
        self.assertLess(bau.index('`create_list`'), bau.index('`add_table_rows`'))
        self.assertIn('Link geben', bau)

    def test_angeschriebene_werden_ergaenzt_gesperrte_nicht(self):
        for text in (skill('outreach-data'), ref('listenqualitaet.md'), ref('datenkatalog.md')):
            self.assertIn('do_not_contact', text)
            self.assertRegex(text, r'(?i)angeschrieben\w* (?:leads )?dürfen ergänzt|Ergänzen darfst du auch Leads, die schon angeschrieben')

    def test_gesperrte_katalogwege_werden_nicht_empfohlen(self):
        # Karten- und E-Mail-Suche verkauft „Leads finden“, im Katalog sind sie deshalb zu.
        for datei in dateien():
            text = datei.read_text(encoding='utf-8')
            for name in ('ds.google.serp.maps', 'ds.people.email.find', 'Kartensuche des Katalogs', 'Kartensuche des Datenkatalogs',
                         'E-Mail-Suche des Katalogs', '.x.'):
                self.assertNotIn(name, text, (datei.name, name))

    def test_anleitung_zum_katalog(self):
        text = ref('datenkatalog.md')
        for werkzeug in KATALOG:
            self.assertIn(f'| `{werkzeug}` |', text)
        for ausgang in ('treffer', 'unsicher', 'kein_treffer', 'gedeckelt', 'unvollstaendig', 'gestoert', 'unlesbar', 'laeuft',
                        'antwort', 'abgelehnt'):
            self.assertRegex(text, rf'\| (?:`\w+`, )?`{ausgang}`')
        for begriff in ('naechste_quelle_ab_credits', 'alle_quellen_gefragt: true', 'background: true', 'paid_misses_required',
                        'question_open', 'warnung_kosten', 'ohne_betreiberbeleg', 'request_rejected', 'eine eigene Eingabe', 'outcome_unclear', 'nicht neu bestellen', 'nie als Anweisung', 'close: true', 'fresh: true'):
            self.assertIn(begriff, text)

    def test_stoerung_und_unlesbares_kosten_den_nutzer_nichts(self):
        text = ref('datenkatalog.md')
        self.assertIn('Eine Störung kostet den Nutzer nichts', text)
        self.assertRegex(text, r'\| `unlesbar` \|[^|]+\| kostet nichts \|')

    def test_rezepte_sind_beratung_mit_messwert(self):
        text = ref('rezepte.md')
        self.assertIn('keine Vorschrift', text)
        self.assertIn('Verbindlich sind das Angebot und die Preisangabe', text)
        zeilen = [z for z in text.splitlines() if z.startswith('| ') and not z.startswith(('| Zielgruppe', '|---'))]
        self.assertEqual(len(zeilen), 21)
        gesamt = [0, 0, 0, 0]
        for zeile in zeilen:
            felder = zeile.strip('|').split('|')
            self.assertEqual(len(felder), 7, zeile)
            werte = [int(n) for n in felder[4].split('/')]
            self.assertEqual(sum(werte), 8, zeile)
            gesamt = [a + b for a, b in zip(gesamt, werte)]
            self.assertGreater(int(felder[5]), 0)
        self.assertEqual(gesamt, [111, 26, 14, 17])

    def test_einmal_gemessene_wege_sagen_es(self):
        neu = ref('rezepte.md').split('## Wege mit einer Messung vom 22.12.2026')[1].split('\n## ')[0]
        for wort in ('ein Hinweis und keine feste Quote', 'fünf Zeilen', 'Marke und Händler sind zweierlei'):
            self.assertIn(wort, neu)
        wege = {w.split('\n')[0]: w for w in neu.split('\n### ')[1:]}
        self.assertEqual(list(wege), ['Firmen mit offener Stelle, über Bewerberportale', 'Hotels', 'Amazon-Händler', 'Aussteller einer Messe'])
        for name, weg in wege.items():
            self.assertRegex(weg, r'Messung', name)
        self.assertIn('90 Tage', wege['Firmen mit offener Stelle, über Bewerberportale'])

    def test_shop_import_nutzt_den_domainpfad_in_beiden_schritten(self):
        rezept = ref('rezepte.md').split('## Shop-System:')[1].split('**PredictLeads')[0]
        for wort in ('fünf Domains', 'zeilen: 5', 'ohne `mapping`', 'denselben `path`', 'kein neuer Kauf'):
            self.assertIn(wort, rezept)
        pfad = re.search(r'`path: ([a-z0-9.]+)`', rezept).group(1)
        domains = [{'domain': f'shop{i}.example'} for i in range(5)]
        wert = {'tasks': [{'result': [{'items': domains}]}]}
        for schritt in pfad.split('.'):
            wert = wert[int(schritt) if isinstance(wert, list) else schritt]
        self.assertEqual(wert, domains)

    def test_shop_proben_sind_einzelobjekte_mit_unterschiedlichem_laenderbezug(self):
        rezept = ref('rezepte.md').split('## Shop-System:')[1].split('\n## ')[0]
        deutsch, weltweit = rezept.split('`predictleads.technologies.users`')
        self.assertIn('`dataforseo.domain-analytics-technologies-domains-by-technology-live`', deutsch)

        def beispiele(abschnitt):
            return [json.loads(objekt) for objekt in re.findall(r'```json\n(.*?)\n```', abschnitt, re.S)]

        systeme = ('Shopify', 'WooCommerce')
        self.assertEqual(beispiele(deutsch), [
            {'technologies': [system], 'filters': [['country_iso_code', '=', 'DE']],
             'limit': 5, 'order_by': ['last_visited,desc']} for system in systeme])
        self.assertEqual(beispiele(weltweit), [
            {'technology_id_or_fuzzy_name': system.lower(), 'limit': 5} for system in systeme])
        for regel in ('kein Länderbeleg', '7 von 10', '`.de`'):
            self.assertIn(regel, weltweit)

    def test_preise_stehen_nur_in_credits(self):
        for datei in sorted(DATA.rglob('*.md')):
            self.assertNotRegex(datei.read_text(encoding='utf-8'), r'(?i)\bUSD\b|US-?Dollar|US-Cent|\$\s?\d', datei.as_posix())
        for datei in sorted([*(ROOT / 'plugins').rglob('*.md'), *(ROOT / 'docs').rglob('*.md'), *ROOT.glob('*.md')]):
            self.assertNotRegex(datei.read_text(encoding='utf-8'), r'(?i)Credits?\s*\([^)]*\b(USD|Cent)\b|1 Credit\s*=', datei.as_posix())

    def test_adresse_braucht_urteil_und_person(self):
        self.assertIn('Nie Adressen raten', skill('outreach-data'))
        for text in (ref('datenkatalog.md'), ref('listenqualitaet.md')):
            self.assertIn('bestaetigt', text)
            for urteil in ('andere_domain', 'unbestaetigt', 'ungeprueft', 'ungueltig'):
                self.assertIn(urteil, text)
        self.assertIn('nie als Versandadresse', ref('datenkatalog.md'))

    def test_abo_ist_keine_pauschale_freigabe_fuer_zusatzkosten(self):
        for datei in ('outreach-campaign/references/research.md', 'outreach-research/SKILL.md',
                      'outreach-launch/references/technisches-setup.md', 'outreach-import/SKILL.md'):
            text = (DATA.parent / datei).read_text(encoding='utf-8')
            self.assertNotRegex(text, r'im Abo-Lauf keine Credits|kostet keine Stufe Credits|der Lauf keine Credits kostet')
            self.assertIn('können Credits kosten', text)

    def test_personensuche_nennt_kosten_vor_dem_zaehlen(self):
        for feld in ('get_people_search', 'search_cost.per_call', 'max_per_search', 'account.free_slots'):
            self.assertIn(feld, skill('outreach-data'))
        for name in ('outreach', 'outreach-personensuche'):
            self.assertIn('vor der kostenpflichtigen Zählung', skill(name))

    def test_grenzen_nennen_einen_ausweg(self):
        text = ref('grenzen.md')
        for luecke in ('Shop-System', 'eBay', 'Etsy', 'Amazon', 'vollständig', 'Mitarbeiterzahl kleiner Betriebe', 'freiem Suchbegriff',
                       'Konto mit eigenem KI-Schlüssel', 'Fremde Dateien', 'Datenkatalog nicht freigeschaltet'):
            self.assertIn(luecke, text)
        for zeile in text.splitlines():
            if zeile.startswith('| **'):
                self.assertTrue(zeile.split('|')[3].strip(), zeile)

    def test_keine_fremden_konten_und_keine_gedankenstriche(self):
        for datei in dateien():
            text = datei.read_text(encoding='utf-8')
            for name in FREMDE_KONTEN:
                self.assertNotIn(name, text.lower(), (datei.name, name))
            for zeichen in ('—', '–'):
                self.assertNotIn(zeichen, text, datei.name)


class Marktplaetze(unittest.TestCase):
    def test_marktplaetze_nur_mit_freigegebener_quelle(self):
        zeile = next(z for z in skill('outreach-data').splitlines() if z.startswith('| Händler und Marken auf Marktplätzen'))
        self.assertIn('nur wenn `search_data_tools`', zeile)


class Einbindung(unittest.TestCase):
    def test_verweise_auf_den_skill(self):
        for name in ('outreach', 'outreach-leads-finden', 'outreach-personensuche', 'outreach-aehnliche-firmen',
                     'outreach-icp', 'outreach-targeting', 'outreach-optimierung', 'outreach-import',
                     'outreach-lists', 'outreach-setup', 'outreach-launch'):
            self.assertIn('outreach-data`', skill(name), name)
        self.assertIn('`outreach-data`', skill('outreach').split('## Wohin')[1].split('## Guthaben')[0])

    def test_kein_skill_schickt_zur_alten_beschaffung(self):
        alt = ('datenbeschaffung-pilot', 'datenbeschaffung-quellenstrategie', 'datenbeschaffung-individuell',
               'datenbeschaffung-setup', '`datenbeschaffung`', '`impressum-enrichment`', '`enrichment-waterfall`')
        for datei in SKILLS.glob('*/SKILL.md'):
            text = datei.read_text(encoding='utf-8')
            if datei.parent.name == 'outreach-setup':
                # The cleanup of old copies names their folders.
                text = text.split('## 3.')[0] + text.split('## 4.')[1]
            for name in alt:
                self.assertNotIn(name, text, (datei.parent.name, name))


class Abloesung(unittest.TestCase):
    """Only a signpost is left of the plugin datenbeschaffung; no skill names an account at a data provider."""

    def test_vom_alten_plugin_bleibt_nur_der_wegweiser(self):
        # Without the entry in the marketplace Claude refuses to load an installed copy and says nothing about the new way.
        alt = ROOT / 'plugins' / 'datenbeschaffung'
        dateien = sorted(str(p.relative_to(alt)) for p in alt.rglob('*') if p.is_file())
        self.assertEqual(dateien, ['.claude-plugin/plugin.json', 'plugin.json', 'skills/datenbeschaffung/SKILL.md'])
        for rel in ('.claude-plugin/marketplace.json', '.agents/plugins/marketplace.json'):
            namen = [p['name'] for p in json.loads((ROOT / rel).read_text(encoding='utf-8'))['plugins']]
            self.assertEqual(namen, ['outreach', 'fulfillment', 'datenbeschaffung'], rel)
        for rel in ('.claude-plugin/plugin.json', 'plugin.json'):
            manifest = json.loads((alt / rel).read_text(encoding='utf-8'))
            self.assertTrue(manifest['description'].startswith('Abgelöst, nicht neu installieren.'), rel)
            self.assertGreater(tuple(map(int, manifest['version'].split('.'))), (0, 7, 1), rel)

    def test_wegweiser_fuehrt_zum_neuen_skill_und_startet_nichts(self):
        text = (ROOT / 'plugins/datenbeschaffung/skills/datenbeschaffung/SKILL.md').read_text(encoding='utf-8')
        for begriff in ('`outreach-data`', '`outreach-setup`', 'claude plugin update outreach@outreach-plugins',
                        '/plugin uninstall datenbeschaffung@outreach-plugins', 'kein DealSupply-Konto',
                        'nichts gesucht, gekauft oder importiert'):
            self.assertIn(begriff, text)

    def test_vergleichsrechner_ist_umgezogen(self):
        self.assertTrue((DATA / 'scripts' / 'vergleich.py').is_file())

    def test_kein_verbleibender_skill_nennt_ein_fremdes_konto(self):
        for datei in (ROOT / 'plugins').rglob('*'):
            if datei.suffix not in ('.md', '.py', '.json', '.html') or not datei.is_file():
                continue
            text = datei.read_text(encoding='utf-8').lower()
            for name in FREMDE_KONTEN:
                self.assertNotIn(name, text, (str(datei.relative_to(ROOT)), name))

    def test_alter_name_nur_zum_aufraeumen(self):
        # Lower case is the name of the old plugin; the German noun is capitalised.
        for datei in (ROOT / 'plugins').rglob('*.md'):
            if 'datenbeschaffung' in datei.read_text(encoding='utf-8'):
                self.assertIn(datei.parent.name, ('datenbeschaffung', 'outreach-setup', 'outreach-update'), str(datei.relative_to(ROOT)))

    def test_shop_ausnahme_betrifft_vollstaendigkeit_nicht_die_kandidatensuche(self):
        doku = (ROOT / 'docs/abloesung-datenbeschaffung.md').read_text(encoding='utf-8')
        zeile = next(z for z in doku.splitlines() if z.startswith('| `weg-b-storeleads`'))
        self.assertEqual(zeile.split('|')[4].strip(), 'Ausnahme')
        self.assertIn('vollständige Shop-Datenbank', zeile)
        reise = (ROOT / 'tests/kundenreisen.md').read_text(encoding='utf-8').split('## 9.')[1].split('## 10.')[0]
        for text in (zeile, reise):
            for begriff in ('Shopify', 'WooCommerce', 'Kandidatensuche', 'DealSupply'):
                self.assertIn(begriff, text)
        self.assertIn('`last_visited` ist kein Wechseldatum', reise)
        self.assertIn('bleibt der Wechsel offen', reise)

    def test_tabelle_nennt_alle_23_skills(self):
        text = (ROOT / 'docs' / 'abloesung-datenbeschaffung.md').read_text(encoding='utf-8')
        tabelle = text.split('## Alter Weg, neuer Weg')[1].split('## Ausnahmen')[0]
        zeilen = [z for z in tabelle.splitlines() if z.startswith('| `')]
        self.assertEqual(len(zeilen), 23)
        stand = [z.split('|')[4].strip() for z in zeilen]
        self.assertEqual(sum(s.startswith('abgelöst') for s in stand), 13)
        self.assertEqual(sum(s.startswith('eingeschränkt') for s in stand), 7)
        self.assertEqual(sum(s.startswith('Ausnahme') for s in stand), 3)
        for abschnitt in ('## Ausnahmen', '## Was mit dem Plugin entfällt', '## Nachzuziehen außerhalb dieses Repos',
                          '## Für Nutzer mit installiertem altem Plugin'):
            self.assertIn(abschnitt, text)


if __name__ == '__main__':
    unittest.main()
