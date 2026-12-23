#!/usr/bin/env python3
"""Vorab-Abgleich gegen den Outreach-Bestand — VOR der kostenpflichtigen Anreicherung.

    python3 dedup.py --index bestand-index.json --in roh.csv --out neu.csv
        [--drop-known-domains | --drop-known-domains-ohne-email]

--index: Antwort von export_leads(format="index") — {"index": [{"e","d","s","se"?}, ...]}
         (auch als reines Array akzeptiert). Älter als 24 h → Warnung.
         `e` ist die E-Mail des Leads (ab MCP 4.0.0 leer bei Leads ohne E-Mail, auch null
         möglich), `se` seine Zweitadressen, `d` die Website-Domain.
Entfernt: exakte E-Mail-Treffer (E-Mail und Zweitadressen), do_not_contact-Treffer
(hart: jede Adresse einer Zelle, dazu Website und Adress-Domain gegen die gesperrten Firmen, auch
als Subdomain; private Postfächer wie gmail.com zählen nie als Firma), und Zeilen ohne E-Mail, deren
Website-Host schon ein Lead ohne E-Mail im Bestand trägt (der Import würde sie nur verknüpfen).
Domains wie check_leads_exist nach ganzen Labels (ohne `www.`, Umlaut-Domains in Punycode):
Derselbe Lead nur bei exakt gleichem Host; eine Zeile `praxis.de` gegen einen Bestands-Lead auf
`shop.praxis.de` ist nur eine Warnung, `baeckerei-praxis.de` trifft nie.
Spalten erkennt das Skript am Namen (email, E-Mail; website, Webseite, URL), Trennzeichen von
selbst. Fehlen Adresse und Website ganz, bricht es ab, statt ungeprüfte Zeilen durchzulassen.
Markiert: übrige Domain-Treffer ("Firma schon im Bestand") in der Spalte `hinweis`: kein
Ausschluss, es sei denn --drop-known-domains (alle) bzw. --drop-known-domains-ohne-email
(nur Zeilen ohne E-Mail) ist gesetzt.
Zeilen OHNE E-Mail bleiben sonst erhalten: ab MCP 4.0.0 sucht die Recherche die Adresse auf
der Website, auf älteren Servern sind sie Anreicherungs-Kandidaten.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse

# Private Postfächer sperren nie die ganze Domain (Liste der App: MailProviders.php).
FREEMAIL = {"gmail.com", "googlemail.com", "gmx.de", "gmx.net", "gmx.at", "gmx.ch", "gmx.li",
            "gmx.com", "gmx.eu", "web.de", "email.de", "mail.de", "online.de", "freenet.de",
            "arcor.de", "t-online.de", "magenta.de", "vodafone.de", "vodafonemail.de",
            "kabelmail.de", "unitybox.de", "ewe.net", "ewetel.net", "outlook.com", "outlook.de",
            "outlook.at", "outlook.ch", "hotmail.com", "hotmail.de", "hotmail.at", "hotmail.ch",
            "live.com", "live.de", "live.at", "msn.com", "icloud.com", "me.com", "mac.com",
            "yahoo.com", "yahoo.de", "yahoo.at", "yahoo.ch", "yahoo.fr", "yahoo.it", "ymail.com",
            "aol.com", "aol.de", "posteo.de", "posteo.net", "mailbox.org", "proton.me",
            "protonmail.com", "protonmail.ch", "pm.me", "tutanota.com", "tutanota.de", "tuta.io",
            "tuta.com", "zoho.com", "mail.com", "bluewin.ch", "bluemail.ch", "hispeed.ch",
            "sunrise.ch", "swissonline.ch", "quickline.ch", "aon.at", "a1.net", "chello.at",
            "kabsi.at", "liwest.at", "utanet.at", "mail.ru", "inbox.ru", "list.ru", "bk.ru",
            "rambler.ru", "yandex.ru", "yandex.com", "ya.ru", "ukr.net", "seznam.cz", "wp.pl",
            "o2.pl", "onet.pl", "interia.pl", "hin.ch"}
# Profil-Links sagen nichts über die eigene Domain einer Firma.
PROFILES = {"linkedin.com", "xing.com", "instagram.com", "facebook.com", "twitter.com", "x.com",
            "youtube.com", "tiktok.com", "google.com"}
EMAIL_HEADERS = ("email", "e-mail", "e_mail", "mail")
DOMAIN_HEADERS = ("web", "homepage", "url", "domain", "internet")
ADDRESS = re.compile(r"[^\s,;:|<>()\"']+@[^\s,;:|<>()\"']+\.[^\W\d_][\w-]+", re.I)


def host_key(host: str | None) -> str | None:
    """Host ohne `www.`, Umlaut-Domains als Punycode — derselbe Host ist derselbe Schlüssel."""
    if not host:
        return None
    host = host.strip().lower().rstrip(".")
    if host.startswith("www."):
        host = host[4:]
    try:
        host = host.encode("idna").decode("ascii")
    except UnicodeError:
        pass
    return host or None


def root_domain(value: str | None) -> str | None:
    if not value or not value.strip():
        return None
    value = value.strip().lower()
    try:
        host = urlparse(value if "://" in value else f"http://{value}").hostname
    except ValueError:
        host = None
    return host_key(host or value.split("/")[0])


def address(value) -> str:
    return value.strip().lower() if isinstance(value, str) else ""


def read_table(path: str) -> tuple[list[str], list[dict]]:
    """CSV mit Komma, Semikolon oder Tabulator lesen, auch in der Kodierung von deutschem Excel."""
    with open(path, "rb") as fh:
        raw = fh.read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252", "replace")
    head = text.split("\n", 1)[0]
    delimiter = max(",;\t", key=lambda d: len(next(csv.reader([head], delimiter=d), [])))
    reader = csv.DictReader(io.StringIO(text, newline=""), delimiter=delimiter)
    return list(reader.fieldnames or []), list(reader)


def columns(fields: list[str], exact: str, hints: tuple[str, ...]) -> list[str]:
    """Die Spalte mit dem Standardnamen, sonst alle, die nach dem Gesuchten heißen."""
    named = [f for f in fields if f.strip().lower() == exact]
    return named or [f for f in fields if any(h in f.strip().lower() for h in hints)]


def under(domain: str, domains: set[str]) -> bool:
    """Gleiche Domain oder Subdomain einer der Domains."""
    labels = domain.split(".")
    return any(".".join(labels[i:]) in domains for i in range(len(labels) - 1))


def mail_domain(value: str) -> str | None:
    """Domain einer Firmenadresse, bei privaten Postfächern nichts."""
    dom = host_key(value.rsplit("@", 1)[-1]) if "@" in value else None
    return None if dom in FREEMAIL else dom


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--in", dest="infile", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--drop-known-domains", action="store_true",
                    help="Domain-Treffer ebenfalls entfernen statt nur markieren")
    ap.add_argument("--drop-known-domains-ohne-email", action="store_true",
                    help="Domain-Treffer nur bei Zeilen ohne E-Mail entfernen")
    args = ap.parse_args()

    with open(args.index, encoding="utf-8") as fh:
        payload = json.load(fh)
    rows = payload.get("index", payload) if isinstance(payload, dict) else payload
    if not isinstance(rows, list) or (rows and not isinstance(rows[0], dict)) or (rows and "e" not in rows[0]):
        print("FEHLER: --index ist kein gültiger Bestandsindex (erwartet die Antwort von "
              "export_leads format=index). Datei prüfen — enthält sie eine Fehlermeldung?", file=sys.stderr)
        return 2
    generated = payload.get("generated_at") if isinstance(payload, dict) else None
    if generated:
        age = datetime.now(timezone.utc) - datetime.fromisoformat(generated)
        if age > timedelta(hours=24):
            print(f"WARNUNG: Bestandsindex ist {age.days}d {age.seconds // 3600}h alt — "
                  f"frisch ziehen (export_leads format=index).", file=sys.stderr)

    if not rows:
        print("WARNUNG: Der Bestandsindex ist leer, es wurde nichts abgeglichen.", file=sys.stderr)

    remaining = payload.get("remaining") if isinstance(payload, dict) else None
    if remaining:
        print(f"WARNUNG: Der Bestandsindex ist unvollständig, {remaining} Leads fehlen und damit auch deren Sperren. "
              f"Mit offset weiterladen und alle Seiten zusammenführen.", file=sys.stderr)

    # Gesperrte Firmen: Website und Adress-Domains der do_not_contact-Leads.
    blocked_domains: set[str] = set()
    known_emails: dict[str, str] = {}
    known_domains: dict[str, str] = {}
    # Parent domains of known hosts: a row on `kette.de` meets a lead on `filiale.kette.de`.
    known_parents: dict[str, str] = {}
    # Domains, unter denen ein Lead OHNE E-Mail bekannt ist: dieselbe Website ist derselbe Lead.
    addressless_domains: set[str] = set()
    for r in rows:
        status = r.get("s", "not_contacted")
        addresses = [address(r.get("e")), *(address(se) for se in r.get("se") or [])]
        for a in addresses:
            if a:
                if known_emails.get(a) != "do_not_contact":
                    known_emails[a] = status
                if status == "do_not_contact" and mail_domain(a):
                    blocked_domains.add(mail_domain(a))
        d = host_key(r.get("d"))
        if d in FREEMAIL:
            d = None
        if d:
            if status == "do_not_contact":
                blocked_domains.add(d)
            # do_not_contact gewinnt, wenn eine Domain mehrfach vorkommt
            if d not in known_domains or status == "do_not_contact":
                known_domains[d] = status
            if not any(addresses):
                addressless_domains.add(d)
            labels = d.split(".")
            for i in range(1, len(labels) - 1):
                parent = ".".join(labels[i:])
                if parent not in known_parents or status == "do_not_contact":
                    known_parents[parent] = status

    kept, dropped_known, dropped_dnc, domain_hits, no_email_kept, unchecked = [], [], [], 0, 0, 0
    fields, table = read_table(args.infile)
    mail_cols = columns(fields, "email", EMAIL_HEADERS)
    web_cols = [f for f in columns(fields, "website", DOMAIN_HEADERS) if f not in mail_cols]
    if not mail_cols and not web_cols:
        print(f"FEHLER: {args.infile} hat keine Spalte für Adresse oder Website ({', '.join(fields)}). "
              f"Nichts abgeglichen, keine Datei geschrieben.", file=sys.stderr)
        return 2
    named = any(f.strip().lower() == "website" for f in web_cols)
    if "hinweis" not in fields:
        fields.append("hinweis")
    for row in table:
        mails = [a.lower().rstrip(".") for col in mail_cols for a in ADDRESS.findall(row.get(col) or "")]
        sites = [s for col in web_cols for part in re.split(r"[\s,;|]+", row.get(col) or "")
                 if (s := root_domain(part)) and "." in s and (named or not under(s, PROFILES))]
        email = mails[0] if mails else ""
        statuses = [known_emails[a] for a in mails if a in known_emails]
        domains = [d for d in [*sites, *map(mail_domain, mails)] if d]
        # Im Zweifel gesperrt: jede Adresse, jede Website und jede Adress-Domain zählt, auch als Subdomain.
        if "do_not_contact" in statuses or any(under(d, blocked_domains) for d in domains):
            dropped_dnc.append(email or f"(ohne E-Mail: {domains[0]})")
            continue
        if statuses:
            dropped_known.append(email)
            continue
        dom = domains[0] if domains else None
        dom_status = (known_domains.get(dom) or known_parents.get(dom)) if dom else None
        if dom_status == "do_not_contact":
            dropped_dnc.append(email or f"(ohne E-Mail: {dom})")
            continue
        if dom_status is not None:
            domain_hits += 1
            same_lead = not email and dom in addressless_domains
            if same_lead or args.drop_known_domains or (args.drop_known_domains_ohne_email and not email):
                dropped_known.append(email or f"(ohne E-Mail: {dom})")
                continue
            hinweis = (row.get("hinweis") or "").strip()
            row["hinweis"] = (hinweis + ";" if hinweis else "") + "firma-schon-im-bestand"
        if not email:
            no_email_kept += 1
        if not mails and not sites:
            unchecked += 1
        kept.append(row)

    with open(args.out, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(kept)

    print(f"Behalten: {len(kept)} | Schon im Bestand entfernt: {len(dropped_known)} | "
          f"do_not_contact entfernt: {len(dropped_dnc)} | Domain-Warnungen: {domain_hits}"
          + (f" | ohne E-Mail behalten (Recherche bzw. Anreicherung sucht die Adresse): {no_email_kept}"
             if no_email_kept else ""))
    if dropped_dnc:
        names = sorted(set(dropped_dnc))
        print("do_not_contact (NIE anschreiben): " + ", ".join(names[:20])
              + (f" und {len(names) - 20} weitere" if len(names) > 20 else ""))
    if unchecked:
        print(f"WARNUNG: {unchecked} Zeilen ohne Adresse und ohne Website ließen sich nicht abgleichen und "
              f"stehen noch in der Liste.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
