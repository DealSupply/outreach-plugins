"""Durchsucht die mitgelieferten öffentlichen Kurskapitel ohne Netz und ohne Speicherung."""
import argparse
import json
from math import log
from pathlib import Path
import re


VERZEICHNIS = Path(__file__).resolve().parents[1] / 'references' / 'kapitel'
KOPF = re.compile(r'^# (.+)\n\n\[(Grundkurs|Anleitung|Onboarding) · (\d+:\d{2})\]\(([^)]+)\)\n\n\*\*Themen:\*\* (.+)\n\*\*Fachskill:\*\* `([^`]+)`', re.M)
ZEIT = re.compile(r'^(?:\[|\*\*)(\d+:\d{2})(?: · ([^\]\n*]+))?(?:\]\(([^)]+)\)|\*\*)$')
IGNORIEREN = set('''in im auf am ich es sie der die das dem ein eine einer einen einem eines an und wie was wo wann wer ist
soll mache welche welches welcher den kann man du mir mein meine meinen meiner dein mit zu zum zur gibt beim des aus von bei
fuer nach wird da dazu ueber denn jetzt auch aber kurs video kapitel zeige zeig bitte erklaert habe moechte kommt bekomme
muss frage warum finde zeigt sehe vor pro viele mich tut genauer koennen konnte funktioniert brauche schicken richte anleitung steht
reagiere reagieren sollte machen werden dazu geht frage fragen sich genau sei dort denn'''.split())
GRUPPEN = {
    'waerme': 'aufwärmen', 'wärme': 'aufwärmen', 'mails pro tag': 'versandmenge',
    'starte': 'starten', 'start': 'starten', 'abwesenheitsnotiz': 'abwesenheit',
    'abwesenheitsnotizen': 'abwesenheit', 'beschwerden': 'beschwerde', 'gesperrt': 'sperren',
    'synchronisiert': 'synchronisierung', 'synchronisieren': 'synchronisierung',
    'auto-push': 'automatische übertragung', 'autopush': 'automatische übertragung',
    'warmup': 'aufwärmen', 'warm-up': 'aufwärmen', 'warm up': 'aufwärmen',
    'lookalikes': 'ähnliche firmen', 'lookalike': 'ähnliche firmen',
    'marketing offer': 'türöffner', 'marketing-offer': 'türöffner', 'offer': 'türöffner',
    'e-mail': 'mail', 'e-mails': 'mails', 'crm': 'close', 'abmeldung': 'blockliste',
    'google maps': 'maps', 'hochladen': 'importieren', 'wunschkundenprofil': 'zielgruppe',
    'smartviews': 'smart views', 'deal scout': 'dealscout', 'chat gpt': 'chatgpt',
}


def sekunden(zeit):
    m, s = map(int, zeit.split(':'))
    return 60 * m + s


def begriffe(text):
    text = text.casefold()
    for a, b in GRUPPEN.items():
        if a in text:
            text = re.sub(r'(?<!\w)' + re.escape(a) + r'(?!\w)', b, text)
    text = text.replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue')
    return {wort for wort in re.findall('[a-z0-9]+', text) if len(wort) > 1 and wort not in IGNORIEREN}


def kapitel(datei):
    kopf, inhalt = datei.read_text(encoding='utf-8').split('\n## Sprechertext\n')
    titel, art, laenge, url, themen, skill = KOPF.match(kopf).groups()
    bloecke = inhalt.strip().split('\n\n')
    if not bloecke or len(bloecke) % 2:
        raise ValueError('Unvollständiges Kapitel: ' + datei.name)
    teile = []
    for zeile, text in zip(bloecke[::2], bloecke[1::2]):
        treffer = ZEIT.fullmatch(zeile)
        if not treffer or not text.strip():
            raise ValueError('Fehlende Zeit oder leerer Text: ' + datei.name)
        zeit, thema, sprung = treffer.groups()
        teile.append({'zeit': zeit, 'thema': thema or '', 'link': sprung or url, 'text': text})
    return dict(id=datei.stem, titel=titel, art=art, laenge=laenge, link=url, themen=themen,
                skill=skill, teile=teile)


def lesen():
    return [kapitel(p) for p in sorted(VERZEICHNIS.glob('*.md'))]


def suche(frage, kurs=None, anzahl=3):
    woerter = begriffe(frage)
    if 'onboarding' in woerter and woerter & {'vorbereitung', 'call', 'anmelden', 'buchung', 'buchen'}:
        kurs = kurs or 'Onboarding'
    if {'leads', 'instantly', 'kommen'} <= woerter:
        woerter = (woerter - {'kommen'}) | {'uebertragen'}
    if not woerter:
        return []
    daten = []
    for k in lesen():
        if kurs and k['art'] != kurs:
            continue
        titel = begriffe(k['titel'])
        themen = begriffe(k['themen'])
        teile = [(z, begriffe(z['thema']), begriffe(z['text'])) for z in k['teile']]
        alle = titel | themen | set().union(*(a | b for _, a, b in teile))
        daten.append((k, titel, themen, teile, alle))
    gewichte = {w: log((len(daten)+1)/(1+sum(w in eintrag[-1] for eintrag in daten))) + 0.4 for w in woerter}

    def wert(menge):
        return sum(gewichte[w] for w in sorted(woerter & menge))

    ergebnisse = []
    for k, titel, themen, teile, alle in daten:
        if not woerter & alle or (len(woerter) >= 3 and len(woerter & alle) < 2):
            continue
        if 'close' in woerter and 'close' not in (titel | themen):
            continue
        if len(woerter) == 2 and len(woerter & alle) == 1 and not woerter & themen:
            continue
        # Ein passender Abschnitt wiegt mehr als verstreute Treffer im selben Film.
        def punktzahl(eintrag):
            _, a, b = eintrag
            return 4*wert(a) + 2*wert(b) + wert(a | b) + (5 if woerter == a else 0)
        beste = max(teile, key=punktzahl)
        szene = beste[0]
        punkte = 4*wert(alle) + 3*wert(titel) + 4*wert(themen) + punktzahl(beste)
        # Ein Treffer, der die ganze Frage abdeckt, schlägt einen einzelnen seltenen Begriff.
        punkte *= (len(woerter & alle) / len(woerter)) ** 2
        if begriffe(k['titel']) == woerter:
            szene = k['teile'][0]
            punkte += 15
        if woerter <= themen:
            punkte += 3*wert(themen)
        if woerter <= titel:
            punkte += 3*wert(titel)
        if not woerter & (titel | themen | beste[1]) and (wert(beste[2]) < 1.5 or len(woerter & beste[2]) < len(woerter) / 2):
            continue
        ergebnisse.append((punkte, {'titel': k['titel'], 'kurs': k['art'], 'fachskill': k['skill'],
                                    'referenz': 'references/kapitel/' + k['id'] + '.md', **szene}))
    return [ergebnis for _, ergebnis in sorted(ergebnisse, key=lambda paar: -paar[0])[:anzahl]]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('frage')
    parser.add_argument('--kurs', choices=['Grundkurs', 'Anleitung', 'Onboarding'])
    args = parser.parse_args()
    print(json.dumps(suche(args.frage, args.kurs), ensure_ascii=False, indent=2))
