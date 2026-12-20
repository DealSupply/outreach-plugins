"""Prüft lokale Programme und den Aufbau der Kundenwege ohne Netz oder Konto."""
import json
import re
import runpy
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {p.parent.name: p for p in (ROOT / 'plugins').glob('*/skills/*/SKILL.md')}


def skill(name):
    return SKILLS[name].read_text(encoding='utf-8')


def programm(name, datei):
    return runpy.run_path(str(SKILLS[name].parent / 'scripts' / datei))


def beispiele(name):
    text = (SKILLS[name].parent / 'scripts/README.md').read_text(encoding='utf-8')
    return [json.loads(block) for block in re.findall(r'```json\n(.+?)```', text, re.S)]


PILOT = programm('outreach-data', 'vergleich.py')['auswerten']
BAU = programm('fulfillment-skill-builder', 'erstellen.py')
FILM = programm('demo-video', 'render.py')['schnitt']


class Pilot(unittest.TestCase):
    def setUp(self):
        self.plan, = beispiele('outreach-data')
        self.a, self.b = self.plan['wege']

    def test_dokumentiertes_beispiel(self):
        daten = PILOT(self.plan)
        self.assertEqual((daten['insgesamt_nutzbar'], daten['je_firma']), (2, '4.50'))
        self.assertEqual(daten['wege']['Datenbank']['exklusiv'], 0)
        self.assertEqual(daten['wege']['Maps']['zusaetzlich'], 1)
        self.assertEqual(daten['wege']['Datenbank']['offen'], 1)

    def test_kleine_stueckpreise_sind_nicht_kostenlos(self):
        self.a.update(einheit='USD', ist='0.054', deckel='0.06',
                      probe=[[str(i), 'ja', 'ja', 'ja'] for i in range(15)])
        self.plan.update(wege=[self.a], budget={'USD':'0.06'})
        ergebnis = PILOT(self.plan)
        self.assertEqual(ergebnis['je_firma'], '0.0036')
        self.assertEqual(ergebnis['wege']['Datenbank']['je_zusaetzlich'], '0.0036')
        self.a['ist'] = '0.000001'
        self.assertGreater(float(PILOT(self.plan)['je_firma']), 0)
        self.a['ist'] = 0
        self.assertEqual(PILOT(self.plan)['je_firma'], '0.00')

    def test_firma_bleibt_eine_firma(self):
        self.a['probe'].append([' A ', 'ja', 'ja', 'ja'])
        self.a['neue_person_bei_bestand'] = ['alt']
        self.plan['rolle_pflicht'] = True
        daten = PILOT(self.plan)
        self.assertEqual(daten['insgesamt_nutzbar'], 1)
        self.assertEqual(daten['bestand_mit_neuer_person'], 1)
        self.assertEqual(daten['wege']['Datenbank']['geprueft'], 3)
        self.assertEqual(daten['wege']['Maps']['neu_nutzbar'], 0)
        self.assertIsNone(daten['wege']['Maps']['je_nutzbar'])
        self.b['neue_person_bei_bestand'] = ['stopp']
        with self.assertRaises(ValueError):
            PILOT(self.plan)

    def test_widerspruch_zur_passung_bleibt_in_beiden_reihenfolgen_offen(self):
        self.a['probe'] = [[' A ', 'ja', 'ja', 'ja']]
        self.b['probe'] = [['a', 'nein', '?', '?']]
        for wege in ([self.a, self.b], [self.b, self.a]):
            daten = PILOT(dict(self.plan, wege=wege))
            self.assertEqual(daten['insgesamt_nutzbar'], 0)
            self.assertEqual(daten['widersprueche_passung'], 1)
            self.assertEqual(daten['kosten'], {'Credits': '9'})
            self.assertIsNone(daten['je_firma'])
            for weg in daten['wege'].values():
                self.assertEqual((weg['geprueft'], weg['offen']), (1, 1))
                for feld in ('passend', 'rolle_belegt', 'neu_nutzbar', 'zusaetzlich', 'exklusiv'):
                    self.assertEqual(weg[feld], 0)
                self.assertIsNone(weg['je_nutzbar'])
                self.assertIsNone(weg['je_zusaetzlich'])

    def test_spaeter_widerspruch_aendert_preise_aber_keine_unabhaengigen_treffer(self):
        self.a['probe'] = [['a', 'ja', 'ja', 'ja'], ['b', 'ja', 'ja', 'ja']]
        self.b['probe'] = [['a', 'ja', 'ja', 'ja'], ['b', '?', '?', '?']]
        self.plan['wege'].append(dict(name='Kontrolle', einheit='Credits', deckel=0, ist=0,
                                      probe=[['a', 'nein', '?', '?']]))
        daten = PILOT(self.plan)
        self.assertEqual((daten['insgesamt_nutzbar'], daten['je_firma']), (1, '9.00'))
        self.assertEqual(daten['wege']['Datenbank']['je_nutzbar'], '3.00')
        self.assertEqual(daten['wege']['Datenbank']['exklusiv'], 1)
        self.assertEqual(daten['wege']['Maps']['offen'], 2)

    def test_widerspruch_zur_bestandsfirma_zaehlt_keine_neue_person(self):
        self.a['neue_person_bei_bestand'] = ['alt']
        self.b['probe'].append(['ALT', 'nein', '?', '?'])
        daten = PILOT(self.plan)
        self.assertEqual(daten['bestand_mit_neuer_person'], 0)
        self.assertEqual(daten['wege']['Datenbank']['bestand_mit_neuer_person'], 0)
        self.assertEqual(daten['insgesamt_nutzbar'], 2)

    def test_proben_mit_dreifacher_ueberschneidung(self):
        wege = []
        for n, (firmen, kosten) in enumerate([(range(12), 24), ([*range(10), 12], 22), ([0, *range(13, 19)], 21)]):
            probe = [[str(f), 'ja', '?', 'ja'] for f in firmen]
            probe.extend([[f'no{k}', 'nein', '?', '?'] for k in range(20-len(probe))])
            wege.append(dict(name=str(n), probe=probe, ist=kosten, deckel=kosten, einheit='Credits'))
        self.plan.update(budget={'Credits':67}, wege=wege)
        daten = PILOT(self.plan)
        self.assertEqual(daten['insgesamt_nutzbar'], 19)
        self.assertEqual(daten['je_firma'], '3.53')
        self.assertEqual([x['exklusiv'] for x in daten['wege'].values()], [2,1,6])
        self.plan['wege'] = wege[::2]
        self.assertEqual(PILOT(self.plan)['insgesamt_nutzbar'], 18)

    def test_zwei_wege_decken_die_ganze_probe_ab(self):
        # Vier gleich große Stichproben, die teilweise dieselben Firmen liefern.
        proben = [
            ('Personen', 16, range(5, 13)),
            ('Maps Dachdecker', 22, [*range(1, 7), *range(13, 18)]),
            ('Firmen mit Zusatzprüfung', 27, range(1, 10)),
            ('Maps Dachreparatur', 18, [2, 3, 4, 15, 16, 17]),
        ]
        wege = []
        for name, preis, ids in proben:
            probe = [[f'F{i:02}', 'ja', 'ja', 'ja'] for i in ids]
            probe += [[f'{name}-{i}', 'nein', '?', '?'] for i in range(20 - len(ids))]
            wege.append(dict(name=name, einheit='Credits', deckel=preis, ist=preis, probe=probe))
        self.plan.update(rolle_pflicht=True, wege=wege, budget={'Credits': 83})
        alle = PILOT(self.plan)
        paar = PILOT(dict(self.plan, wege=wege[:2]))
        self.assertEqual((alle['insgesamt_nutzbar'], alle['je_firma']), (17, '4.88'))
        self.assertEqual((paar['insgesamt_nutzbar'], paar['je_firma']), (17, '2.24'))
        self.assertEqual(paar['kosten'], {'Credits': '38'})
        self.assertEqual([w['zusaetzlich'] for w in alle['wege'].values()], [8, 9, 0, 0])

    def test_deckel_und_einheiten(self):
        self.plan['budget']['USD'] = 8
        self.assertEqual(PILOT(self.plan)['je_firma'], '4.50')
        self.a['einheit'] = 'USD'
        self.assertIsNone(PILOT(self.plan)['je_firma'])
        self.a['ist'] = 5
        with self.assertRaises(ValueError):
            PILOT(self.plan)
        self.a.update(ist=1, einheit='Credits')
        self.plan['budget']['Credits'] = 10
        with self.assertRaises(ValueError):
            PILOT(self.plan)

    def test_kein_ergebnis_und_widerspruch(self):
        self.a['probe'] = self.b['probe'] = []
        daten = PILOT(self.plan)
        self.assertIsNone(daten['je_firma'])
        self.assertEqual(daten['kosten']['Credits'], '9')
        self.a['probe'] = [['a','ja','?','?'], ['a','nein','?','?']]
        with self.assertRaises(ValueError):
            PILOT(self.plan)


class Produktion(unittest.TestCase):
    def test_mehrere_eigene_skills_und_keine_ueberschreibung(self):
        with tempfile.TemporaryDirectory() as tmp:
            for profil in beispiele('fulfillment-skill-builder'):
                datei = BAU['erstellen'](profil, Path(tmp))
                self.assertEqual(datei.relative_to(tmp), Path(profil['name']) / 'SKILL.md')
                text = datei.read_text(encoding='utf-8')
                for inhalt in [profil['zusage'], profil['grenze'], *profil['ausloeser'], 'Abmeldung', 'Rückfrage', 'Postfach', 'kein Versand', 'Skillversion nicht zur Zusage']:
                    self.assertIn(inhalt, text)
                with self.assertRaises(FileExistsError):
                    BAU['erstellen'](dict(profil, version='1.1.0'), Path(tmp))
                self.assertEqual(datei.read_text(encoding='utf-8'), text)
            self.assertEqual(len(list(Path(tmp).glob('mo-*/SKILL.md'))), 2)

    def test_richtungsfreigabe_und_ungeeignete_eingaben(self):
        profil = beispiele('fulfillment-skill-builder')[0]
        for aenderung in [dict(name='../fremd'), dict(name='mo-x '), dict(richtung_bestaetigt=False),
                          dict(titel='Titel\n---'), dict(stil='https://example.org'), dict(kennung='nicht vorgesehen'),
                          dict(ausloeser=['Gleich', 'gleich']), dict(pruefung=[])]:
            with self.subTest(felder=list(aenderung)), self.assertRaises(ValueError):
                BAU['bauen'](dict(profil, **aenderung))

    def test_detailliertes_profil_und_feldgenaue_fehler(self):
        profil = beispiele('fulfillment-skill-builder')[0]
        detail = 'Je Weg andere Fragen und eine Zusammenfassung für das Büro. ' * 10
        self.assertIn(detail.strip(), BAU['bauen'](dict(profil, zusage=detail)))
        with self.assertRaisesRegex(ValueError, r'eingaben\[2\].*1000'):
            BAU['bauen'](dict(profil, eingaben=['Leistung', detail * 2]))
        with self.assertRaisesRegex(ValueError, 'stil:'):
            BAU['bauen'](dict(profil, stil='Text\n---'))

    def test_film_verwendet_echte_zeitmarken(self):
        self.assertEqual(FILM(240, [30,90,180]), [30,60,90,60])
        for dauer, wechsel in [(20,[1,2,3]), (180,[30,90,180]), (240,[30,30,150]), (240,[30,20,90])]:
            with self.assertRaises(ValueError):
                FILM(dauer, wechsel)


class Uebergaben(unittest.TestCase):
    def test_namen_und_referenzen(self):
        self.assertEqual(len(SKILLS),len(list((ROOT/'plugins').glob('*/skills/*/SKILL.md'))))
        for name, pfad in SKILLS.items():
            with self.subTest(name=name):
                header = skill(name).split('---', 2)[1]
                self.assertIn('name: '+name+'\n', header)
                self.assertIn('description:', header)
                for link in re.findall(r'\]\(([^) ]+)\)', skill(name)):
                    if not link.startswith(('http', '#', '/', 'mailto:')):
                        self.assertTrue((pfad.parent / link.split('#')[0]).is_file(),link)

    def test_orchestrator_und_uebergaben(self):
        for name in ('outreach-business','outreach-icp','outreach-targeting','outreach-offer','outreach-template',
                     'outreach-instantly','outreach-inbox','outreach-analytics','outreach-optimierung','outreach-close'):
            self.assertIn('`'+name+'`',skill('outreach'))
            self.assertIn(name,SKILLS)
        for name in ['demo-creative','demo-video','fulfillment-skill-builder']:
            self.assertIn(name,skill('fulfillment'))
        self.assertIn('`scripts/vergleich.py`', skill('outreach-data'))
        self.assertFalse((ROOT / 'plugins' / 'datenbeschaffung').exists())
        self.assertNotIn('outreach-fulfillment',skill('outreach-inbox'))
        self.assertLess(skill('outreach-inbox').index('Hier anhalten'),skill('outreach-inbox').index('## 2.'))
        self.assertIn('gesendete Variante',skill('fulfillment'))
        self.assertIn('Keine automatische Kette',skill('demo-ausliefern'))
        self.assertIn('Nicht zum normalen Einstieg',skill('demo-leadliste'))

    def test_optionale_hilfe_erst_bei_startklarer_kampagne(self):
        abschluss = skill('outreach-campaign').split('## Abschluss', 1)[1]
        for kriterium in ('bereit zur Freigabe', 'release.ready=true', 'missing', 'Setup-Check',
                          'Teilerfolg', 'Nein oder Schweigen', 'eigener Lösung', 'einmal pro Lieferablauf'):
            self.assertIn(kriterium, abschluss)
        for name in ('outreach', 'outreach-offer', 'outreach-template', 'fulfillment',
                     'fulfillment-skill-builder', 'demo-video'):
            with self.subTest(name=name):
                text = skill(name).lower()
                self.assertIn('startklar', text)
                self.assertIn('lokaler plan genügt nicht', text)
                self.assertIn('fragen jederzeit', text)
                self.assertNotIn('vollständiger lokaler plan genügt', text)

    def test_video_und_skill_bleiben_unabhaengig(self):
        for name in ('outreach-campaign', 'fulfillment-skill-builder'):
            self.assertIn('Ein Ja zum Skill ist kein Ja zum Video', skill(name))
        video = skill('demo-video')
        self.assertIn('braucht keinen eigenen Skill', video)
        self.assertIn('Wahl des Werkzeugs bleibt frei', video)
        self.assertIn('ohne Kampagnenbezug', video)
        self.assertIn('bereits versprochener Film', skill('fulfillment-skill-builder'))

    def test_videostudio_verweist_auf_ein_festes_paket_und_belaesst_den_standbildschnitt(self):
        video = skill('demo-video')
        release = 'https://github.com/DealSupply/video-studio/releases/'
        treffer = re.search(re.escape(release) + r'tag/v(\d+\.\d+\.\d+)\)', video)
        self.assertIsNotNone(treffer)
        version = treffer.group(1)
        self.assertIn(f'{release}tag/v{version})', skill('fulfillment'))
        self.assertIn(f'{release}download/v{version}/DealSupply-Videostudio-{version}.zip)', video)
        self.assertRegex(video, r'SHA-256\): `[0-9a-f]{64}`')
        self.assertIn('scripts/render.py', video)
        self.assertIn('kein Versand', video)
        for name in ('fulfillment-setup', 'fulfillment-skill-builder'):
            self.assertIn('../demo-video/SKILL.md', skill(name))

    def test_versandwirkung_erst_nach_pruefung(self):
        text = skill('outreach-launch')
        text = text[text.index('## Phase 2: Startprüfung'):]
        pruefung = text.index('Stichprobe vor Übertragung')
        for schritt in ('transfer_mails_to_instantly', 'set_instantly_auto_push', 'push_leads_to_instantly'):
            self.assertLess(pruefung, text.index(schritt))
        for feld in ('leads_waiting', 'unchecked_addresses', 'confirm_overwrite=true',
                     'confirm_unchecked=true', 'selection_changed', 'effects', 'only_deliverable'):
            self.assertIn(feld, text)
        self.assertNotIn('nur in der App schaltbar', text)
        self.assertIn('Startprüfung', skill('outreach-verify'))

    def test_pruefung_ist_keine_adressaenderung(self):
        agent = (ROOT/'plugins/outreach/agents/lead-agent.md').read_text(encoding='utf-8')
        abschnitt = agent.split('## Auftrag „Nachbessern“')[1].split('   - `recherche`:')[0]
        for befehl in ('switch_primary_email', 'save_lead_variables', 'write_lead_details'):
            self.assertNotIn(befehl, abschnitt)
        self.assertIn('UNVERÄNDERT', abschnitt)
        self.assertIn('Ohne diesen Rahmen', agent)

    def test_kein_tunnel_ist_keine_leere_inbox(self):
        inbox = skill('outreach-inbox')
        for feld in ('tunnel_off', 'contact_status="opportunity"', 'contact_status="replied"',
                     'body_fallback_reason', 'next_starting_after', 'instantly.instantly_campaign_id'):
            self.assertIn(feld, inbox)

    def test_server_verlangt_zustimmung_zu_mail_ohne_recherche(self):
        text = skill('outreach-pipeline')
        for feld in ('without_research_leads', 'research_first', 'write_anyway'):
            self.assertLess(text.index(feld), text.index('4. **Starten**'))
        self.assertIn('outreach-kampagne-aendern', skill('outreach-campaign'))
        kampagne = skill('outreach-kampagne-aendern')
        for feld in ('variant_id', 'preview=true', 'append_campaign_mail', 'create_ai_variable', 'writing_mails=true'):
            self.assertIn(feld, kampagne)

    def test_zehn_pruefwege(self):
        check = Path(__file__).with_name('kundenreisen.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^## (\d+)\.', check, re.M), [str(i) for i in range(1,11)])
        for datei in ROOT.glob('plugins/*/skills/*/SKILL.md'):
            self.assertNotIn('fireflies.ai/view/', datei.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
