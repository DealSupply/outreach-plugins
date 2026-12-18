#!/usr/bin/env python3
"""Erzeugt den Themenindex und prüft optional den öffentlichen Kurs. Keine Kontoanmeldung."""
import argparse
import hashlib
import json
import re
import runpy
import sys
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


ROOT = Path(__file__).resolve().parents[1]
KURS = ROOT / 'plugins/outreach/skills/outreach-kurs'
REF = KURS / 'references'
HILFE = runpy.run_path(str(KURS / 'scripts/suche.py'))
BASIS = 'https://app.dealsupply.ai'
DATEN = BASIS + '/api/public/kurs'
LINK = BASIS + '/public/kurs'
BEREICHE = {'konto-und-ki': 'Konto und KI', 'postfaecher-und-instantly': 'Postfächer und Instantly',
            'kampagne': 'Kampagne', 'leads-finden': 'Leads finden', 'versand-und-antworten': 'Versand und Antworten',
            'im-alltag': 'Im Alltag', 'team-und-close': 'Team und Close'}
REIHENFOLGE = ['Grundkurs', *BEREICHE.values(), 'Onboarding']


def pruefe(ok, meldung):
    if not ok:
        raise ValueError(meldung)


def inhalt(texte, bestand):
    daten = {k['id']: k for k in texte}
    pruefe(len(texte) == len(daten) and daten.keys() == bestand.keys(), 'Kapiteldateien und Bestand weichen ab.')
    skills = {p.parent.name for p in ROOT.glob('plugins/*/skills/*/SKILL.md')}
    for key, eintrag in bestand.items():
        k = daten[key]
        ist_intro = key == 'onboarding'
        grundkurs = key.startswith('grundkurs-')
        art = 'Onboarding' if ist_intro else 'Grundkurs' if grundkurs else 'Anleitung'
        url = LINK + ('/onboarding' if ist_intro else ('' if grundkurs else '/anleitungen') + '?k=' + key + '&spielt=1')
        pruefe(k['link'] == url and k['art'] == art, f'{key}: Kapitelziel oder Kurs verwechselt.')
        pruefe(k['skill'] in skills, f'{key}: unbekannter Fachskill.')
        pruefe(HILFE['sekunden'](k['laenge']) == eintrag['sekunden'], f'{key}: Dauer stimmt nicht.')
        teile = k['teile']
        pruefe(len(teile) == eintrag['abschnitte'] and teile[0]['zeit'] == '00:00', f'{key}: Abschnitt fehlt.')
        vor = -1
        zeiten = set()
        for teil in teile:
            zeit = HILFE['sekunden'](teil['zeit'])
            pruefe(vor < zeit < eintrag['sekunden'] and int(teil['zeit'].split(':')[1]) < 60,
                   f'{key}: ungültige Szenenzeit.')
            pruefe(teil['link'] == (url if ist_intro else f'{url}&t={zeit}'), f'{key}: falscher Zeitlink.')
            zeiten.add(zeit)
            vor = zeit
        pruefe({int(t) for t in eintrag['stellen'].values()} <= zeiten, f'{key}: Sprungstelle der App fehlt.')
        text = '\n'.join(t['text'] for t in teile)
        pruefe(hashlib.sha256(text.encode()).hexdigest() == eintrag['text'], f'{key}: Sprechertext verändert.')
        pruefe(not re.search(r'https?://|[\w.+-]+@[\w.-]+\.[a-z]+|/Users/|/private/tmp/', text),
               f'{key}: Text enthält eine ungeprüfte Adresse.')
    return daten


def index(daten, bestand):
    zeilen = ['# Themenindex zum öffentlichen Kurs', '',
              'Nach Aufgabe auswählen. Der Titel öffnet den vollständigen Sprechertext, „Video“ die Kursseite. '
              'Die Zeitlinks in den Kapiteldateien führen zu den einzelnen Abschnitten. '
              'Nicht alle Texte auf einmal laden. Die genannten Fachskills können ein zusätzliches Plugin erfordern.']
    for bereich in REIHENFOLGE:
        ids = [k for k, info in bestand.items() if info['bereich'] == bereich]
        if not ids:
            continue
        zeilen += ['', '## ' + bereich, '', '| Sprechertext | Video | Suchbegriffe | Weiter mit |', '|---|---|---|---|']
        for key in sorted(ids, key=lambda k: (bestand[k]['position'], k)):
            v = daten[key]
            nr = f"{bestand[key]['position']}. " if bereich == 'Grundkurs' else ''
            zeilen.append(f"| [{nr}{v['titel']}](kapitel/{key}.md) | [Video · {v['laenge']}]({v['link']}) | {v['themen']} | `{v['skill']}` |")
    return '\n'.join(zeilen) + '\n'


class OhneWeiterleitung(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def abruf(pfad):
    url = urljoin(BASIS, pfad)
    parsed = urlsplit(url)
    pruefe(parsed.scheme == 'https' and parsed.netloc == 'app.dealsupply.ai' and parsed.path.startswith('/api/public/'),
           'Unerwartetes Kursziel.')
    return build_opener(OhneWeiterleitung).open(Request(url, headers={'User-Agent': 'CourseCheck/1.0'}), timeout=30)


def video_hash(pfad):
    with abruf(pfad) as antwort:
        pruefe(antwort.headers.get_content_type() == 'video/mp4', 'Kein öffentliches Kursvideo.')
        h = hashlib.sha256()
        groesse = 0
        while block := antwort.read(1024 * 1024):
            groesse += len(block)
            pruefe(groesse <= 150_000_000, 'Video größer als Prüfgrenze.')
            h.update(block)
        return h.hexdigest()


def abgleich(record, daten, bestand, hasher=None):
    videos = [v for v in record['kurs']['videos'] if v.get('videoUrl')]
    live = {v['id']: v for v in videos}
    pruefe(len(videos) == len(live), 'Doppelte Kapitel-ID im öffentlichen Kurs.')
    if (record.get('onboardingVideo') or {}).get('videoUrl'):
        live['onboarding'] = record['onboardingVideo']
    fehler = []
    for key in sorted(live.keys() ^ daten.keys()):
        fehler.append(f'{key}: neu' if key in live else f'{key}: nicht mehr öffentlich')
    for key in sorted(live.keys() & daten.keys()):
        v, info = live[key], bestand[key]
        if v.get('dauerSekunden') != info['sekunden'] or v.get('stellen', {}) != info['stellen']:
            fehler.append(f'{key}: Laufzeit oder Sprungmarken geändert')
        if key != 'onboarding':
            titel = v['titel'] if isinstance(v['titel'], str) else v['titel']['de']
            if titel != daten[key]['titel']:
                fehler.append(f'{key}: Titel geändert')
            if key.startswith('modul-') and (BEREICHE.get(v.get('bereich')) != info['bereich'] or (v.get('platz') or 100) != info['position']):
                fehler.append(f'{key}: Kursbereich oder Reihenfolge geändert')
        if hasher and hasher(v['videoUrl']) != info['video']:
            fehler.append(f'{key}: Video geändert, gesprochenen Inhalt neu abgleichen')
    return fehler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--index', action='store_true', help='Nur den lokalen Themenindex neu erstellen')
    parser.add_argument('--live', action='store_true', help='Metadaten mit dem öffentlichen Katalog vergleichen')
    parser.add_argument('--videos', action='store_true', help='Zusätzlich alle öffentlichen Videodateien vollständig lesen und vergleichen')
    args = parser.parse_args()
    if args.videos and not args.live:
        parser.error('--videos benötigt --live')
    bestand = json.loads((REF / 'bestand.json').read_text(encoding='utf-8'))
    daten = inhalt(HILFE['lesen'](), bestand)
    neu = index(daten, bestand)
    ziel = REF / 'index.md'
    if args.index:
        ziel.write_text(neu, encoding='utf-8')
    pruefe(neu == ziel.read_text(encoding='utf-8'), 'Themenindex neu aufbauen: --index')
    print(f"Lokal: {len(daten)} Videotexte, {sum(len(v['teile']) for v in daten.values())} Abschnitte geprüft.")
    if args.live:
        try:
            with abruf(DATEN) as antwort:
                record = json.load(antwort)['record']
            fehler = abgleich(record, daten, bestand, video_hash if args.videos else None)
        except Exception:
            sys.exit('Öffentlicher Abgleich unvollständig. Keine Medienadressen protokolliert.')
        if fehler:
            sys.exit('\n'.join(fehler))
        print('Katalog und Videodateien stimmen überein.' if args.videos else 'Öffentliche Kursmetadaten stimmen überein, Mediendateien nicht neu geladen.')


if __name__ == '__main__':
    try:
        main()
    except ValueError as fehler:
        sys.exit(str(fehler))
