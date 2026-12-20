"""Vergleicht bereits geprüfte Stichproben. Keine Kontozugriffe oder Suche."""
import json
import sys
from decimal import Decimal
from pathlib import Path


def betrag(wert):
    zahl = Decimal(str(wert))
    if not zahl.is_finite() or zahl < 0:
        raise ValueError('Betrag ungültig')
    return zahl


def je(kosten, anzahl):
    if not anzahl:
        return None
    preis = kosten / anzahl
    if 0 < preis < Decimal('0.01'):
        stellen = max(4, 1 - preis.adjusted())
        return format(preis, f'.{stellen}f')
    return str(preis.quantize(Decimal('0.01')))


def auswerten(plan):
    grenzen = {k: betrag(v) for k, v in plan['budget'].items()}
    summe = dict.fromkeys(grenzen, Decimal(0))
    def kuerzel(wert):
        if not isinstance(wert, str) or not wert.strip():
            raise ValueError('Es fehlt ein stabiles Firmenkürzel.')
        return wert.strip().casefold()

    if not plan['wege'] or not all(isinstance(plan[k], list) for k in ('bestand', 'gesperrt', 'wege')):
        raise ValueError('Wege, Bestand und Sperren als Listen angeben.')
    bestand = {kuerzel(f) for f in plan['bestand'] + plan['gesperrt']}
    rolle_pflicht = plan.get('rolle_pflicht', False)
    if not isinstance(rolle_pflicht, bool):
        raise ValueError('rolle_pflicht muss wahr oder falsch sein.')
    gesperrt = set(map(kuerzel, plan['gesperrt']))
    proben = {}
    passt, passt_nicht = set(), set()
    reserviert = dict.fromkeys(grenzen, Decimal(0))
    for weg in plan['wege']:
        name, einheit = weg['name'], weg['einheit']
        if not name or name in proben or einheit not in grenzen:
            raise ValueError('Weg doppelt oder Einheit nicht budgetiert')
        kosten = betrag(weg['ist'])
        summe[einheit] += kosten
        reserviert[einheit] += betrag(weg['deckel'])
        if kosten > betrag(weg['deckel']) or reserviert[einheit] > grenzen[einheit]:
            raise ValueError('Kosten über Einzelgrenze oder Gesamtbudget. Stoppen und klären.')
        firmen = {}
        for zeile in weg['probe']:
            if not isinstance(zeile, list) or len(zeile) != 4:
                raise ValueError('Pro Firma eine Liste mit vier Angaben verwenden.')
            firma, fit, rolle, kontakt = zeile
            if not isinstance(firma, str) or not firma.strip() or any(v not in ('ja', 'nein', '?') for v in (fit, rolle, kontakt)):
                raise ValueError('Firmenkürzel oder Prüfstatus ungültig')
            firma = kuerzel(firma)
            neu = (fit, rolle, kontakt)
            if firmen.setdefault(firma, neu) != neu:
                raise ValueError('Widerspruch je Firma. Personen vorab zur Firma zusammenfassen.')
            if fit == 'ja':
                passt.add(firma)
            elif fit == 'nein':
                passt_nicht.add(firma)
        rollen = weg.get('neue_person_bei_bestand', [])
        if not isinstance(rollen, list):
            raise ValueError('Neue Personen über eine Liste von Firmenkürzeln bestätigen.')
        bestaetigt = set(map(kuerzel, rollen))
        if any(f not in bestand or f in gesperrt or firmen.get(f, ())[:2] != ('ja', 'ja') for f in bestaetigt):
            raise ValueError('Nur passende bekannte Firmen mit belegter neuer Rolle ohne Sperre angeben.')
        proben[name] = einheit, kosten, firmen, bestaetigt

    # Erst nach der letzten Quelle steht die Firmenpassung fest. Rolle und Kontakt gelten je Weg.
    widersprueche = passt & passt_nicht
    neue_rollen = set()
    je_weg = {}
    bekannt = set()
    ergebnis = {}
    for name, (einheit, kosten, firmen, bestaetigt) in proben.items():
        passend = {f for f, v in firmen.items() if v[0] == 'ja'} - widersprueche
        mit_rolle = {f for f in passend if firmen[f][1] == 'ja'}
        nutzbar = {f for f in passend - bestand if firmen[f][2] == 'ja'}
        if rolle_pflicht:
            nutzbar &= mit_rolle
        bestaetigt = bestaetigt - widersprueche
        neue_rollen.update(bestaetigt)
        plus = nutzbar - bekannt
        offen = sum(f in widersprueche or fit == '?' or (fit == 'ja' and (kontakt == '?' or (rolle_pflicht and rolle == '?')))
                    for f, (fit, rolle, kontakt) in firmen.items())
        ergebnis[name] = dict(geprueft=len(firmen), passend=len(passend), rolle_belegt=len(mit_rolle),
                              rolle_offen=sum(firmen[f][1] == '?' for f in passend), offen=offen,
                              bestand_mit_neuer_person=len(bestaetigt), neu_nutzbar=len(nutzbar), zusaetzlich=len(plus), einheit=einheit,
                              je_nutzbar=je(kosten, len(nutzbar)), je_zusaetzlich=je(kosten, len(plus)))
        je_weg[name] = nutzbar
        bekannt.update(nutzbar)
    for name, gruppe in je_weg.items():
        andere = set().union(*(g for k, g in je_weg.items() if k != name))
        ergebnis[name]['exklusiv'] = len(gruppe - andere)
    einheiten = {w['einheit'] for w in plan['wege']}
    gesamtpreis = je(summe[next(iter(einheiten))], len(bekannt)) if len(einheiten) == 1 else None
    return dict(wege=ergebnis, widersprueche_passung=len(widersprueche), bestand_mit_neuer_person=len(neue_rollen),
                insgesamt_nutzbar=len(bekannt), je_firma=gesamtpreis, kosten={k:str(v) for k,v in summe.items()})


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('Aufruf: python3 -I vergleich.py probe.json')
        daten = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'), parse_float=Decimal)
        print(json.dumps(auswerten(daten), ensure_ascii=False, indent=2))
    except (ArithmeticError, ValueError, KeyError, TypeError, AttributeError, OSError) as fehler:
        sys.exit(f'Vergleich abgebrochen: {fehler}')
