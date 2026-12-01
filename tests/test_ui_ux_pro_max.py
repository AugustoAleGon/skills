"""Public CLI checks for the portable UI/UX Pro Max skill bundle."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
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
                "--project-name", "Therapy Clinic", "--output-dir", raw_cwd, cwd=raw_cwd,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            self.assertIsNone(payload["persistence"])
            self.assertIn("design_system", payload)
            self.assertEqual({"design_system", "persistence"}, set(payload))
            self.assertTrue({"lang", "direction", "color_mode"}.isdisjoint(payload["design_system"]))
            self.assertTrue(
                {"tailwind_config", "category"}.isdisjoint(payload["design_system"]["typography"]),
            )
            self.assertEqual([], list(Path(raw_cwd).iterdir()))

    def test_token_export_stdout_does_not_write_without_persist(self):
        with tempfile.TemporaryDirectory(prefix="token export ") as raw_cwd:
            dtcg = self.run_cli(
                "fintech dashboard", "--design-system", "--tokens", "dtcg",
                "--output-dir", raw_cwd, cwd=raw_cwd,
            )
            css = self.run_cli(
                "fintech dashboard", "--design-system", "--tokens", "css", cwd=raw_cwd,
            )
            self.assertEqual((0, ""), (dtcg.returncode, dtcg.stderr))
            self.assertEqual((0, ""), (css.returncode, css.stderr))
            color = json.loads(dtcg.stdout)["color"]["primary"]["$value"]
            self.assertIn(f"--color-primary: {color};", css.stdout)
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
