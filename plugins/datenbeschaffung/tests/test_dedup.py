#!/usr/bin/env python3
"""Tests für dedup.py: python3 -I plugins/datenbeschaffung/tests/test_dedup.py

Bestandsindex im Format von export_leads(format="index") ab MCP 4.0.0
(`e` = E-Mail des Leads, leer bei Leads ohne E-Mail; auch null möglich).
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/datenbeschaffung-referenzen/scripts/dedup.py"

INDEX = {"index": [
    {"e": "anna@praxis-a.de", "d": "praxis-a.de", "s": "not_contacted", "se": ["info@praxis-a.de"]},
    {"e": "", "d": "praxis-ohne-mail.de", "s": "not_contacted"},
    {"e": None, "d": "altserver.de", "s": "not_contacted"},
    {"e": "info@gesperrt.de", "d": "gesperrt.de", "s": "do_not_contact"},
    {"e": "kontakt@firma-b.de", "d": "firma-b.de", "s": "contacted"},
    {"e": "", "d": "mueller.de", "s": "not_contacted"},
    {"e": "", "d": "bäckerei-müller.de", "s": "not_contacted"},
    {"e": "", "d": "filiale.kette.de", "s": "not_contacted"},
]}

FIELDS = ["email", "company", "website", "hinweis"]


def run(rows: list[dict], *extra: str) -> tuple[list[dict], str]:
    with tempfile.TemporaryDirectory() as tmp:
        index, src, out = Path(tmp) / "index.json", Path(tmp) / "in.csv", Path(tmp) / "out.csv"
        index.write_text(json.dumps(INDEX), encoding="utf-8")
        with src.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--index", str(index), "--in", str(src),
                                 "--out", str(out), *extra], capture_output=True, text=True, check=True)
        with out.open(encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh)), result.stdout


def run_raw(content: str | bytes, index: dict = INDEX) -> tuple[list[dict] | None, subprocess.CompletedProcess]:
    """Eine Datei, wie der Nutzer sie mitbringt; None, wenn keine Ausgabe entstand."""
    with tempfile.TemporaryDirectory() as tmp:
        idx, src, out = Path(tmp) / "index.json", Path(tmp) / "in.csv", Path(tmp) / "out.csv"
        idx.write_text(json.dumps(index), encoding="utf-8")
        src.write_bytes(content if isinstance(content, bytes) else content.encode())
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--index", str(idx), "--in", str(src),
                                 "--out", str(out)], capture_output=True, text=True)
        if not out.exists():
            return None, result
        with out.open(encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh)), result


class DedupTest(unittest.TestCase):
    def test_null_and_empty_index_address_do_not_crash(self) -> None:
        kept, report = run([{"email": "neu@neu.de", "company": "Neu", "website": "https://neu.de"}])
        self.assertEqual(len(kept), 1)
        self.assertIn("Behalten: 1", report)

    def test_sending_and_secondary_addresses_are_known(self) -> None:
        kept, report = run([{"email": "ANNA@praxis-a.de", "website": "https://praxis-a.de"},
                            {"email": "info@praxis-a.de", "website": "https://praxis-a.de"}])
        self.assertEqual(kept, [])
        self.assertIn("Schon im Bestand entfernt: 2", report)

    def test_row_without_email_on_known_addressless_website_is_the_same_lead(self) -> None:
        kept, _ = run([{"company": "Praxis", "website": "https://www.praxis-ohne-mail.de/kontakt"},
                       {"company": "Alt", "website": "altserver.de"}])
        self.assertEqual(kept, [])

    def test_row_without_email_on_company_with_address_is_only_marked(self) -> None:
        kept, report = run([{"company": "B", "website": "https://firma-b.de"}])
        self.assertIn("firma-schon-im-bestand", kept[0]["hinweis"])
        self.assertIn("ohne E-Mail behalten", report)

    def test_drop_known_domains_without_email_only_hits_rows_without_email(self) -> None:
        kept, _ = run([{"company": "B", "website": "https://firma-b.de"},
                       {"email": "neu@firma-b.de", "website": "https://firma-b.de"}],
                      "--drop-known-domains-ohne-email")
        self.assertEqual([r["email"] for r in kept], ["neu@firma-b.de"])

    def test_do_not_contact_domain_drops_rows_without_email(self) -> None:
        kept, report = run([{"company": "G", "website": "https://gesperrt.de"}])
        self.assertEqual(kept, [])
        self.assertIn("do_not_contact entfernt: 1", report)

    def test_similar_or_sub_hosts_are_not_the_same_lead(self) -> None:
        kept, report = run([{"company": "Bäckerei Müller", "website": "https://baeckerei-mueller.de"},
                            {"company": "Shop", "website": "https://shop.mueller.de"}])
        self.assertEqual(len(kept), 2)
        self.assertEqual([r["hinweis"] for r in kept], ["", ""])
        self.assertIn("Domain-Warnungen: 0", report)

    def test_parent_domain_of_a_known_host_is_only_a_warning(self) -> None:
        kept, report = run([{"company": "Kette", "website": "https://kette.de"}])
        self.assertEqual(len(kept), 1)
        self.assertIn("firma-schon-im-bestand", kept[0]["hinweis"])
        self.assertIn("Domain-Warnungen: 1", report)

    def test_umlaut_and_punycode_hosts_match(self) -> None:
        kept, _ = run([{"company": "Müller", "website": "https://www.xn--bckerei-mller-bfb28a.de/impressum"}])
        self.assertEqual(kept, [])

    def test_german_headers_and_separators_are_understood(self) -> None:
        for text in ("E-Mail,Webseite\ninfo@gesperrt.de,\nneu@neu.de,\n",
                     "Firma;E-Mail;Webseite\nG;;https://gesperrt.de\nN;neu@neu.de;\n",
                     "Firma\tE-Mail\nG\tinfo@gesperrt.de\nN\tneu@neu.de\n"):
            kept, result = run_raw(text)
            self.assertEqual([r["E-Mail"] for r in kept], ["neu@neu.de"], text)
            self.assertIn("do_not_contact entfernt: 1", result.stdout)

    def test_excel_encoding_is_read(self) -> None:
        kept, _ = run_raw("Firma;E-Mail\nMüller;info@gesperrt.de\nGrün;neu@neu.de\n".encode("cp1252"))
        self.assertEqual([r["Firma"] for r in kept], ["Grün"])

    def test_missing_columns_stop_without_a_file(self) -> None:
        kept, result = run_raw("Firma;Ort\nG;Ulm\n")
        self.assertIsNone(kept)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Nichts abgeglichen", result.stderr)

    def test_every_address_of_a_cell_counts(self) -> None:
        kept, _ = run([{"email": "ok@neu.de; info@gesperrt.de"}, {"email": "ok@neu.de, info@praxis-a.de"}])
        self.assertEqual(kept, [])

    def test_blocked_company_is_found_by_address_and_subdomain(self) -> None:
        kept, report = run([{"email": "chef@gesperrt.de", "website": "https://andere-seite.de"},
                            {"email": "chef@filiale.gesperrt.de"},
                            {"website": "https://filiale.gesperrt.de"},
                            {"email": "chef@nichtgesperrt.de"}])
        self.assertEqual([r["email"] for r in kept], ["chef@nichtgesperrt.de"])
        self.assertIn("do_not_contact entfernt: 3", report)

    def test_blocked_lead_without_website_blocks_its_company(self) -> None:
        index = {"index": [{"e": "chef@ohne-seite.de", "d": None, "s": "do_not_contact"}]}
        kept, _ = run_raw("email,website\ninfo@ohne-seite.de,\n,https://ohne-seite.de\nneu@neu.de,\n", index)
        self.assertEqual([r["email"] for r in kept], ["neu@neu.de"])

    def test_mailbox_providers_are_never_a_company(self) -> None:
        index = {"index": [{"e": "weg@gmail.com", "d": "gmail.com", "s": "do_not_contact"},
                           {"e": "weg@hin.ch", "d": None, "s": "do_not_contact"}]}
        kept, _ = run_raw("email,website\nweg@gmail.com,\nandere@gmail.com,\nandere@hin.ch,\n", index)
        self.assertEqual([r["email"] for r in kept], ["andere@gmail.com", "andere@hin.ch"])

    def test_a_blocked_entry_wins_over_a_second_one(self) -> None:
        index = {"index": [{"e": "weg@gmail.com", "d": None, "s": "do_not_contact"},
                           {"e": "x@neu.de", "d": None, "s": "contacted", "se": ["weg@gmail.com"]}]}
        _, result = run_raw("email\nweg@gmail.com\n", index)
        self.assertIn("do_not_contact entfernt: 1", result.stdout)

    def test_profile_links_do_not_stand_for_the_company(self) -> None:
        index = {"index": [{"e": "", "d": "instagram.com", "s": "do_not_contact"},
                           {"e": "x@x.de", "d": "linktr.ee", "s": "do_not_contact"}]}
        for text in ("email,instagram_url\nneu@neu.de,https://instagram.com/neu\n",
                     "email,website\nneu@neu.de,https://www.instagram.com/neu\nzwei@zwei.de,https://linktr.ee/zwei\n"):
            kept, result = run_raw(text, index)
            self.assertEqual(len(kept), text.count("\n") - 1)
            self.assertIn("1 gesperrte Leads haben nur einen Profil-Link", result.stderr)

    def test_googlemail_is_the_same_mailbox_and_unread_addresses_are_named(self) -> None:
        index = {"index": [{"e": "weg@googlemail.com", "d": None, "s": "do_not_contact"}]}
        kept, result = run_raw("email,Kontakt\nweg@gmail.com,\nneu@neu.de,wer@anders.de\n", index)
        self.assertEqual([r["email"] for r in kept], ["neu@neu.de"])
        self.assertIn("In Kontakt stehen Adressen", result.stderr)

    def test_every_address_column_counts(self) -> None:
        kept, _ = run_raw("email,E-Mail 2,website,Homepage\nok@neu.de,info@gesperrt.de,,\n"
                          "ok@neu.de,,https://neu.de,https://gesperrt.de\nneu@neu.de,,https://neu.de,\n")
        self.assertEqual([r["email"] for r in kept], ["neu@neu.de"])

    def test_incomplete_index_is_named(self) -> None:
        _, result = run_raw("email\nneu@neu.de\n", {**INDEX, "total": 10250, "remaining": 250})
        self.assertIn("250 Leads fehlen", result.stderr)
        _, result = run_raw("email\nneu@neu.de\n", {**INDEX, "remaining": 0})
        self.assertNotIn("unvollständig", result.stderr)

    def test_empty_index_and_unchecked_rows_are_named(self) -> None:
        kept, result = run_raw("email,website,company\n,,Ohne alles\n", {"index": []})
        self.assertEqual(len(kept), 1)
        self.assertIn("nichts abgeglichen", result.stderr)
        self.assertIn("1 Zeilen ohne Adresse und ohne eigene Website", result.stderr)

    def test_the_main_domain_of_a_blocked_subdomain_stays_out(self) -> None:
        index = {"index": [
            {"e": "kontakt@praxis.de", "d": "praxis.de", "s": "contacted"},
            {"e": "", "d": "shop.praxis.de", "s": "do_not_contact"},
            {"e": "x@sub.kunde.de", "d": None, "s": "do_not_contact"},
            {"e": "", "d": "laden.myshopify.com", "s": "do_not_contact"},
        ]}
        rows, result = run_raw("email,website\nneu@praxis.de,praxis.de\nneu@kunde.de,\n"
                               "neu@andere.de,https://anderer.myshopify.com\n", index)
        self.assertEqual(["neu@andere.de"], [r["email"] for r in rows])
        self.assertIn("do_not_contact entfernt: 2", result.stdout)


if __name__ == "__main__":
    unittest.main()
