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
# Eine Anleitung, die nicht in einem Zug gelesen wird, wird nicht befolgt. In den Testgesprächen las Claude nur
# SKILL.md und keine Nachschlageseite: Was immer gilt, steht deshalb dort, auch wenn sie dadurch etwas länger ist.
HOECHSTENS_ZEICHEN = {'SKILL.md': 13000, 'tabellen.md': 10000, 'datenkatalog.md': 12000}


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
                      'Keine Quelle, keine Liste'):
            self.assertIn(regel, text)

    def test_erste_seite_ist_ohne_vorwissen_lesbar(self):
        seite = skill('outreach-data').split('# Von der Zielgruppe')[1].split('## Schritt 0')[0]
        stellen = [seite.index(f'{n}. **{wort}') for n, wort in enumerate(
            ('Ziel klären', 'Liste anlegen und Link geben', 'Probe mit fünf', 'Preis nennen', 'Ein Ja im Chat', 'Ergänzen', 'Übergeben'), 1)]
        self.assertEqual(stellen, sorted(stellen))
        # Kein Werkzeug und kein Feldname, nur Verweise auf andere Skills.
        self.assertEqual(re.findall(r'`([^`]+)`', seite), ['outreach', 'outreach-import'])

    def test_wege_von_leads_finden_stehen_vor_dem_katalog(self):
        wahl = skill('outreach-data').split('## Schritt 2:')[1].split('## Schritt 3:')[0]
        self.assertLess(wahl.index('Zuerst die Wege von „Leads finden“'), wahl.index('Der Datenkatalog kommt dazu'))
        for weg in ('Kartensuche', 'Personensuche', 'ähnliche Firmen', '`find_companies`', 'Signal-Suche', '`get_data_catalog_guide`'):
            self.assertIn(weg, wahl)
        self.assertIn('Es gilt die App', wahl)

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
        self.assertEqual(list(wege), ['Software nach Produktart: OMR Reviews', 'Firmen mit offener Stelle, über eine Stellenquelle', 'Firmen mit offener Stelle, über Bewerberportale',
                                      'Anrufgrund: Warum gerade die anrufen', 'Hotels', 'Amazon-Händler', 'Aussteller einer Messe'])
        for name, weg in wege.items():
            self.assertRegex(weg, r'Messung', name)
        self.assertIn('90 Tage', wege['Firmen mit offener Stelle, über Bewerberportale'])

    def test_mehrere_gewerke_und_fremder_firmensitz_stehen_vor_dem_preis(self):
        text = skill('outreach-leads-finden')
        fragen = text.split('### 2. Branche und Gebiet')[0]
        for satz in ('Mehrere Gewerke teilen sich ein Budget, und es wird nicht gleich verteilt', 'je Gewerk eine eigene Suche mit eigenem Budget', 'nacheinander'):
            self.assertIn(satz, fragen)
        signale = text.split('### 11. Signal-Suchen')[1]
        self.assertLess(signale.index('Die Stadt muss nur in der Anzeige stehen'), signale.index('**Start:**'))
        self.assertIn('Als Beleg für den Sitz taugt nur `address`', signale)

    def test_stellenquelle_nennt_die_eingaben_und_prueft_ob_die_stelle_offen_ist(self):
        weg = ref('rezepte.md').split('### Firmen mit offener Stelle, über eine Stellenquelle')[1].split('\n### ')[0]
        beispiel = json.loads(re.search(r'```json\n(.*?)\n```', weg, re.S).group(1))
        self.assertEqual(beispiel['company']['employee_count'], {'min': 20, 'max': 50})
        self.assertEqual(beispiel['job']['location']['country_code'], {'include': ['DE']})
        for wort in ('`blitzapi.jobs.search`', 'höchstens 30 Tage', 'ob die Stelle noch offen ist', 'vor den Ansprechpartnern', 'Handwerk'):
            self.assertIn(wort, weg)

    def test_anrufgrund_braucht_einen_beleg(self):
        weg = ref('rezepte.md').split('### Anrufgrund: Warum gerade die anrufen')[1].split('\n### ')[0]
        for wort in ('Fundseite', 'leer', 'nie erfinden', 'Reihenfolge', 'Ja', 'nicht, ob die Firma passt'):
            self.assertIn(wort, weg)

    def test_sterne_und_anzahl_senken_den_preis_ketten_nicht(self):
        text = skill('outreach-leads-finden')
        self.assertNotIn('Die Filter sortieren nach der Suche aus und senken den Preis nicht', text)
        satz = next(z for z in text.splitlines() if z.startswith('- **Nur auf Wunsch:**'))
        for feld in ('`min_rating`', '`max_rating`', '`min_reviews`', '`max_reviews`'):
            self.assertIn(feld, satz)
        self.assertRegex(satz, r'vor dem Berechnen')
        self.assertRegex(satz, r'Ketten.*trotzdem bezahlt')

    def test_je_gewerk_eine_suche_steht_ueberall_wo_branchen_empfohlen_werden(self):
        for text in (skill('outreach-data'), ref('suchbegriffe.md'), ref('grenzen.md')):
            zeile = next(z for z in text.splitlines() if re.search('(?i)drei bis fünf verwandte Branchen', z))
            self.assertRegex(zeile, 'je Gewerk')

    def test_alte_websites_mit_filter_und_ehrlicher_menge(self):
        weg = skill('outreach-leads-finden').split('**Alte Websites')[1].split('\n### ')[0]
        for wort in ('`website_filter`', '`outdated`', '`both`', 'Webdesign', 'Agenturen', 'kostet nichts', 'sehr eng', '4 Firmen aus 6 Suchen', 'nicht zusammen mit `only_without_website`'):
            self.assertIn(wort, weg)
        zeile = next(z for z in ref('grenzen.md').splitlines() if z.startswith('| **Betriebe mit alter Website**'))
        self.assertIn('rund 900', zeile)

    def test_volle_adresse_kommt_aus_lead_website(self):
        for datei in dateien():
            self.assertNotRegex(datei.read_text(encoding='utf-8'), r'https?://\{\{lead\.domain', datei.name)
        self.assertIn('`{{lead.website}}`', ref('tabellen.md'))

    def test_onlineshops_zuerst_ueber_filter_ohne_satz(self):
        zeile = next(z for z in skill('outreach-data').splitlines() if z.startswith('| Onlineshops'))
        erster, ersatz = zeile.strip('| ').split(' | ')[1:]
        for wort in ('`find_companies`', '`industries`', '`technologies`', '`countries`', 'ohne Satz'):
            self.assertIn(wort, erster)
        self.assertIn('Google-Suche', ersatz)
        rezept = ref('rezepte.md').split('## Shop-System')[1].split('\n## ')[0]
        self.assertLess(rezept.index('`find_companies`'), rezept.index('DataForSEO'))
        for wort in ('11 mit Shopware', 'industries=["Furniture"]', 'ein Hinweis'):
            self.assertIn(wort, rezept)
        for text in (rezept, ref('grenzen.md')):
            self.assertNotIn('Für Shopware liegt keine Probe vor', text)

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
        self.assertIn('wenn der Nutzer das ausdrücklich will', skill('outreach-data'))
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

    def test_ohne_tabelle_bleiben_gesperrte_draussen_und_nichts_wird_geloescht(self):
        uebergabe = skill('outreach-data').split('## Schritt 8:')[1]
        self.assertIn('nie `delete_leads`', uebergabe)
        self.assertIn('`export_leads` ohne Leads mit `do_not_contact`', uebergabe)

    def test_personensuche_nennt_kosten_vor_dem_zaehlen(self):
        self.assertIn('auch `quote_people_import`', skill('outreach-data'))
        for feld in ('get_people_search', 'search_cost.max_per_search', 'account.free_slots'):
            self.assertIn(feld, skill('outreach-data'))
        for name in ('outreach', 'outreach-personensuche'):
            self.assertIn('vor der kostenpflichtigen Zählung', skill(name))

    def test_wer_die_firma_fuehrt_zaehlt_auch_ohne_titel(self):
        # Vier von 15 Shops blieben ohne E-Mail, weil im Impressum nur „Vertreten durch“ stand.
        self.assertIn('Wer die Firma führt, zählt auch ohne Titel', skill('outreach-data'))
        self.assertIn('Fachrolle nicht gefunden:** sagen, keine andere Person dafür ausgeben', skill('outreach-data'))
        regeln = ref('listenqualitaet.md')
        self.assertIn('wer eine GmbH, UG oder GbR laut Impressum vertritt', regeln)
        self.assertIn('Nicht gemeint sind Datenschutzbeauftragte, Prokura', regeln)
        self.assertNotIn('Nur die ausdrücklich belegte Funktion nennen', regeln)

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


    def test_ohne_quelle_keine_liste(self):
        # In a test talk Claude knew the source was missing and still filled a list with other companies.
        text = skill('outreach-data')
        seite = text.split('## Schritt 0')[0]
        self.assertIn('**Keine Quelle, keine Liste.**', seite)
        self.assertIn('warte auf die Antwort. Vorher keine Ersatzfirmen, keine Liste, kein Angebot', seite)
        self.assertIn('sobald feststeht, dass eine Quelle', seite)
        zeile = next(z for z in text.splitlines() if z.startswith('| Händler und Marken auf Marktplätzen'))
        self.assertIn('absagen und fragen', zeile)


class Telefonieren(unittest.TestCase):
    def test_der_nutzer_hoert_export_zum_telefonieren(self):
        # The export for calls is one choice among the exports, not a kind of list. "Anrufliste" stays what a person may say.
        kopf, seite = skill('outreach-data').split('---', 2)[1:]
        self.assertIn('„Anrufliste“', kopf)
        self.assertIn('„Export zum Telefonieren“', seite)
        for text in (seite, ref('tabellen.md'), ref('grenzen.md'), ref('listenqualitaet.md'), skill('outreach-export'), skill('outreach')):
            self.assertNotRegex(text, 'Anruflisten?(?!“)')

    def test_wer_anrufen_will_landet_bei_outreach_data(self):
        self.assertIn('ich will sie anrufen', skill('outreach-data').split('---', 2)[1])
        self.assertIn('zuerst outreach-data', skill('outreach-leads-finden').split('---', 2)[1])
        self.assertIn('lade zuerst `outreach-data`', skill('outreach-leads-finden').split('## Die eine Regel')[0])
        zeile = next(z for z in skill('outreach').splitlines() if 'ich will sie anrufen' in z)
        self.assertIn('| `outreach-data`', zeile)

    def test_firmen_samt_ansprechpartner_gehoeren_nicht_der_personensuche(self):
        # „7 Agenturen mit Geschäftsführer“ went to the people search, which checks no company.
        self.assertIn('Agenturen mit Geschäftsführer', skill('outreach-data').split('---', 2)[1])
        self.assertIn('zuerst outreach-data', skill('outreach-personensuche').split('---', 2)[1])
        self.assertIn('lade zuerst `outreach-data`', skill('outreach-personensuche').split('## Die eine Regel')[0])

    def test_haelt_die_suche_an_wird_mit_den_richtigen_zahlen_gefragt(self):
        # Decided on 2026-12-25: credits.max of the status grows with every run, so nothing goes on without a new yes.
        kosten = skill('outreach-data').split('## Schritt 4:')[1].split('## Schritt 5:')[0]
        for wort in ('**Hält die Kartensuche an,** sofort Angebot holen und neu fragen', '**Nur abrufen, was genannt war,** und einen Auftrag nur für seinen Zweck', 'E-Mail samt Prüfung'):
            self.assertIn(wort, kosten)
        text = skill('outreach-leads-finden')
        schritt = text.split('### 8. Weitersuchen')[1].split('### 9.')[0]
        for wort in ('1,2 von 3 Credits sind verbraucht. Mit höchstens 1,8 weitermachen?', 'Ohne Ja startet nichts', '**Verbraucht ist `credits.spent` aus dem Suchstand,**', '**Der Höchstbetrag in der Frage ist `credits.max` aus diesem Angebot.** Rechne ihn nicht selbst aus', 'Hol sofort das Angebot', 'Nie `progress.credits_so_far` nehmen',
                     'nie `credits.max` aus dem Suchstand', '`credits.reserved` 0', '2. Erst nach seiner Zustimmung'):
            self.assertIn(wort, schritt)
        self.assertNotRegex(text, r'(?i)ohne neue Frage')
        self.assertNotIn('`progress.credits_so_far` (bisher berechnet)', text)

    def test_was_das_impressum_sagt_wird_nicht_noch_einmal_gekauft(self):
        luecken = skill('outreach-data').split('## Schritt 6:')[1].split('## Schritt 7:')[0]
        self.assertIn('**Nicht doppelt zahlen:**', luecken)
        self.assertLess(luecken.index('Impressum'), luecken.index('`quote_table_fill`'))

    def test_geprueft_wird_in_einer_kampagne_und_nie_durch_lesen_von_websites(self):
        # Decided on 2026-12-25: the AI reads no website to sort companies out, free or paid; a campaign without mails does.
        self.assertIn('**Keine Websites lesen, um zu beurteilen, ob eine Firma passt,** auch nicht kostenlos', skill('outreach-data').split('## Schritt 3:')[1].split('## Schritt 4:')[0])
        text = skill('outreach-data').split('## Schritt 8:')[1]
        for wort in ('noch nicht geprüft, die Kampagne sortiert aus', '**Als Export oder Datei:** Sag, dass nicht geprüft ist', 'Verschickt wird nichts',
                     '`remove_table_rows`', 'nie `delete_leads`', 'gib ihm den „Export zum Telefonieren“', '`export_table` mit `purpose: calling`', 'Ungefragt keine Rechtshinweise'):
            self.assertIn(wort, text)
        weg = ref('listenqualitaet.md').split('## Prüfen lassen')[1].split('\n## ')[0]
        for wort in ('Es wird nichts verschickt', 'create_campaign', 'Nur mit `name` startet kein Lauf', '`stages.qualification`', '`set_power_up`', 'Ja abwarten', '"stages": ["qualification"]'):
            self.assertIn(wort, weg)
        self.assertLess(weg.index('quote_lead_run'), weg.index('export_table'))

    def test_bestandskunden_werden_einmal_erfragt_und_abgeglichen(self):
        self.assertIn('**Hat der Nutzer nichts zu Bestandskunden gesagt, frag einmal,**', skill('outreach-data'))
        teil = ref('listenqualitaet.md').split('## Ausschließen')[1].split('\n## ')[0]
        for wort in ('Kunden aus dem CRM kennt es nicht', 'ausschluss.py', '**Nicht ungefragt sperren.**', 'bevor du Lücken füllst'):
            self.assertIn(wort, teil)

    def test_adressen_pruefen_laedt_nicht_die_pruefung_der_mailtexte(self):
        kopf = lambda name: skill(name).split('---')[1]
        self.assertNotIn('verify emails', kopf('outreach-verify'))
        self.assertIn('Nicht für E-Mail-Adressen', kopf('outreach-verify'))
        self.assertIn('„E-Mail-Adressen prüfen“', kopf('outreach-data'))
        for ausloeser in ('Ansprechpartner finden', 'Geschäftsführer finden'):
            self.assertIn(ausloeser, kopf('outreach-data'))
            self.assertNotIn(ausloeser, kopf('outreach-personensuche'))

    def test_der_bericht_nennt_was_herausfiel(self):
        # In two test talks the report kept quiet about profiles without a website.
        self.assertIn('Was herausfiel und warum, auch Funde, die nie in die Liste kamen', skill('outreach-data').split('**Bericht:**')[1])

    def test_was_abweicht_geht_heraus_auch_wenn_die_zahl_fehlt(self):
        # In a test talk a business of the next town filled up the wanted number.
        probe = skill('outreach-data').split('## Schritt 3:')[1].split('## Schritt 4:')[0]
        for wort in ('**Pflicht ist, was der Nutzer genannt hat:** Tätigkeit, Ort, Land, Größe, Rolle', 'Nie mit Unpassenden auffüllen',
                     'heißt „unbekannt“', 'auch wenn genug andere passen'):
            self.assertIn(wort, probe)

    def test_keine_empfehlung_vor_der_pruefung_und_ein_ja_fuer_alles(self):
        text = skill('outreach-data')
        self.assertIn('**Ungeprüft bleibt ungeprüft.**', text.split('## Schritt 0')[0])
        kosten = text.split('## Schritt 4:')[1].split('## Schritt 5:')[0]
        for wort in ('**Ein Ja deckt genau einen Start.**', 'ohne noch einmal zu fragen', 'Jeder weitere Start braucht ein eigenes Ja', '**Je Schritt eigener Zweck, höchstens wie viele Leads samt Ersatz, eigener Höchstbetrag,**'):
            self.assertIn(wort, kosten)

    def test_pausierte_suche_heisst_nicht_fertig(self):
        ergebnis = skill('outreach-leads-finden').split('### 6. Ergebnis berichten')[1].split('### 7.')[0]
        for wort in ('nur bei `stop_reason: areas_exhausted`', '`areas[].status: done`', 'bei `resumable: true` nie'):
            self.assertIn(wort, ergebnis)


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

    def test_altes_plugin_ist_weg_und_leitet_um(self):
        # Without renames Claude Code refuses to load an installed copy and says nothing about the new way.
        self.assertFalse((ROOT / 'plugins' / 'datenbeschaffung').exists())
        claude, codex = (json.loads((ROOT / rel).read_text(encoding='utf-8'))
                         for rel in ('.claude-plugin/marketplace.json', '.agents/plugins/marketplace.json'))
        for verzeichnis in (claude, codex):
            self.assertEqual([p['name'] for p in verzeichnis['plugins']], ['outreach', 'fulfillment'])
        self.assertEqual(claude['renames'], {'datenbeschaffung': 'outreach'})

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



class FindenHoltNurDaten(unittest.TestCase):
    """Entscheidung vom 24.12.2026: Ob eine Firma passt, beurteilt die Kampagne, nie ein Blick auf die Website beim Finden."""

    def test_kein_skill_verlangt_websites_fuer_die_passung(self):
        for name in ('outreach-data', 'outreach-leads-finden', 'outreach-aehnliche-firmen', 'outreach'):
            self.assertRegex(skill(name), r'(?i)keine Websites( zu)? lesen|lies dafür keine Websites', name)
        for datei in SKILLS.rglob('*.md'):
            self.assertNotRegex(datei.read_text(encoding='utf-8'),
                                r'(?i)an der Website entscheiden|jede Firma auf ihrer Website|findet und prüft die Firmen', str(datei))

    def test_gesperrte_nummern_gelten_im_ganzen_workspace(self):
        zeile = next(z for z in ref('grenzen.md').splitlines() if z.startswith('| Datei, auch zum Telefonieren'))
        for teil in ('ohne `list_id`', '`do_not_contact`', 'irgendeine Nummer gleich', 'gib keine Datei zum Telefonieren heraus'):
            self.assertIn(teil, zeile)
        self.assertIn('gesperrte Nummern des ganzen Workspace', skill('outreach-export'))

    def test_nennt_keine_felder_die_der_server_nicht_kennt(self):
        for name in ('datenkatalog.md', 'tabellen.md'):
            text = ref(name)
            self.assertNotRegex(text, r'`(stored|not_entered|from)`', name)
            for zeile in text.splitlines():
                if '"tool": "open_data_order"' in zeile:
                    self.assertNotIn('"table"', zeile, name)


if __name__ == '__main__':
    unittest.main()
