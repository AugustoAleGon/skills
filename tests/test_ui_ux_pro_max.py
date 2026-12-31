"""Public CLI checks for the portable UI/UX Pro Max skill bundle."""

import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[1]
SKILL_SOURCE = REPOSITORY / "skills" / "ui-ux-pro-max"


class UiUxProMaxCliTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = tempfile.TemporaryDirectory(prefix="ui-ux-pro-max-")
        cls.scratch_root = Path(cls.scratch.name)
        cls.skill_dir = cls.scratch_root / "installed skills" / "ui ux pro max"
        shutil.copytree(SKILL_SOURCE, cls.skill_dir)
        cls.script = cls.skill_dir / "scripts" / "search.py"

    @classmethod
    def tearDownClass(cls):
        cls.scratch.cleanup()

    def run_cli(self, *arguments, cwd):
        return subprocess.run(
            [sys.executable, str(self.script), *arguments],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_domain_and_stack_search_work_from_arbitrary_cwd_and_spaced_skill_path(self):
        with tempfile.TemporaryDirectory(prefix="unrelated project ") as raw_cwd:
            domain = self.run_cli(
                "dashboard accessibility keyboard focus",
                "--domain", "ux", "--json", cwd=raw_cwd,
            )
            stack = self.run_cli(
                "component state management", "--stack", "react", "--json", cwd=raw_cwd,
            )
            self.assertEqual(0, domain.returncode, domain.stderr)
            self.assertEqual(0, stack.returncode, stack.stderr)
            self.assertEqual("ux", json.loads(domain.stdout)["domain"])
            self.assertGreater(json.loads(domain.stdout)["count"], 0)
            self.assertEqual("react", json.loads(stack.stdout)["stack"])
            self.assertGreater(json.loads(stack.stdout)["count"], 0)

    def test_new_upstream_style_and_ime_guidance_are_searchable(self):
        with tempfile.TemporaryDirectory(prefix="updated catalog ") as raw_cwd:
            style = self.run_cli(
                "Apple Native Experience", "--domain", "style", "--json", cwd=raw_cwd,
            )
            ime = self.run_cli(
                "IME composition Enter", "--domain", "ux", "--json", cwd=raw_cwd,
            )
            self.assertEqual(0, style.returncode, style.stderr)
            self.assertEqual(0, ime.returncode, ime.stderr)
            self.assertEqual(
                "apple-native-experience",
                json.loads(style.stdout)["results"][0]["Style ID"],
            )
            self.assertEqual(
                "IME Composition Enter",
                json.loads(ime.stdout)["results"][0]["Issue"],
            )

    def test_design_system_generation_uses_local_resources_and_does_not_write_by_default(self):
        with tempfile.TemporaryDirectory(prefix="no-write project ") as raw_cwd:
            result = self.run_cli(
                "therapy clinic appointment booking", "--design-system", "--json",
                "--project-name", "Therapy Clinic", cwd=raw_cwd,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            self.assertIsNone(payload["persistence"])
            self.assertIn("design_system", payload)
            self.assertEqual({"design_system", "persistence"}, set(payload))
            self.assertTrue(
                {"lang", "direction", "ui_direction", "color_mode", "dial_conflicts"}
                .isdisjoint(payload["design_system"]),
            )
            self.assertEqual({"color_mode"}, set(payload["design_system"]["source_derivations"]))
            self.assertTrue(
                {"tailwind_config", "category"}.isdisjoint(payload["design_system"]["typography"]),
            )
            self.assertEqual([], list(Path(raw_cwd).iterdir()))

    def test_non_latin_queries_and_rtl_filters_find_qualified_results(self):
        cases = (
            ("電商網站", "product", "Product Type", "E-commerce", ()),
            ("ECサイトのアプリ", "product", "Product Type", "E-commerce", ()),
            ("loja virtual", "product", "Product Type", "E-commerce", ()),
            ("comercio eletronico", "product", "Product Type", "E-commerce", ()),
            ("dashboard", "style", "rtl_level", "full", ("--rtl=full",)),
        )
        for query, domain, field, expected, extra in cases:
            with self.subTest(query=query):
                result = self.run_cli(
                    query, "--domain", domain, "--json", "-n", "1", *extra,
                    cwd=self.scratch_root,
                )
                self.assertEqual((0, ""), (result.returncode, result.stderr))
                rows = json.loads(result.stdout)["results"]
                self.assertEqual([expected], [row[field] for row in rows])

    def test_nuxt_ui_4_13_guidance_and_non_ascii_slug_persistence(self):
        nuxt = self.run_cli(
            "UToggle pressed button", "--stack", "nuxt-ui", "--json", cwd=self.scratch_root,
        )
        self.assertEqual((0, ""), (nuxt.returncode, nuxt.stderr))
        rows = json.loads(nuxt.stdout)["results"]
        self.assertTrue(rows)
        self.assertIn("4.13.3", rows[0]["Applies To"])

        with tempfile.TemporaryDirectory(prefix="unicode slug ") as raw_output:
            first = self.run_cli(
                "saas dashboard", "--design-system", "--json", "-p", "电商平台",
                "--persist", "--output-dir", raw_output, cwd=self.scratch_root,
            )
            second = self.run_cli(
                "fintech app", "--design-system", "--json", "-p", "銀行アプリ",
                "--persist", "--output-dir", raw_output, cwd=self.scratch_root,
            )
            self.assertEqual((0, ""), (first.returncode, first.stderr))
            self.assertEqual((0, ""), (second.returncode, second.stderr))
            first_dir = json.loads(first.stdout)["persistence"]["design_system_dir"]
            second_dir = json.loads(second.stdout)["persistence"]["design_system_dir"]
            self.assertNotEqual(first_dir, second_dir)
            self.assertTrue((Path(first_dir) / "MASTER.md").is_file())
            self.assertTrue((Path(second_dir) / "MASTER.md").is_file())

    def test_store_aliases_shorthand_hex_and_missing_data_error(self):
        store = self.run_cli("coffee shop website", "--domain", "product", "--json", "-n", "1", cwd=self.scratch_root)
        self.assertEqual((0, ""), (store.returncode, store.stderr))
        self.assertEqual("Bakery/Cafe", json.loads(store.stdout)["results"][0]["Product Type"])

        power = self.run_cli("供电商网站", "--domain", "product", "--json", cwd=self.scratch_root)
        self.assertEqual((0, ""), (power.returncode, power.stderr))
        self.assertEqual(0, json.loads(power.stdout)["count"])

        shorthand = self.run_cli("#fff", "--domain", "color", "--json", "-n", "1", cwd=self.scratch_root)
        self.assertEqual((0, ""), (shorthand.returncode, shorthand.stderr))
        self.assertGreater(json.loads(shorthand.stdout)["count"], 0)

        with tempfile.TemporaryDirectory(prefix="missing data ") as raw_tmp:
            broken = Path(raw_tmp) / "skill"
            shutil.copytree(SKILL_SOURCE, broken)
            (broken / "data" / "styles.csv").unlink()
            proc = subprocess.run(
                [sys.executable, str(broken / "scripts" / "search.py"), "saas dashboard", "--design-system", "--json"],
                cwd=raw_tmp, capture_output=True, text=True, check=False,
            )
            self.assertEqual(1, proc.returncode)
            self.assertIn("styles.csv", json.loads(proc.stdout)["error"])
            self.assertIn("Error:", proc.stderr)

    def test_mixed_script_preview_keeps_requested_chrome_direction_and_matching_fonts(self):
        with tempfile.TemporaryDirectory(prefix="localized preview ") as raw_output:
            result = self.run_cli(
                "醫療診所預約", "--design-system", "--preview", "--json",
                "-p", "عيادة Clinic", "--ui-direction", "ltr",
                "--output-dir", raw_output, cwd=self.scratch_root,
            )
            self.assertEqual((0, ""), (result.returncode, result.stderr))
            payload = json.loads(result.stdout)
            self.assertIsNone(payload["persistence"])
            self.assertEqual("zh-Hant", payload["design_system"]["lang"])
            self.assertEqual("ltr", payload["design_system"]["ui_direction"])
            self.assertEqual("Noto Sans TC", payload["design_system"]["typography"]["body"])
            preview = Path(raw_output) / "preview.html"
            self.assertEqual([preview], list(Path(raw_output).iterdir()))
            html = preview.read_text(encoding="utf-8")
            self.assertIn('<html lang="zh-Hant">', html)
            self.assertIn('<h1 dir="auto">عيادة Clinic</h1>', html)

    def test_explicit_light_theme_preserves_product_and_accents(self):
        def generate(query):
            result = self.run_cli(
                query, "--design-system", "--lang", "en", "--json", cwd=self.scratch_root,
            )
            self.assertEqual((0, ""), (result.returncode, result.stderr))
            return json.loads(result.stdout)["design_system"]

        default = generate("developer tool")
        self.assertEqual("dark", default["color_mode"])
        light = generate("developer tool in light mode without dark mode")
        self.assertEqual("light", light["color_mode"])
        self.assertEqual(default["category"], light["category"])
        self.assertEqual(default["colors"]["primary"], light["colors"]["primary"])
        self.assertNotEqual(default["colors"]["background"], light["colors"]["background"])
        self.assertNotIn("light mode default", light["anti_patterns"].lower())

    def test_dense_app_prefers_tables_and_opaque_surfaces(self):
        for query, extra in (
            ("logistics operations admin dashboard", ()),
            ("inventory tracker", ("--density", "7")),
        ):
            with self.subTest(query=query):
                result = self.run_cli(
                    query, "--design-system", "--json", *extra, cwd=self.scratch_root,
                )
                self.assertEqual((0, ""), (result.returncode, result.stderr))
                payload = json.loads(result.stdout)
                self.assertIsNone(payload["persistence"])
                design = payload["design_system"]
                self.assertIn("App Shell", design["pattern"]["name"])
                self.assertIn("Data Table", design["pattern"]["sections"])
                self.assertNotIn("hero", design["pattern"]["sections"].lower())
                self.assertNotIn("glass", design["style"]["name"].lower())
                self.assertNotIn("backdrop blur", design["key_effects"].lower())

    def test_ascii_output_aligns_wide_and_combining_characters(self):
        result = self.run_cli(
            "medical clinic", "--design-system", "-p", "醫療Cafe\u0301", cwd=self.scratch_root,
        )
        self.assertEqual((0, ""), (result.returncode, result.stderr))
        self.assertIn("醫療Cafe\u0301", result.stdout)
        widths = {
            sum(
                2 if unicodedata.east_asian_width(ch) in {"W", "F"} else 1
                for ch in re.sub(r"\033\[[0-9;]*m", "", line)
                if unicodedata.category(ch) not in {"Mn", "Me", "Cf", "Cc"}
            )
            for line in result.stdout.splitlines()
        }
        self.assertEqual(1, len(widths), widths)

    def test_page_overrides_do_not_mistake_author_for_auth(self):
        with tempfile.TemporaryDirectory(prefix="author page ") as raw_output:
            result = self.run_cli(
                "author bio", "--design-system", "--json", "-p", "Editorial",
                "--persist", "--page", "author bio", "--output-dir", raw_output,
                cwd=self.scratch_root,
            )
            self.assertEqual((0, ""), (result.returncode, result.stderr))
            folder = Path(raw_output) / "design-system" / "editorial"
            page = folder / "pages" / "author-bio.md"
            self.assertEqual("success", json.loads(result.stdout)["persistence"]["status"])
            self.assertTrue((folder / "MASTER.md").is_file())
            self.assertIn("> **Page Type:** General", page.read_text(encoding="utf-8"))

            existing = self.run_cli(
                "author bio", "--design-system", "--json", "-p", "Editorial",
                "--persist", "--page", "blog posts", "--output-dir", raw_output,
                cwd=self.scratch_root,
            )
            self.assertEqual((0, ""), (existing.returncode, existing.stderr))
            self.assertEqual("success", json.loads(existing.stdout)["persistence"]["status"])
            self.assertIn(
                "> **Page Type:** Blog / Article",
                (folder / "pages" / "blog-posts.md").read_text(encoding="utf-8"),
            )

    def test_token_export_stdout_does_not_write_without_persist(self):
        with tempfile.TemporaryDirectory(prefix="token export ") as raw_cwd:
            dtcg = self.run_cli(
                "fintech dashboard", "--design-system", "--tokens", "dtcg", cwd=raw_cwd,
            )
            css = self.run_cli(
                "fintech dashboard", "--design-system", "--tokens", "css", cwd=raw_cwd,
            )
            self.assertEqual((0, ""), (dtcg.returncode, dtcg.stderr))
            self.assertEqual((0, ""), (css.returncode, css.stderr))
            color = json.loads(dtcg.stdout)["color"]["primary"]["$value"]
            self.assertIn(f"--color-primary: {color};", css.stdout)
            self.assertEqual([], list(Path(raw_cwd).iterdir()))

    def test_file_write_flags_fail_when_mode_does_not_write_files(self):
        with tempfile.TemporaryDirectory(prefix="write flags ") as raw_cwd:
            cases = (
                (("--design-system", "--page", "checkout"), ("--page", "--persist")),
                (("--design-system", "--output-dir", raw_cwd), ("--output-dir", "--persist", "--preview")),
                (("--design-system", "--force"), ("--force", "--persist", "--preview")),
            )
            for flags, expected_terms in cases:
                with self.subTest(flags=flags):
                    result = self.run_cli("fintech dashboard", *flags, cwd=raw_cwd)
                    self.assertEqual(2, result.returncode)
                    for term in expected_terms:
                        self.assertIn(term, result.stderr)
            self.assertEqual([], list(Path(raw_cwd).iterdir()))

    def test_preview_uses_temp_path_by_default_and_protects_an_explicit_destination(self):
        with tempfile.TemporaryDirectory(prefix="preview cwd ") as raw_cwd:
            options = ("عيادة طبية", "--design-system", "--preview", "--json")
            result = self.run_cli(*options, cwd=raw_cwd)
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            temp_path = Path(payload["preview"]["preview_file"])
            self.assertTrue(temp_path.is_relative_to(Path(tempfile.gettempdir())))
            self.assertEqual([], list(Path(raw_cwd).iterdir()))
            self.assertIsNone(payload["persistence"])
            self.assertIn('<html lang="ar" dir="rtl">', temp_path.read_text(encoding="utf-8"))
            temp_path.unlink()

            target = Path(raw_cwd) / "preview.html"
            target.write_text("Existing preview", encoding="utf-8")
            result = self.run_cli(*options, "--output-dir", raw_cwd, cwd=raw_cwd)
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual("skipped_exists", payload["preview"]["status"])
            self.assertEqual([], payload["preview"]["created_files"])
            self.assertEqual([target], list(Path(raw_cwd).iterdir()))
            self.assertEqual("Existing preview", target.read_text(encoding="utf-8"))

    def test_preview_filters_font_names_from_the_installed_catalog(self):
        typography = self.skill_dir / "data" / "typography.csv"
        self.addCleanup(typography.write_bytes, typography.read_bytes())
        with typography.open(encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source)
            rows = list(reader)
            columns = reader.fieldnames
        for row in rows:
            for field in ("Heading Font", "Body Font"):
                row[field] = "Acme <Display>; Sans-2"
        with typography.open("w", encoding="utf-8", newline="") as destination:
            writer = csv.DictWriter(destination, fieldnames=columns)
            writer.writeheader()
            writer.writerows(rows)

        with tempfile.TemporaryDirectory(prefix="catalog preview ") as raw_output:
            result = self.run_cli(
                "therapy clinic", "--design-system", "--preview", "--json",
                "--output-dir", raw_output, cwd=self.scratch_root,
            )
            self.assertEqual((0, ""), (result.returncode, result.stderr))
            payload = json.loads(result.stdout)
            expected = Path(raw_output) / "preview.html"
            self.assertEqual(expected, Path(payload["preview"]["preview_file"]))
            self.assertIsNone(payload["persistence"])
            html = expected.read_text(encoding="utf-8")
            self.assertEqual(1, html.count("</style>"))
            style = html.split("<style>", 1)[1].split("</style>", 1)[0]
            self.assertIn('--font-heading: "Acme Display Sans-2"', style)
            self.assertIn('--font-body: "Acme Display Sans-2"', style)
            self.assertNotIn("<Display>", style)

    def test_existing_master_blocks_new_sidecars_until_force(self):
        with tempfile.TemporaryDirectory(prefix="existing master ") as raw_output:
            output = Path(raw_output)
            master = output / "design-system" / "ledger" / "MASTER.md"
            master.parent.mkdir(parents=True)
            original = b"# Existing approved decisions\n"
            master.write_bytes(original)
            arguments = (
                "fintech dashboard", "--design-system", "--json", "-p", "Ledger",
                "--persist", "--tokens", "css", "--preview", "--output-dir", raw_output,
            )

            result = self.run_cli(*arguments, cwd=self.scratch_root)
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual("skipped_exists", payload["persistence"]["status"])
            self.assertEqual("skipped_exists", payload["preview"]["status"])
            self.assertEqual([], payload["persistence"]["created_files"])
            self.assertEqual([], payload["preview"]["created_files"])
            self.assertEqual(original, master.read_bytes())
            for name in ("tokens.json", "tokens.css", "preview.html"):
                self.assertFalse((master.parent / name).exists())

            result = self.run_cli(*arguments, "--force", cwd=self.scratch_root)
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            tokens = json.loads((master.parent / "tokens.json").read_text(encoding="utf-8"))
            self.assertEqual(payload["tokens"], tokens)
            color = tokens["color"]["primary"]["$value"]
            self.assertEqual(payload["design_system"]["colors"]["primary"], color)
            for name in ("MASTER.md", "tokens.css", "preview.html"):
                self.assertIn(color, (master.parent / name).read_text(encoding="utf-8"))

    def test_existing_sidecar_blocks_creation_of_an_inconsistent_master(self):
        for name in ("tokens.json", "tokens.css", "preview.html"):
            with self.subTest(name=name), tempfile.TemporaryDirectory(prefix="existing sidecar ") as raw_output:
                folder = Path(raw_output) / "design-system" / "ledger"
                folder.mkdir(parents=True)
                existing = folder / name
                existing.write_bytes(b"Do not replace this artifact")
                result = self.run_cli(
                    "fintech dashboard", "--design-system", "--json", "-p", "Ledger",
                    "--persist", "--tokens", "css", "--preview", "--output-dir", raw_output,
                    cwd=self.scratch_root,
                )
                self.assertEqual(0, result.returncode, result.stderr)
                payload = json.loads(result.stdout)
                self.assertEqual("skipped_exists", payload["persistence"]["status"])
                self.assertEqual("skipped_exists", payload["preview"]["status"])
                self.assertEqual([], payload["persistence"]["created_files"])
                self.assertEqual([], payload["preview"]["created_files"])
                self.assertEqual([existing], list(folder.iterdir()))
                self.assertEqual(b"Do not replace this artifact", existing.read_bytes())

    def test_persistence_creates_requested_files_and_preserves_existing_master(self):
        with tempfile.TemporaryDirectory(prefix="external output ") as raw_output:
            output = Path(raw_output)
            master = output / "design-system" / "therapy-clinic" / "MASTER.md"
            master.parent.mkdir(parents=True)
            original = "# Existing approved decisions\nDo not replace.\n"
            master.write_text(original, encoding="utf-8")

            skipped = self.run_cli(
                "therapy clinic appointment booking", "--design-system", "--json",
                "--project-name", "Therapy Clinic", "--persist", "--output-dir", str(output),
                cwd=self.scratch_root,
            )
            self.assertEqual(0, skipped.returncode, skipped.stderr)
            self.assertEqual("skipped_exists", json.loads(skipped.stdout)["persistence"]["status"])
            self.assertEqual(original, master.read_text(encoding="utf-8"))

            page_args = (
                "therapy clinic appointment booking", "--design-system", "--json",
                "--project-name", "Therapy Clinic", "--persist", "--output-dir", str(output),
                "--page", "dashboard",
            )
            first_page = self.run_cli(*page_args, cwd=self.scratch_root)
            self.assertEqual(0, first_page.returncode, first_page.stderr)
            page = master.parent / "pages" / "dashboard.md"
            original_page = page.read_bytes()
            repeated_page = self.run_cli(*page_args, cwd=self.scratch_root)
            self.assertEqual(0, repeated_page.returncode, repeated_page.stderr)
            persistence = json.loads(repeated_page.stdout)["persistence"]
            self.assertEqual("skipped_exists", persistence["status"])
            self.assertEqual(f"{page} already exists and was not modified.", persistence["message"])
            self.assertEqual([], persistence["created_files"])
            self.assertEqual(original_page, page.read_bytes())
            self.assertEqual(original, master.read_text(encoding="utf-8"))

        with tempfile.TemporaryDirectory(prefix="authorized output ") as raw_output:
            output = Path(raw_output)
            persisted = self.run_cli(
                "therapy clinic appointment booking", "--design-system", "--json",
                "--project-name", "Therapy Clinic", "--persist", "--output-dir", str(output),
                cwd=self.scratch_root,
            )
            self.assertEqual(0, persisted.returncode, persisted.stderr)
            payload = json.loads(persisted.stdout)
            self.assertEqual("success", payload["persistence"]["status"])
            self.assertTrue((output / "design-system" / "therapy-clinic" / "MASTER.md").is_file())

            existing = output / "design-system" / "therapy-clinic" / "MASTER.md"
            existing.write_text("# Prior content\n", encoding="utf-8")
            forced = self.run_cli(
                "therapy clinic appointment booking", "--design-system", "--json",
                "--project-name", "Therapy Clinic", "--persist", "--force",
                "--output-dir", str(output), cwd=self.scratch_root,
            )
            self.assertEqual(0, forced.returncode, forced.stderr)
            self.assertNotEqual("# Prior content\n", existing.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
