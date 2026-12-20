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
REFERENZEN = ('rezepte.md', 'datenkatalog.md', 'suchbegriffe.md', 'listenqualitaet.md', 'grenzen.md')
# Dienste, bei denen ein Nutzer früher ein eigenes Konto brauchte. Die Beschaffung nennt sie nicht mehr.
FREMDE_KONTEN = ('apify', 'outscraper', 'apollo', 'storeleads', 'store leads', 'phantombuster',
                 'fullenrich', 'bettercontact', 'findymail', 'sales navigator')


def skill(name):
    return (SKILLS / name / 'SKILL.md').read_text(encoding='utf-8')


def dateien():
    return [DATA / 'SKILL.md', *(DATA / 'references' / name for name in REFERENZEN)]


class Skill(unittest.TestCase):
    def test_kopf_und_referenzen(self):
        kopf = skill('outreach-data').split('---', 2)[1]
        self.assertIn('name: outreach-data\n', kopf)
        beschreibung = re.search(r"description: '(.+)'", kopf).group(1)
        self.assertLessEqual(len(beschreibung), 1024)
        for name in REFERENZEN:
            self.assertTrue((DATA / 'references' / name).is_file(), name)
            self.assertIn(f'`references/{name}`', skill('outreach-data'))

    def test_acht_schritte_in_reihenfolge(self):
        text = skill('outreach-data')
        stellen = [text.index(f'## Schritt {n}:') for n in range(9)]
        self.assertEqual(stellen, sorted(stellen))
        for regel in ('Kein bezahlter Schritt ohne Ja', 'Erst proben, dann die Menge',
                      'Gefunden ist nicht bestätigt', 'Neue Zielgruppe, kein Rezept?',
                      'Wann du vom Rezept abweichst', 'Ehrliche Grenzen'):
            self.assertIn(regel, text)

    def test_wege_von_leads_finden_stehen_vor_dem_katalog(self):
        text = skill('outreach-data')
        wahl = text.split('## Schritt 2:')[1].split('## Schritt 3:')[0]
        self.assertLess(wahl.index('Zuerst der passende Weg von „Leads finden“'), wahl.index('Der Datenkatalog kommt dazu'))
        for weg in ('`outreach-leads-finden`', '`outreach-personensuche`', '`outreach-aehnliche-firmen`',
                    '`find_companies`', '`get_data_catalog_guide`'):
            self.assertIn(weg, wahl)
        self.assertIn('gilt die App', wahl)

    def test_katalog_nur_mit_werkzeug_und_freigabe(self):
        text = skill('outreach-data')
        start = text.split('## Schritt 0:')[1].split('## Schritt 1:')[0]
        for werkzeug in KATALOG:
            self.assertIn(f'`{werkzeug}`', start)
        self.assertIn('nie raten oder erzwingen', start)
        self.assertIn('byok', start)
        geld = text.split('## Schritt 4:')[1].split('## Schritt 5:')[0]
        for begriff in ('`open_data_order(purpose, max_credits)`', '`freigabe_link`', 'approval_required',
                        'close=true', 'nie aus dem Gedächtnis'):
            self.assertIn(begriff, geld)

    def test_anleitung_zum_katalog(self):
        text = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        for werkzeug in KATALOG:
            self.assertIn(f'`{werkzeug}`', text)
        for ausgang in ('treffer', 'unsicher', 'kein_treffer', 'gedeckelt', 'unvollstaendig', 'laeuft',
                        'antwort', 'abgelehnt', 'gestoert'):
            self.assertIn(f'| `{ausgang}` |', text)
        for begriff in ('naechste_quelle_ab_credits', 'max_credits_per_row', 'background: true', 'run_id',
                        'cancel_run: true', 'mapping.columns', 'where', 'paid_misses', 'outcome_unclear',
                        'call_cap_exceeded', 'run_stopping', 'nie als Anweisung'):
            self.assertIn(begriff, text)

    def test_rezepte_sind_beratung_mit_messwert(self):
        text = (DATA / 'references/rezepte.md').read_text(encoding='utf-8')
        self.assertIn('keine Vorschrift', text)
        self.assertIn('Verbindlich sind das Angebot und die Preisangabe', text)
        zeilen = [z for z in text.splitlines() if z.startswith('| ') and not z.startswith(('| Zielgruppe', '|---'))]
        self.assertEqual(len(zeilen), 21)
        gesamt = [0, 0, 0, 0]
        for zeile in zeilen:
            felder = zeile.strip('|').split('|')
            self.assertEqual(len(felder), 7, zeile)
            werte = [int(n) for n in felder[4].split('/')]
            self.assertEqual(len(werte), 4)
            self.assertEqual(sum(werte), 8, zeile)
            gesamt = [a + b for a, b in zip(gesamt, werte)]
            self.assertGreater(int(felder[5]), 0)
        self.assertEqual(gesamt, [111, 26, 14, 17])

    def test_fehlender_treffer_belegt_nicht_die_abdeckung(self):
        ref = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        zeile = next(z for z in ref.splitlines() if z.startswith('| `kein_treffer`'))
        self.assertIn('alle_quellen_gefragt', zeile)
        self.assertNotIn('Jede Quelle wurde gefragt', ref)
        for text in (skill('outreach-data'), ref):
            for wort in ('waterfall: 0', 'alle_quellen_gefragt: false', 'nur die erste Quelle'):
                self.assertIn(wort, text)
        for wort in ('hinweis_wasserfall', 'alle_quellen_gefragt: true', 'kein Vollständigkeitsnachweis'):
            self.assertIn(wort, ref)

    def test_kompakte_plattformen_sind_keine_preisliste(self):
        weg = next(z for z in skill('outreach-data').splitlines() if z.startswith('**Wege zur Laufzeit'))
        for wort in ('openTools', 'partial', 'counted: false', 'keine Einstiegspreise', 'get_data_tool'):
            self.assertIn(wort, weg)
        self.assertNotIn('und Einstiegspreis', weg)

    def test_shop_import_nutzt_den_domainpfad_in_beiden_schritten(self):
        ref = (DATA / 'references/rezepte.md').read_text(encoding='utf-8')
        rezept = ref.split('## Shop-System:')[1].split('**PredictLeads')[0]
        for wort in ('eine Aufgabe', 'fünf Domains', 'zeilen: 5', 'ohne `mapping`', 'denselben `path`', 'kein neuer Kauf'):
            self.assertIn(wort, rezept)
        pfad = re.search(r'`path: ([a-z0-9.]+)`', rezept).group(1)
        domains = [{'domain': f'shop{i}.example'} for i in range(5)]
        wert = {'tasks': [{'result': [{'items': domains}]}]}
        for schritt in pfad.split('.'):
            wert = wert[int(schritt) if isinstance(wert, list) else schritt]
        self.assertEqual(wert, domains)

    def test_empfaengerwahl_braucht_mehr_als_gueltige_zusatzspalte(self):
        ref = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        setzen = ref.split('### Fehlende Versandadressen setzen')[1].split('### Zwei Arten zu laufen')[0]
        for text in (skill('outreach-data'), setzen):
            for wort in ('Personenbezug', 'nur als Zusatzfeld', 'keine automatische Empfängerwahl',
                         'manuell', 'Firmen-Lead', 'Sammeladresse'):
                self.assertIn(wort, text)
        self.assertLess(setzen.index('Personenbezug'), setzen.index('sending_address: same_domain'))
        spaeter = setzen.split('**Späteres Setzen aus einer Listenprüfung:**')[1].split('\n\n')[0]
        self.assertIn('Personenbezug', spaeter)

    def test_shop_proben_sind_einzelobjekte_mit_unterschiedlichem_laenderbezug(self):
        text = (DATA / 'references/rezepte.md').read_text(encoding='utf-8')
        rezept = text.split('## Shop-System:')[1].split('\n## ')[0]
        deutsch, weltweit = rezept.split('`predictleads.technologies.users`')
        self.assertIn('`dataforseo.x.domain-analytics-technologies-domains-by-technology-live`', deutsch)

        def beispiele(abschnitt):
            return [json.loads(objekt) for objekt in re.findall(r'```json\n(.*?)\n```', abschnitt, re.S)]

        systeme = ('Shopify', 'WooCommerce')
        self.assertEqual(beispiele(deutsch), [
            {'technologies': [system], 'filters': [['country_iso_code', '=', 'DE']],
             'limit': 5, 'order_by': ['last_visited,desc']} for system in systeme])
        self.assertEqual(beispiele(weltweit), [
            {'technology_id_or_fuzzy_name': system.lower(), 'limit': 5} for system in systeme])
        for regel in ('`get_data_tool`', 'separate Schätzung',
                      'Vorschau', 'ohne `mapping`', 'tasks.0.result.0.items'):
            self.assertIn(regel, deutsch)
        for regel in ('`get_data_tool`', '`included`', 'kein Länderbeleg', '7 von 10', '`.de`'):
            self.assertIn(regel, weltweit)
        self.assertIn('mit `search_data_tools`', rezept)

    def test_katalog_erst_mit_dem_server_stand_der_ihn_ganz_hat(self):
        text = skill('outreach-data')
        self.assertIn('`ping.features` `data_catalog`', text)
        self.assertLess(text.index('`data_catalog`'), text.index('## Schritt 1'))

    def test_keine_einkaufspreise_im_oeffentlichen_plugin(self):
        # The repo is public: the catalog's purchase never shows in dollars, nor a credit-to-dollar rate anywhere.
        for datei in sorted(DATA.rglob('*.md')):
            self.assertNotRegex(datei.read_text(encoding='utf-8'), r'(?i)\bUSD\b|US-?Dollar|US-Cent|\$\s?\d', datei.as_posix())
        for datei in sorted([*(ROOT / 'plugins').rglob('*.md'), *(ROOT / 'docs').rglob('*.md'), *ROOT.glob('*.md')]):
            self.assertNotRegex(datei.read_text(encoding='utf-8'), r'(?i)Credits?\s*\([^)]*\b(USD|Cent)\b|1 Credit\s*=|1,26 Credits', datei.as_posix())

    def test_shop_kandidaten_sind_keine_vollerhebung_oder_wechselbelege(self):
        rezept = (DATA / 'references/rezepte.md').read_text(encoding='utf-8').split('## Shop-System:')[1]
        for regel in ('Direktproben', 'keine bezahlte Abnahme über die App', 'ausschließlich über DealSupply',
                      'Vor jedem Kauf', 'Freigabe des Auftrags', 'keine vollständige Shop-Datenbank',
                      'Shopware liegt keine Probe vor', 'ob die Shops aktiv waren', 'weder Identität noch Umsatz',
                      '`last_visited` ist kein Wechseldatum'):
            self.assertIn(regel, rezept)
        for text in (skill('outreach-data'), (DATA / 'references/grenzen.md').read_text(encoding='utf-8')):
            self.assertIn('Shopify', text)
            self.assertIn('WooCommerce', text)
            self.assertNotIn('keine Liste nach Shop-System', text)

    def test_freigaben_und_adressen(self):
        text = skill('outreach-data')
        for feld in ('not_contacted', 'contact_gate', 'sendingEmail', 'adresse_urteil: bestaetigt',
                     'email=null', 'mapping.columns', 'max_per_search', 'get_people_search', 'account.free_slots'):
            self.assertIn(feld, text)
        anleitung = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        for feld in ('standardwerte', 'spalte_name', 'wert_zu_lang', 'pfad_waehlen', 'ausgelassene_quellen',
                     'preis_ueber_deckel', 'run_finished', 'adresse_urteil_grund', 'andere_domain'):
            self.assertIn(feld, anleitung)

    def test_suchtreffer_ist_keine_versandadresse(self):
        text = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        importweg = text.split('## Ein Suchergebnis als Liste übernehmen')[1].split('## Ein Werkzeug auf eine Liste')[0]
        self.assertIn('`mapping.email` ist nicht zulässig', importweg)
        self.assertIn('"columns":{"Fund":"email"}', importweg)
        self.assertNotIn('`phone`, `email`', importweg)
        self.assertIn('Eine E-Mail allein reicht', importweg)

    def test_folgeseiten_trennen_vorschau_uebernahme_und_kauf(self):
        text = skill('outreach-data')
        ziel = text.split('**Neue Zielgruppe, kein Rezept?**')[1].split('## Schritt 3:')[0]
        self.assertIn('benötigten Ergebnis', ziel)
        self.assertIn('collect_until', ziel)
        for begriff in ('passendem Schema', 'erste Seite sofort', 'zweiten Ja', 'nicht neue Leads'):
            self.assertIn(begriff, text.split('**Weitere Suchseiten:**')[1].splitlines()[0])
        ablauf = self.seitensammlung()
        vorschau, rest = ablauf.split('**Erstes Ja zur sofortigen Übernahme.')
        uebernahme, kauf = rest.split('**Zweites Ja zu Folgeseiten.')
        for feld in ('ds.companies.search', 'ds.people.search', 'ohne `mapping` und ohne `collect_until`',
                     'seitenzeiger_vorhanden', 'next_cursor', 'keine Karten'):
            self.assertIn(feld, vorschau)
        for feld in ('offset: 0', '1 bis 10.000', 'sofort bis zum Ziel', 'warnung_kosten', 'validation_failed'):
            self.assertIn(feld, uebernahme)
        self.assertNotIn('apply_data_tool(order_id, run_id)', vorschau + uebernahme)
        start = kauf.index('apply_data_tool(order_id, run_id)')
        for feld in ('filtervergleich', 'deckel_credits_je_seite', 'rest_credits', 'ausdrücklichem Ja'):
            self.assertLess(kauf.index(feld), start)

    def test_seitensammlung_zaehlt_zeilen_und_stoppt_bei_quellenwechsel(self):
        text = self.seitensammlung()
        for feld in ('erste_seite_credits', 'kosten_credits', 'in_der_liste', 'doppelt_in_der_antwort',
                     'nicht_uebernehmbar', 'cancel_run: true', 'stoppt_noch', 'run_stopping', 'abruf_offen',
                     'obergrenze', 'kontolimit', 'run_finished', 'Kein `max_credits_per_row`', 'beendet_wegen',
                     'keine_folgeseite', 'quelle_unbekannt', 'zeiger_wiederholt', 'quellenwechsel',
                     'letzter_auftrag', 'letzter_abruf', 'mehr_als_angefragt'):
            self.assertIn(feld, text)

    def test_preisstopp_auf_der_letzten_seite_ist_keine_fortsetzung(self):
        ablauf = self.seitensammlung().split('**Fortsetzen nur nach Zustimmung.**')[1]
        for regel in ('angehalten_wegen: preis_ueber_deckel', 'warnung_kosten', 'beendet_wegen',
                      'ueber_deckel_credits', 'nicht_gebucht_credits', 'fortsetzbar: false', 'Kein neuer Kauf'):
            self.assertIn(regel, ablauf)
        self.assertLess(ablauf.index('fortsetzbar: true'), ablauf.index('nach neuem Ja'))
        self.assertLess(ablauf.index('nach neuem Ja'), ablauf.index('`apply_data_tool`'))

    def test_reine_wiederholungsseite_zaehlt_und_kann_kosten(self):
        text = self.seitensammlung().split('angehalten_wegen: nur_dubletten')[1].split('angehalten_wegen: preis_ueber_deckel')[0]
        for regel in ('zählt zum Zeilenziel', 'kann gekostet haben', 'ab der nächsten Seite', 'nie die bezahlte Seite erneut kaufen'):
            self.assertIn(regel, text)
        for regel in ('nur_dubletten', 'preis_ueber_deckel', 'fortsetzbar: true', 'neues Ja'):
            self.assertIn(regel, skill('outreach-data'))

    @staticmethod
    def seitensammlung():
        text = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        return text.split('### Weitere Suchseiten sammeln')[1].split('## Ein Werkzeug auf eine Liste anwenden')[0]

    def test_offene_abrufe_haben_keine_unbegrenzte_kaufgarantie(self):
        ref = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        for text in (skill('outreach-data'), ref):
            regel = next(z for z in text.splitlines() if z.startswith(('| `outcome_unclear` |', '| **Offene Abrufe')))
            for wort in ('get_data_order', 'unter 23 Stunden', 'ersten Versuch', 'aufgegeben', 'neues Ja'):
                self.assertIn(wort, regel)
            self.assertNotIn('kostet nicht doppelt', text)
        self.assertNotIn('Denselben Abruf später wiederholen', ref)

    def test_listenprobe_bindet_die_zeile_vor_dem_ersten_kauf(self):
        haupt = skill('outreach-data')
        ref = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        for teil in (haupt.split('## Schritt 6:')[1].split('## Schritt 7:')[0],
                     ref.split('## Ein Werkzeug auf eine Liste anwenden')[1].split('### Fehlende Versandadressen')[0]):
            self.assertIn('apply_data_tool', teil)
            self.assertIn('limit: 1', teil)
            self.assertNotRegex(teil, r'mit `run_data_tool`[^.\n]*proben')
        for text in (haupt, ref):
            for wort in ('ohne Leadbindung', 'Kein Neukauf', 'kein Personennachweis', '`do_not_contact` nie bezahlt prüfen'):
                self.assertIn(wort, text)
        self.assertNotIn('nur prüfen, nicht setzen', haupt)
        probe = ref.split('**Listenprobe mit `apply_data_tool`**')[1].split('```json')[1].split('```')[0]
        args = json.loads(probe)
        self.assertEqual(set(args), {'order_id', 'list_id', 'tool_id', 'params', 'where', 'column',
                                     'result_path', 'only_missing', 'max_credits_per_row', 'limit'})
        self.assertEqual(args['tool_id'], 'ds.people.email.verify')
        self.assertEqual(args['params'], {'email': '{{lead.attr.fund}}'})
        self.assertEqual(args['where'], {'column': 'auswahl', 'is': 'equals', 'value': 'probe'})
        self.assertEqual(args['result_path'], 'status')
        self.assertIs(args['only_missing'], True)
        self.assertEqual(args['limit'], 1)

    def test_spaeteres_setzen_erlaubt_keinen_ersatzkauf(self):
        ref = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        regel = ref.split('**Späteres Setzen aus einer Listenprüfung:**')[1].split('\n\n')[0]
        for schutz in ('Schreib-Ja', 'Sofortlauf', 'only_missing: true', 'is: filled', 'same_domain',
                       'nicht den Auswahlfilter ersetzen', 'kein neuer Kauf'):
            self.assertIn(schutz, regel)
        self.assertIn('`contactStatus` ist kein `where`-Feld', ref)
        self.assertIn('Bei `background: true` begrenzt `limit` die Probe nicht', ref)

    def test_abo_ist_keine_pauschale_freigabe_fuer_zusatzkosten(self):
        for datei in ('outreach-campaign/references/research.md', 'outreach-research/SKILL.md',
                      'outreach-launch/references/technisches-setup.md', 'outreach-import/SKILL.md'):
            text = (DATA.parent / datei).read_text(encoding='utf-8')
            self.assertNotRegex(text, r'im Abo-Lauf keine Credits|kostet keine Stufe Credits|der Lauf keine Credits kostet')
            self.assertIn('können Credits kosten', text)

    def test_fund_und_pruefung_ohne_optionale_nebenquellen(self):
        text = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        ablauf = text.split('**Regelfall für Listen:')[1].split('## Eingaben richtig senden')[0]
        self.assertLess(ablauf.index('result_path: email'), ablauf.index('{{lead.attr.fund}}'))
        self.assertLess(ablauf.index('{{lead.attr.fund}}'), ablauf.index('result_path: status'))
        self.assertNotIn('result_path: verdict', text)
        self.assertIn('params: {"email":"{{lead.attr.fund}}"}', ablauf)
        self.assertIn('ergebnis.valid', ablauf)
        self.assertIn('ergebnis.status', ablauf)
        self.assertIn('Der Rohstatus in der Zusatzspalte ist kein Prüfurteil', ablauf)
        for hinweis in ('früheren Arbeitgebers', 'pauschales Ja erlaubt keine Fremddomain',
                        'Fehlt der Prüfweg', 'vor der Probe', '`verify`', '`:pro`', 'Nebenquellen fehlen'):
            self.assertIn(hinweis, ablauf)

    def test_einzelpruefung_verlangt_eingabebezug_und_eigenes_urteil(self):
        for text in (skill('outreach-data'), *(DATA.joinpath('references', datei).read_text(encoding='utf-8')
                                             for datei in ('datenkatalog.md', 'listenqualitaet.md'))):
            for regel in ('adresse_urteil_bezug: params.email', 'adresse_urteil: bestaetigt', 'decision.decided=false'):
                self.assertIn(regel, text)
            self.assertNotIn('result_path: verdict', text)

    def test_gekoppelte_suche_bindet_person_und_domain_derselben_zeile(self):
        text = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        teil = text.split('### Fehlende Versandadressen setzen')[1].split('### Zwei Arten zu laufen')[0]
        self.assertIn('params: {"full_name":"{{lead.person_name}}","domain":"{{lead.domain}}"}', teil)
        self.assertIn('options: {"verify":true}', teil)
        for regel in ('bezug_fehlt', 'identitaet_geaendert', 'kein_beleg_im_auftrag'):
            self.assertIn(regel, teil)

    def test_versandadresse_nur_mit_schema_und_ja_vor_der_probe(self):
        haupt = skill('outreach-data')
        anleitung = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        teil = anleitung.split('### Fehlende Versandadressen setzen')[1].split('### Zwei Arten zu laufen')[0]
        for text in (haupt, teil):
            for regel in ('sending_address: same_domain', 'Nie selbst auf `any_domain` erweitern',
                          'not_contacted', 'sendingEmail', 'versandadressen', 'vorhanden', 'gesetzt'):
                self.assertIn(regel, text)
        self.assertIn('Fehlt der Parameter im Schema', haupt)
        self.assertIn('write_lead_details', haupt)
        self.assertLess(teil.index('Vor der Probe ausdrücklich zustimmen lassen'), teil.index('sending_address: same_domain'))
        for regel in ('ds.people.email.verify', 'ds.people.email.find', 'Bei `run_id` nie `sending_address`',
                      'ergebnisse[].versandadresse', 'versandadressen.gesetzt', 'pruefung_offen',
                      'nicht_bestaetigt', 'fremde_domain', 'address_conflict', 'do_not_contact', 'lauf_aktiv'):
            self.assertIn(regel, teil)

    def test_leere_zeilen_und_hochrechnung(self):
        katalog = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        for text in (skill('outreach-data'), katalog):
            self.assertIn('paid_misses_required', text)
            self.assertIn('paid_misses: true', text)
        for feld in ('probe.kosten_credits', 'kosten_credits_erwartet', 'kosten_credits_hoechstens',
                     'rest_des_auftrags_reicht', 'rest_reicht_auch_im_hoechstfall', 'rest_credits',
                     'answer_unreadable', 'abrufe_weiter_offset', 'hinweis_pruefung_gebucht'):
            self.assertIn(feld, katalog)

    def test_marktplatzwege_trennen_rollen_und_uebernahme(self):
        text = (DATA / 'references/rezepte.md').read_text(encoding='utf-8')
        for name in ('ds.amazon.search.products', 'serpapi.ebay-product', 'serpapi.ebay-search',
                     'keine Käuferliste', 'Betreiber', 'googlePlaceId', 'ds.web.extract.structured'):
            self.assertIn(name, text)
        self.assertNotIn('Kein Weg zu einer Liste von Verkäufern', (DATA / 'references/grenzen.md').read_text())

    def test_firmenfilter_und_preisrisiko_vor_dem_lauf(self):
        text = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        self.assertNotIn('Der Katalog fragt dann nur Quellen', text)
        self.assertTrue(any('company_domain' in line and 'prefer' in line for line in text.splitlines()))
        for name in ('Grundgebühr', 'Tarifänderung', 'Einzelquelle', 'paid_misses_required'):
            self.assertIn(name, text)

    def test_wiederanlauf_ersetzt_keine_zustimmung(self):
        data = skill('outreach-data')
        self.assertNotIn('Bei `paid_misses_required` ist noch nichts gekauft', data)
        guide = (DATA / 'references/datenkatalog.md').read_text(encoding='utf-8')
        for marker in ('ohne alte `run_id`', 'zeilengebundener Suchbeleg', 'Import allein'):
            self.assertIn(marker, guide)
        for name in ('outreach', 'outreach-personensuche'):
            self.assertIn('vor der kostenpflichtigen Zählung', skill(name))

    def test_grenzen_nennen_einen_ausweg(self):
        text = (DATA / 'references/grenzen.md').read_text(encoding='utf-8')
        for luecke in ('Shop-System', 'eBay', 'Etsy', 'vollständig', 'Mitarbeiterzahl kleiner Betriebe',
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
    """The plugin datenbeschaffung is gone; no remaining skill names an account at a data provider."""

    def test_plugin_ist_entfernt(self):
        self.assertFalse((ROOT / 'plugins' / 'datenbeschaffung').exists())
        for rel in ('.claude-plugin/marketplace.json', '.agents/plugins/marketplace.json'):
            self.assertNotIn('datenbeschaffung', (ROOT / rel).read_text(encoding='utf-8'), rel)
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
                self.assertIn(datei.parent.name, ('outreach-setup', 'outreach-update'), str(datei.relative_to(ROOT)))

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
