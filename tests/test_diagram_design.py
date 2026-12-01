"""Standalone packaging and local self-check coverage for Diagram Design."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/diagram-design"


class DiagramDesignTests(unittest.TestCase):
    def run_mermaid(self, source, *arguments, name="sample.mmd"):
        with tempfile.TemporaryDirectory(prefix="diagram-design-mermaid-") as temp:
            path = Path(temp) / name
            path.write_text(source, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(BUNDLE / "scripts/mermaid_extract.py"), str(path), *arguments],
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(path.read_text(encoding="utf-8"), source)
            return result

    def test_standalone_bundle_records_provenance_and_notices(self):
        source = json.loads((ROOT / "sources.json").read_text())["skills"]["diagram-design"]
        self.assertEqual(source["repository"], "https://github.com/cathrynlavery/diagram-design")
        self.assertEqual(source["paths"], ["skills/diagram-design", "LICENSE", "THIRD_PARTY_LICENSES.md"])
        self.assertIn(source["revision"], (BUNDLE / "UPSTREAM.md").read_text())
        for resource in ("LICENSE", "THIRD_PARTY_LICENSES.md", "SKILL.md",
                         "assets/template-motion.html", "references/onboarding.md",
                         "scripts/self_check.py", "scripts/export_png.py"):
            self.assertTrue((BUNDLE / resource).is_file(), resource)
        self.assertIn("Cathryn Lavery", (BUNDLE / "LICENSE").read_text())
        self.assertIn("Tabler Icons", (BUNDLE / "THIRD_PARTY_LICENSES.md").read_text())
        self.assertIn("Standalone installation", (BUNDLE / "SKILL.md").read_text())

    def test_relative_markdown_links_stay_inside_bundle(self):
        self.assertTrue(BUNDLE.is_dir())
        for path in BUNDLE.rglob("*.md"):
            content = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
            for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", content):
                target = target.strip().split()[0].strip("<>").split("#")[0]
                if not target or ":" in target:
                    continue
                resolved = (path.parent / target).resolve()
                self.assertTrue(resolved.is_relative_to(BUNDLE.resolve()), str(path))
                self.assertTrue(resolved.exists(), f"{path}: {target}")

    def test_packaged_self_check_accepts_static_and_animated_examples(self):
        for name in ("example-architecture.html", "template-motion.html"):
            with self.subTest(asset=name):
                result = subprocess.run(
                    [sys.executable, str(BUNDLE / "scripts/self_check.py"),
                     str(BUNDLE / "assets" / name)],
                    capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_self_check_rejects_invalid_input_without_changing_it(self):
        with tempfile.TemporaryDirectory(prefix="diagram-design-check-") as temp:
            path = Path(temp) / "invalid.html"
            content = b"<!doctype html><html><body>No diagram</body></html>"
            path.write_bytes(content)
            result = subprocess.run(
                [sys.executable, str(BUNDLE / "scripts/self_check.py"), str(path)],
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertTrue(result.stdout + result.stderr)
            self.assertEqual(path.read_bytes(), content)

    def test_git_and_schedule_network_variants_are_packaged(self):
        gallery = (BUNDLE / "assets/index.html").read_text()
        for kind in ("git-graph", "schedule-network"):
            self.assertTrue((BUNDLE / f"references/type-{kind}.md").is_file())
            self.assertTrue(f'data-type="{kind}"' in gallery, f"{kind} is absent from the gallery")
            for suffix in ("", "-dark", "-full"):
                name = f"example-{kind}{suffix}.html"
                with self.subTest(asset=name):
                    result = subprocess.run(
                        [sys.executable, str(BUNDLE / "scripts/self_check.py"),
                         str(BUNDLE / "assets" / name)],
                        capture_output=True, text=True, timeout=30,
                    )
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_extracts_quadrant_chart_as_normalized_inert_data(self):
        result = self.run_mermaid(
            'quadrantChart; title "Impact #38; effort"\n'
            'x-axis "Draft --> Ready" --> Shipped\n'
            'y-axis Low\n'
            'quadrant-1 Deliver\n'
            '"Phase: [beta]":::featured: [0, 1] color: #123456\n'
            '"<b>Literal</b>": [0.5, 0.2]\n',
            "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        diagram = json.loads(result.stdout)["diagrams"][0]
        self.assertEqual(diagram["kind"], "quadrant")
        self.assertEqual(diagram["title"], "Impact & effort")
        self.assertEqual(diagram["x_axis"], {"low": "Draft --> Ready", "high": "Shipped"})
        self.assertEqual(diagram["y_axis"], {"low": "Low", "high": ""})
        self.assertEqual(diagram["quadrants"], {"1": "Deliver", "2": "", "3": "", "4": ""})
        self.assertEqual(diagram["points"], [
            {"label": "Phase: [beta]", "x": 0.0, "y": 1.0},
            {"label": "<b>Literal</b>", "x": 0.5, "y": 0.2},
        ])
        self.assertEqual(diagram["discarded"]["style_directives"], 1)
        self.assertEqual(diagram["analysis"]["type_candidates"], ["quadrant"])
        self.assertEqual(diagram["analysis"]["nodes_total"], 2)
        self.assertFalse(diagram["analysis"]["over_node_budget"])
        self.assertEqual(diagram["nodes"], [])
        self.assertEqual(diagram["edges"], [])

    def test_quadrant_budget_flags_without_truncating_json_and_enforces_hard_cap(self):
        def source(count):
            return "quadrantChart\n" + "".join(f"Point {i}: [0.1, 0.9]\n" for i in range(count))

        result = self.run_mermaid(source(13), "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        diagram = json.loads(result.stdout)["diagrams"][0]
        self.assertTrue(diagram["analysis"]["over_node_budget"])
        self.assertEqual(len(diagram["points"]), 13)
        self.assertIn("13 points", " ".join(diagram["notes"]))

        digest = self.run_mermaid(source(13), "--max-rows", "1")
        self.assertEqual(digest.returncode, 0, digest.stderr)
        self.assertIn("[0] quadrant (13p)", digest.stdout)
        self.assertIn("+12 more (use --json)", digest.stdout)
        self.assertNotIn("| Point 1 |", digest.stdout)

        at_limit = self.run_mermaid(source(2000), "--json")
        self.assertEqual(at_limit.returncode, 0, at_limit.stderr)
        self.assertEqual(len(json.loads(at_limit.stdout)["diagrams"][0]["points"]), 2000)

        over_limit = self.run_mermaid(source(2001), "--json")
        self.assertEqual(over_limit.returncode, 2)
        self.assertEqual(over_limit.stdout, "")
        self.assertIn("point limit exceeded (max 2000)", over_limit.stderr)

    def test_rejects_malformed_quadrant_coordinates_and_duplicate_points(self):
        for statement, diagnostic in (
            ("A: [0.1, 0.2", "missing closing ']'"),
            ("A: [0.1, 0.2]]", "non-numeric point coordinate"),
            ("A: [0.1, 0.2, 0.3]", "non-numeric point coordinate"),
            ("A: [west, 0.2]", "non-numeric point coordinate"),
            ("A: [nan, 0.2]", "point coordinate outside [0, 1]"),
            ("A: [0.1, 1.2]", "point coordinate outside [0, 1]"),
            ("A: [0.1, 0.2]\nA: [0.3, 0.4]", "duplicate point label"),
        ):
            with self.subTest(statement=statement):
                result = self.run_mermaid(f"quadrantChart\n{statement}\n", "--json")
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertEqual(result.stdout, "")
                self.assertIn(diagnostic, result.stderr)

    def test_flowchart_header_variants_preserve_graph_semantics(self):
        for header, direction in (("flowchart-elk LR; A-->B;", "LR"),
                                  ("flowchart >; A-->B;", "LR"),
                                  ("graph\nA-->B", "TB")):
            with self.subTest(header=header):
                result = self.run_mermaid(header, "--json")
                self.assertEqual(result.returncode, 0, result.stderr)
                diagram = json.loads(result.stdout)["diagrams"][0]
                self.assertEqual(diagram["kind"], "flowchart")
                self.assertEqual(diagram["direction"], direction)
                self.assertEqual([node["id"] for node in diagram["nodes"]], ["A", "B"])
                self.assertEqual(len(diagram["edges"]), 1)

    def test_existing_mermaid_grammars_keep_json_and_markdown_summary(self):
        source = (
            "```mermaid\ngraph TD; start[\"Input #38; output\"]-->finish;\n```\n"
            "```mermaid\nsequenceDiagram\nA->>B: Request\n```\n"
            "```mermaid\nstateDiagram-v2\n[*] --> Ready\n```\n"
            "```mermaid\nerDiagram\nCUSTOMER ||--o{ ORDER : places\n```\n"
        )
        result = self.run_mermaid(source, "--diagram", "all", "--json", name="sample.md")
        self.assertEqual(result.returncode, 0, result.stderr)
        diagrams = json.loads(result.stdout)["diagrams"]
        self.assertEqual([d["kind"] for d in diagrams],
                         ["flowchart", "sequenceDiagram", "stateDiagram-v2", "erDiagram"])
        self.assertEqual(diagrams[0]["nodes"][0]["label"], "Input & output")
        self.assertTrue(all("points" not in d and "title" not in d for d in diagrams))

        digest = self.run_mermaid(source, "--diagram", "1", "--max-rows", "1", name="sample.md")
        self.assertEqual(digest.returncode, 0, digest.stderr)
        self.assertIn(
            "4 diagram(s): [0] flowchart (2n/1e), [1] sequenceDiagram (2n/1e), "
            "[2] stateDiagram-v2 (2n/1e), [3] erDiagram (2n/1e)",
            digest.stdout,
        )
        self.assertIn("## Diagram 1 — sequenceDiagram", digest.stdout)

    def test_pdf_cli_preflight_runs_without_playwright(self):
        script = BUNDLE / "scripts/export_pdf.py"

        def run(*arguments):
            return subprocess.run([sys.executable, "-S", str(script), *map(str, arguments)],
                                  capture_output=True, text=True, timeout=30)

        help_result = run("--help")
        self.assertEqual(help_result.returncode, 0, help_result.stderr)
        self.assertIn("--page-size", help_result.stdout)
        self.assertIn("--full-page", help_result.stdout)

        with tempfile.TemporaryDirectory(prefix="diagram-design-pdf-") as temp:
            path = Path(temp) / "diagram.html"
            output = path.with_suffix(".pdf")
            result = run(path)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("source file not found", result.stderr)
            path.write_text("<svg viewBox='0 0 1 1'></svg>")

            result = run(path, path)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("same file as the source", result.stderr)
            self.assertEqual(path.read_text(), "<svg viewBox='0 0 1 1'></svg>")

            result = run(path)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stdout, "")
            self.assertIn("Playwright is not available", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
