#!/usr/bin/env python3
"""Tests für sperrliste.py und instantly_csv.py (Weg ohne DealSupply):
python3 -I plugins/datenbeschaffung/tests/test_instantly.py

Die Daten sind erfunden; die Spalten der Lead-Liste folgen csv-spalten.md, der CRM-Export ist wie
ein Export aus Close aufgebaut (Firmenname, URL, Adressen des Hauptkontakts).
"""
from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/datenbeschaffung-referenzen/scripts"

LEADS = ["email", "firstName", "lastName", "company", "website", "phoneNumber", "city", "kategorie",
         "quelle", "companyClean", "hinweis", "rating", "reviews_count", "place_id",
         "google_rezensionstexte", "inhaber", "inhaber_rolle"]


def write(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def run(script: str, *args: str) -> str:
    result = subprocess.run([sys.executable, "-I", str(SCRIPTS / script), *args],
                            capture_output=True, text=True, check=True)
    return result.stdout


class SperrlisteTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        write(self.dir / "crm.csv", ["display_name", "url", "primary_contact_primary_email", "linkedin_url"], [
            {"display_name": "Kunde A", "url": "https://www.kunde-a.de/", "primary_contact_primary_email": "",
             "linkedin_url": "https://www.linkedin.com/company/kunde-a"},
            {"display_name": "Ex-Kunde B", "url": "", "primary_contact_primary_email": "Chef@Exkunde-B.de"},
            {"display_name": "Privat C", "url": "",
             "primary_contact_primary_email": "privat.c@gmail.com; zweit@gmx.de"},
        ])

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_blocklist_has_header_domains_and_private_addresses(self) -> None:
        report = run("sperrliste.py", "--crm", str(self.dir / "crm.csv"), "--zusatz", "wettbewerber.de",
                     "--blocklist", str(self.dir / "block.csv"))
        with (self.dir / "block.csv").open(encoding="utf-8") as fh:
            lines = fh.read().split()
        self.assertEqual(lines[0], "Blocked")
        self.assertEqual(sorted(lines[1:]), sorted(["exkunde-b.de", "kunde-a.de", "wettbewerber.de",
                                                    "privat.c@gmail.com", "privat.c@googlemail.com", "zweit@gmx.de"]))
        self.assertNotIn("linkedin.com", lines)  # Profil-Link ist keine Firmen-Domain
        self.assertNotIn("gmail.com", lines)  # privates Postfach sperrt nie die ganze Domain
        self.assertIn("3 Domains, 2 einzelne Adressen", report)

    def test_lead_list_loses_blocked_rows(self) -> None:
        write(self.dir / "leads.csv", LEADS, [
            {"email": "info@kunde-a.de", "website": "https://kunde-a.de"},
            {"email": "info@neu.de", "website": "https://filiale.exkunde-b.de"},
            {"email": "privat.c@gmail.com", "website": "https://privat-c.de"},
            {"email": "andere@gmail.com", "website": "https://neu-zwei.de"},
            {"email": "info@neu-drei.de", "website": "https://neu-drei.de"},
        ])
        report = run("sperrliste.py", "--crm", str(self.dir / "crm.csv"), "--in", str(self.dir / "leads.csv"),
                     "--out", str(self.dir / "frei.csv"))
        kept = [r["email"] for r in read(self.dir / "frei.csv")]
        self.assertEqual(kept, ["andere@gmail.com", "info@neu-drei.de"])
        self.assertIn("gesperrt entfernt: 3", report)

    def test_missing_columns_fail_loudly(self) -> None:
        write(self.dir / "leer.csv", ["name"], [{"name": "X"}])
        result = subprocess.run([sys.executable, "-I", str(SCRIPTS / "sperrliste.py"), "--crm",
                                 str(self.dir / "leer.csv"), "--blocklist", str(self.dir / "b.csv")],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("--email-spalten", result.stderr)

    def block(self, crm: str, leads: str = "", *extra: str) -> tuple[list[str], list[dict] | None, subprocess.CompletedProcess]:
        """Dateien, wie der Nutzer sie mitbringt: Blocklist, übrige Leads (None ohne Ausgabe), Ergebnis."""
        for old in ("b.csv", "o.csv"):
            (self.dir / old).unlink(missing_ok=True)
        (self.dir / "k.csv").write_text(crm, encoding="utf-8")
        args = ["--crm", str(self.dir / "k.csv"), "--blocklist", str(self.dir / "b.csv"), *extra]
        if leads:
            (self.dir / "l.csv").write_text(leads, encoding="utf-8")
            args += ["--in", str(self.dir / "l.csv"), "--out", str(self.dir / "o.csv")]
        result = subprocess.run([sys.executable, "-I", str(SCRIPTS / "sperrliste.py"), *args],
                                capture_output=True, text=True)
        blocked = (self.dir / "b.csv").read_text(encoding="utf-8").split()[1:] if (self.dir / "b.csv").exists() else []
        return blocked, read(self.dir / "o.csv") if (self.dir / "o.csv").exists() else None, result

    def test_semicolon_export_keeps_customers_with_only_a_website(self) -> None:
        blocked, _, _ = self.block("Firma;E-Mail;Website\nA;info@kunde-a.de;\nB;;https://www.nur-web.de/kontakt\n")
        self.assertEqual(blocked, ["kunde-a.de", "nur-web.de"])

    def test_lead_list_with_german_headers_and_semicolon_is_checked(self) -> None:
        for leads in ("E-Mail,Webseite\ninfo@kunde-a.de,\nneu@neu.de,\n",
                      "Firma;E-Mail;Webseite\nA;;https://filiale.kunde-a.de\nN;neu@neu.de;\n"):
            _, kept, result = self.block("email\ninfo@kunde-a.de\n", leads)
            self.assertEqual([r["E-Mail"] for r in kept], ["neu@neu.de"], leads)
            self.assertIn("gesperrt entfernt: 1", result.stdout)

    def test_lead_list_without_known_columns_stops_without_a_file(self) -> None:
        _, kept, result = self.block("email\ninfo@kunde-a.de\n", "Firma;Ort\nA;Ulm\n")
        self.assertIsNone(kept)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Nichts geprüft", result.stderr)

    def test_every_address_and_website_of_a_cell_counts(self) -> None:
        blocked, kept, _ = self.block("email,website\n,kunde-a.de; kunde-b.de\nprivat@gmx.de,\n",
                                      'email,website\n"ok@neu.de, info@kunde-b.de",\n'
                                      '"ok@neu.de; Privat@GMX.de",\nok@neu.de,"neu.de, kunde-a.de"\nok@neu.de,neu.de\n')
        self.assertEqual(blocked, ["kunde-a.de", "kunde-b.de", "privat@gmx.de"])
        self.assertEqual([(r["email"], r["website"]) for r in kept], [("ok@neu.de", "neu.de")])

    def test_mailbox_providers_are_never_blocked_as_a_company(self) -> None:
        blocked, kept, result = self.block("email,website\narzt@hin.ch,\nx@proton.me,https://www.gmx.de\n",
                                           "email\narzt@hin.ch\nandere@hin.ch\nandere@gmail.com\n",
                                           "--zusatz", "gmail.com")
        self.assertEqual(blocked, ["arzt@hin.ch", "x@proton.me"])
        self.assertEqual([r["email"] for r in kept], ["andere@hin.ch", "andere@gmail.com"])
        self.assertIn("gmail.com teilen sich viele", result.stderr)

    def test_a_platform_link_never_blocks_the_platform(self) -> None:
        blocked, kept, result = self.block("email,website\n,https://linktr.ee/kunde\n,https://kunde-c.jimdofree.com\n",
                                           "email,website\na@neu.de,https://linktr.ee/neu\nb@neu.de,https://neu.jimdofree.com\n"
                                           "c@neu.de,https://kunde-c.jimdofree.com\n")
        self.assertEqual(blocked, ["kunde-c.jimdofree.com"])
        self.assertEqual([r["email"] for r in kept], ["a@neu.de", "b@neu.de"])
        self.assertIn("NICHT gesperrt", result.stderr)

    def test_googlemail_is_the_same_mailbox_and_unread_addresses_are_named(self) -> None:
        blocked, kept, result = self.block("Firma;Kontakt;E-Mail\nA;chef@gmail.com;\nB;;weg@googlemail.com\n",
                                           "email\nweg@gmail.com\nneu@neu.de\n")
        self.assertEqual(blocked, ["weg@gmail.com", "weg@googlemail.com"])
        self.assertEqual([r["email"] for r in kept], ["neu@neu.de"])
        self.assertIn("In Kontakt stehen Adressen", result.stderr)

    def test_a_known_subdomain_blocks_the_company(self) -> None:
        _, kept, _ = self.block("website\nhttps://shop.kunde-d.de\n",
                                "email,website\ninfo@kunde-d.de,\n,https://kunde-d.de\nneu@neu.de,\n")
        self.assertEqual([r["email"] for r in kept], ["neu@neu.de"])

    def test_left_out_entries_are_named(self) -> None:
        _, kept, result = self.block("name,email,linkedin_url\nA,info@kunde-a.de,\nB,,https://linkedin.com/company/b\n",
                                     "email,website\n,\nneu@neu.de,\n", "--zusatz", "Muster GmbH")
        self.assertEqual(len(kept), 2)
        self.assertIn("1 Einträge ohne Adresse und ohne eigene Website, sie sind NICHT gesperrt", result.stderr)
        self.assertIn("Einträge 2", result.stderr)
        self.assertIn("Muster GmbH ist weder Domain noch Adresse", result.stderr)
        self.assertIn("1 Leads ohne Adresse und ohne Website ließen sich nicht prüfen", result.stderr)

    def test_a_file_without_entries_is_named(self) -> None:
        _, _, result = self.block('[{"email": "info@kunde-a.de"}]\n')
        self.assertIn("enthält keine Einträge", result.stderr)

    def test_unknown_column_option_is_named(self) -> None:
        _, _, result = self.block("email,website\ninfo@kunde-a.de,\n", "", "--domain-spalten", "Webseite")
        self.assertIn("keine Spalte Webseite", result.stderr)


class InstantlyCsvTest(unittest.TestCase):
    def convert(self, rows: list[dict], *extra: str) -> tuple[list[dict], list[str], str]:
        with tempfile.TemporaryDirectory() as tmp:
            src, out = Path(tmp) / "in.csv", Path(tmp) / "out.csv"
            write(src, LEADS + ["kostenlos_testen"], rows)
            report = run("instantly_csv.py", "--in", str(src), "--out", str(out), *extra)
            with out.open(encoding="utf-8", newline="") as fh:
                reader = csv.DictReader(fh)
                return list(reader), list(reader.fieldnames or []), report

    def test_headers_follow_instantly_rules(self) -> None:
        rows, header, report = self.convert([{
            "email": "info@elektro-muster.de", "company": "Elektro Muster GmbH", "website": "https://elektro-muster.de",
            "city": "Stuttgart", "companyClean": "Elektro Muster", "quelle": "apify:x 2026-11-26",
            "hinweis": "rollen-adresse", "rating": "4.8", "place_id": "ChIJ1", "inhaber": "Max Muster",
            "inhaber_rolle": "Inhaber", "google_rezensionstexte": "2026-02-03 · 5★ · Sauber\n2026-01-01 · 4★ · Gut",
            "kostenlos_testen": "True"}])
        self.assertEqual(header[:3], ["Email", "FirstName", "LastName"])
        for name in header:
            self.assertRegex(name, r"^[A-Z][A-Za-z0-9]{0,19}$")
        for internal in ("Quelle", "Hinweis", "PlaceId", "InhaberRolle"):
            self.assertNotIn(internal, header)
        self.assertEqual(rows[0]["Firma"], "Elektro Muster")
        self.assertEqual(rows[0]["Stadt"], "Stuttgart")
        self.assertEqual(rows[0]["KostenlosTesten"], "ja")  # keine Wahrheitswerte
        self.assertIn("\n", rows[0]["Rezensionstexte"])
        self.assertIn("Firma → Custom variable", report)
        self.assertIn("CompanyName → Company name", report)

    def test_role_and_linkedin_are_custom_variables(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src, out = Path(tmp) / "in.csv", Path(tmp) / "out.csv"
            write(src, ["email", "firstName", "lastName", "company", "position", "linkedin_url", "quelle"], [
                {"email": "anna@firma.de", "firstName": "Anna", "lastName": "Beispiel", "company": "Firma GmbH",
                 "position": "Geschäftsführerin", "linkedin_url": "https://www.linkedin.com/in/anna-beispiel",
                 "quelle": "apify:x 2026-12-01"}])
            report = run("instantly_csv.py", "--in", str(src), "--out", str(out))
            rows = read(out)
        self.assertEqual(rows[0]["JobTitle"], "Geschäftsführerin")
        self.assertEqual(rows[0]["LinkedIn"], "https://www.linkedin.com/in/anna-beispiel")
        self.assertIn("JobTitle → Custom variable", report)
        self.assertIn("LinkedIn → Custom variable", report)
        self.assertNotIn("Job title", report)

    def test_owner_becomes_first_name_only_when_unambiguous(self) -> None:
        owners = {"a@a.de": "Dr. Hans-Peter Müller", "b@b.de": "Anna Beispiel und Paul Beispiel",
                  "c@c.de": "Muster GmbH", "d@d.de": "Karl von Stein", "e@e.de": "Dipl.-Ing. Eva Lang",
                  "f@f.de": "Max M."}
        rows, _, report = self.convert([{"email": k, "inhaber": v} for k, v in owners.items()])
        names = {r["Email"]: (r["FirstName"], r["LastName"]) for r in rows}
        self.assertEqual(names["a@a.de"], ("Hans-Peter", "Müller"))
        self.assertEqual(names["e@e.de"], ("Eva", "Lang"))
        for unclear in ("b@b.de", "c@c.de", "d@d.de", "f@f.de"):
            self.assertEqual(names[unclear], ("", ""), unclear)
        self.assertEqual({r["Email"]: r["Inhaber"] for r in rows}["b@b.de"], owners["b@b.de"])
        self.assertIn("aus dem Inhaber 2", report)

    def test_source_names_win_and_switch_off_works(self) -> None:
        rows, _, _ = self.convert([{"email": "x@x.de", "firstName": "Lena", "lastName": "Quelle",
                                    "inhaber": "Max Muster"}])
        self.assertEqual((rows[0]["FirstName"], rows[0]["LastName"]), ("Lena", "Quelle"))
        rows, _, _ = self.convert([{"email": "y@y.de", "inhaber": "Max Muster"}], "--keine-namen-aus-inhaber")
        self.assertEqual(rows[0]["FirstName"], "")

    def test_rows_without_email_are_dropped_and_counted(self) -> None:
        rows, _, report = self.convert([{"email": "", "website": "https://ohne.de"},
                                        {"email": "mit@mit.de", "website": "https://mit.de"}])
        self.assertEqual([r["Email"] for r in rows], ["mit@mit.de"])
        self.assertIn("ohne E-Mail weggelassen: 1", report)


if __name__ == "__main__":
    unittest.main()
