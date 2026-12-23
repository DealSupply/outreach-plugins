#!/usr/bin/env python3
"""Sperrliste aus dem eigenen CRM: Bestandskunden, Ex-Kunden, Abmeldungen, Wettbewerber.

    python3 sperrliste.py --crm kunden.csv [--crm abmeldungen.csv] [--zusatz "wettbewerber.de,x@gmail.com"] \
        --blocklist instantly-blocklist.csv [--in leads.csv --out leads-ohne-sperre.csv]

Für den Weg ohne DealSupply (references/ohne-dealsupply.md). Liest einen oder mehrere
CRM-Exporte (CSV mit beliebigen Spalten) und baut daraus:

  --blocklist  die Datei für die Blocklist von Instantly: Spalte `Blocked`, je Zeile eine Domain
               (ohne @) oder eine Adresse. Firmenadressen werden zur Domain (sperrt die ganze
               Firma), private Postfächer (gmail.com, gmx.de, …) bleiben als einzelne Adresse.
  --in/--out   die eigene Lead-Liste ohne gesperrte Zeilen: gesperrt ist eine Zeile, deren Adresse
               gesperrt ist oder deren Website- bzw. Adress-Domain eine gesperrte Domain ist
               (auch als Subdomain: filiale.kunde.de trifft kunde.de, und umgekehrt).

Spalten erkennt das Skript in beiden Dateien am Namen (E-Mail: email, e-mail, mail; Website: web,
url, domain, homepage, internet), Komma, Semikolon und Tabulator als Trennzeichen von selbst.
--email-spalten/--domain-spalten überschreiben die Namen für die CRM-Exporte. Mehrere Adressen oder
Websites in einer Zelle werden getrennt, ein Treffer sperrt die ganze Zeile. Was sich nicht prüfen
oder sperren lässt, nennt das Skript als WARNUNG. Profil-Links (Instagram, Linktree, Portale aus
plattform-hosts.md) stehen nie für eine Firma. Fehlen Adresse und Website ganz, bricht es ab.
"""
from __future__ import annotations

import argparse
import csv
import io
import pathlib
import re
import sys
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
# Links ins eigene CRM sind keine Firmen-Domain.
CRM_HOSTS = {"close.com", "hubspot.com", "pipedrive.com"}
EMAIL_HEADERS = ("email", "e-mail", "e_mail", "mail")
DOMAIN_HEADERS = ("web", "homepage", "url", "domain", "internet")
ADDRESS = re.compile(r"[^\s,;:|<>()\"']+@[^\s,;:|<>()\"']+\.[^\W\d_][\w-]+", re.I)
HOST = re.compile(r"^[\w.-]+\.[^\W\d_][\w-]+$")


def load_shared() -> tuple[set[str], set[str], set[str]]:
    """Plattformen, Marken und Baukästen aus references/plattform-hosts.md: ein Link dorthin ist keine Firma."""
    path = pathlib.Path(__file__).resolve().parent.parent / "references/plattform-hosts.md"
    hosts, brands, builders, target = set(), set(), set(), None
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("## "):
            head = line.lower()
            target = hosts if "profil" in head else brands if "marken" in head else builders if "baukäst" in head else None
        elif line.startswith("- ") and target is not None:
            target.add(line[2:].strip().lower())
    return hosts, brands, builders


SHARED_HOSTS, SHARED_BRANDS, SHARED_BUILDERS = load_shared()


def is_shared(host: str) -> bool:
    """Viele Firmen teilen sich diesen Host: Er darf nie eine davon sperren."""
    labels = host.split(".")
    return host in FREEMAIL or host in SHARED_BUILDERS or (len(labels) > 1 and labels[-2] in SHARED_BRANDS) \
        or any(".".join(labels[i:]) in SHARED_HOSTS for i in range(len(labels) - 1))

def host_key(value: str | None) -> str:
    """Domain ohne Protokoll, Pfad und `www.`; Umlaut-Domains als Punycode."""
    value = (value or "").strip().lower()
    if not value or "@" in value:
        return ""
    try:
        host = urlparse(value if "://" in value else f"http://{value}").hostname or ""
    except ValueError:
        host = ""
    host = host.rstrip(".").removeprefix("www.")
    if "." not in host:
        return ""
    try:
        host = host.encode("idna").decode("ascii")
    except UnicodeError:
        pass
    return host


def addresses(cell: str | None) -> list[str]:
    return [a.lower().rstrip(".") for a in ADDRESS.findall(cell or "")]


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
    fields, rows = list(reader.fieldnames or []), list(reader)
    if not rows:
        print(f"WARNUNG: {path} enthält keine Einträge. Ist es eine CSV mit Kopfzeile?", file=sys.stderr)
    return fields, rows


def spellings(address: str) -> set[str]:
    """googlemail.com und gmail.com sind dasselbe Postfach."""
    name, _, domain = address.rpartition("@")
    return {f"{name}@gmail.com", f"{name}@googlemail.com"} if domain in ("gmail.com", "googlemail.com") else {address}


def warn_unread(path: str, fields: list[str], rows: list[dict], read: list[str]) -> None:
    """Spalten nennen, die Adressen enthalten, aber nicht als Adressspalte erkannt sind."""
    missed = [f for f in fields if f not in read and any(ADDRESS.search(str(r.get(f) or "")) for r in rows)]
    if missed:
        print(f"WARNUNG: {path}: In {', '.join(missed)} stehen Adressen, die Spalte wird NICHT gelesen. "
              f"Im CRM-Export mit --email-spalten angeben, in der Lead-Liste in E-Mail umbenennen.", file=sys.stderr)

def hosts(cell: str | None) -> list[str]:
    """Alle Domains einer Zelle; Wörter ohne Domain-Form fallen weg."""
    found = (host_key(part) for part in re.split(r"[\s,;|<>\"']+", cell or ""))
    return [h for h in found if HOST.match(h)]


def lines(numbers: list[int]) -> str:
    more = f" und {len(numbers) - 20} weitere" if len(numbers) > 20 else ""
    return ", ".join(map(str, numbers[:20])) + more


def is_freemail(address: str) -> bool:
    return address.rsplit("@", 1)[-1] in FREEMAIL


def columns(fields: list[str], wanted: str | None, hints: tuple[str, ...]) -> list[str]:
    if wanted is not None:
        names = [w.strip() for w in wanted.split(",") if w.strip()]
        return [f for f in fields if f in names]
    return [f for f in fields if any(h in f.strip().lower() for h in hints)]


def blocked(domain: str, domains: set[str]) -> bool:
    """Gleiche Domain oder Subdomain einer gesperrten Domain."""
    labels = domain.split(".")
    return any(".".join(labels[i:]) in domains for i in range(len(labels) - 1))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--crm", action="append", default=[], help="CRM-Export als CSV, mehrfach möglich")
    ap.add_argument("--zusatz", default="", help="weitere Domains oder Adressen, kommagetrennt")
    ap.add_argument("--email-spalten", help="Spalten mit Adressen, kommagetrennt (sonst am Namen erkannt)")
    ap.add_argument("--domain-spalten", help="Spalten mit Website oder Domain, kommagetrennt")
    ap.add_argument("--blocklist", help="Datei für die Blocklist von Instantly (Spalte Blocked)")
    ap.add_argument("--in", dest="infile", help="eigene Lead-Liste (CSV mit email und website)")
    ap.add_argument("--out", help="Lead-Liste ohne gesperrte Zeilen")
    args = ap.parse_args()
    if not args.crm and not args.zusatz.strip():
        print("FEHLER: --crm oder --zusatz angeben", file=sys.stderr)
        return 2
    if bool(args.infile) != bool(args.out):
        print("FEHLER: --in und --out nur zusammen", file=sys.stderr)
        return 2

    domains: set[str] = set()
    emails: set[str] = set()

    def take(address: str) -> None:
        if is_freemail(address):
            emails.update(spellings(address))
        else:
            dom = host_key(address.split("@", 1)[1])
            if dom:
                domains.add(dom)

    def web_domain(host: str) -> str:
        return "" if is_shared(host) or blocked(host, CRM_HOSTS) else host

    for path in args.crm:
        fields, rows = read_table(path)
        mail_cols = columns(fields, args.email_spalten, EMAIL_HEADERS)
        web_cols = [f for f in columns(fields, args.domain_spalten, DOMAIN_HEADERS) if f not in mail_cols]
        for option, names in (("--email-spalten", args.email_spalten), ("--domain-spalten", args.domain_spalten)):
            unknown = [n.strip() for n in (names or "").split(",") if n.strip() and n.strip() not in fields]
            if unknown:
                print(f"WARNUNG: {path} hat keine Spalte {', '.join(unknown)} ({option})", file=sys.stderr)
        if not mail_cols and not web_cols:
            print(f"FEHLER: {path} hat keine Spalte für Adresse oder Website ({', '.join(fields)}). "
                  f"--email-spalten bzw. --domain-spalten setzen.", file=sys.stderr)
            return 2
        print(f"{path}: {len(rows)} Zeilen, gelesen aus {', '.join([*mail_cols, *web_cols])}")
        warn_unread(path, fields, rows, [*mail_cols, *web_cols])
        skipped = []
        for number, row in enumerate(rows, 1):
            mails = [a for col in mail_cols + web_cols for a in addresses(row.get(col))]
            webs = [d for col in web_cols for d in map(web_domain, hosts(row.get(col))) if d]
            for a in mails:
                take(a)
            domains.update(webs)
            if not mails and not webs:
                skipped.append(number)
        if skipped:
            print(f"WARNUNG: {path}: {len(skipped)} Einträge ohne Adresse und ohne eigene Website, sie sind "
                  f"NICHT gesperrt. Von Hand prüfen (Einträge {lines(skipped)})", file=sys.stderr)
    for entry in (e.strip() for e in args.zusatz.split(",")):
        if "@" in entry and addresses(entry):
            for a in addresses(entry):
                take(a)
        elif is_shared(host_key(entry)):
            print(f"WARNUNG: {entry} teilen sich viele (private Postfächer oder Profile), NICHT als Firma gesperrt. "
                  f"Einzelne Adressen angeben.", file=sys.stderr)
        elif host_key(entry):
            domains.add(host_key(entry))
        elif entry:
            print(f"WARNUNG: {entry} ist weder Domain noch Adresse, NICHT gesperrt", file=sys.stderr)

    # Eine Adresse unter einer gesperrten Domain ist schon gesperrt.
    emails = {a for a in emails if not blocked(a.rsplit("@", 1)[1], domains)}
    report = f"Sperrliste: {len(domains)} Domains, {len({min(spellings(a)) for a in emails})} einzelne Adressen (private Postfächer)"

    if args.blocklist:
        with open(args.blocklist, "w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(["Blocked"])
            for entry in [*sorted(domains), *sorted(emails)]:
                writer.writerow([entry])
        report += f" | Blocklist für Instantly: {args.blocklist}"

    if args.infile:
        fields, rows = read_table(args.infile)
        mail_cols = columns(fields, None, EMAIL_HEADERS)
        web_cols = [f for f in columns(fields, None, DOMAIN_HEADERS) if f not in mail_cols]
        if not mail_cols and not web_cols:
            print(f"FEHLER: {args.infile} hat keine Spalte für Adresse oder Website ({', '.join(fields)}). "
                  f"Nichts geprüft, keine Datei geschrieben.", file=sys.stderr)
            return 2
        warn_unread(args.infile, fields, rows, [*mail_cols, *web_cols])
        # Ist nur shop.kunde.de bekannt, ist auch kunde.de derselbe Kunde.
        parents = {".".join(d.split(".")[i:]) for d in domains for i in range(1, d.count("."))}
        parents = {d for d in parents if not is_shared(d)}
        kept, hits, unchecked = [], [], []
        for number, row in enumerate(rows, 1):
            mails = [a for col in mail_cols + web_cols for a in addresses(row.get(col))]
            webs = [d for col in web_cols for d in hosts(row.get(col))]
            mail_domains = [host_key(a.split("@", 1)[1]) for a in mails if not is_freemail(a)]
            # Ein Treffer genügt: Im Zweifel bleibt die ganze Zeile draußen.
            hit = next((a for a in mails if a in emails), "") \
                or next((d for d in [*mail_domains, *webs] if blocked(d, domains) or d in parents), "")
            if hit:
                hits.append(hit)
                continue
            if not mails and not webs:
                unchecked.append(number)
            kept.append(row)
        with open(args.out, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(kept)
        report += f" | Leads behalten: {len(kept)} | gesperrt entfernt: {len(hits)}"
        print(report)
        if hits:
            names = sorted(set(hits))
            print("Gesperrt (nie anschreiben): " + ", ".join(names[:20])
                  + (f" und {len(names) - 20} weitere" if len(names) > 20 else ""))
        if unchecked:
            print(f"WARNUNG: {len(unchecked)} Leads ohne Adresse und ohne Website ließen sich nicht prüfen und "
                  f"stehen noch in der Liste. Nach dem Anreichern erneut prüfen (Einträge {lines(unchecked)})",
                  file=sys.stderr)
        return 0

    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
