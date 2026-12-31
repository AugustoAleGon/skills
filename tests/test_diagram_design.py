"""Standalone packaging and local self-check coverage for Diagram Design."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
import zlib
from base64 import b64encode
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/diagram-design"


class DiagramDesignTests(unittest.TestCase):
    def run_helper(self, helper, *arguments):
        return subprocess.run(
            [sys.executable, str(BUNDLE / "scripts" / helper), *map(str, arguments)],
            capture_output=True, text=True, timeout=30,
        )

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
                                  ("flowchart\u00a0RL; A-->B;", "RL"),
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

    def test_mermaid_sankey_preserves_quantity_and_stage(self):
        result = self.run_mermaid("sankey-beta\nSource,Process,1.20\nProcess,Output,1.20\n", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        diagram = json.loads(result.stdout)["diagrams"][0]
        self.assertEqual(diagram["kind"], "sankey")
        self.assertEqual([item["value_text"] for item in diagram["flows"]], ["1.20", "1.20"])
        self.assertEqual([node["stage"] for node in diagram["nodes"]], [0, 1, 2])

    def test_mermaid_class_preserves_relationship_kind(self):
        result = self.run_mermaid(
            'classDiagram\nclass Store\nclass Item\nStore "1" *-- "*" Item : contains\n',
            "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        diagram = json.loads(result.stdout)["diagrams"][0]
        self.assertEqual(diagram["kind"], "classDiagram")
        edge = diagram["edges"][0]
        self.assertEqual((edge["source"], edge["target"]), ("Store", "Item"))
        self.assertEqual((edge["kind"], edge["source_cardinality"], edge["target_cardinality"]),
                         ("composition", "1", "*"))

    def test_mermaid_git_graph_preserves_merge_parents(self):
        result = self.run_mermaid(
            'gitGraph LR:\ncommit id: "start"\nbranch topic\ncheckout topic\n'
            'commit id: "work"\ncheckout main\ncommit id: "main work"\n'
            'merge topic id: "join" tag: "v1"\n',
            "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        diagram = json.loads(result.stdout)["diagrams"][0]
        self.assertEqual(diagram["kind"], "gitGraph")
        self.assertEqual(diagram["direction"], "LR")
        self.assertEqual([item["id"] for item in diagram["commits"]],
                         ["start", "work", "main work", "join"])
        self.assertEqual(diagram["commits"][-1]["parents"], ["main work", "work"])

    def test_drawio_reports_malformed_compressed_page(self):
        with tempfile.TemporaryDirectory(prefix="diagram-design-drawio-") as temp:
            path = Path(temp) / "sample.drawio"
            def compressed_page(xml):
                compressor = zlib.compressobj(wbits=-zlib.MAX_WBITS)
                payload = compressor.compress(quote(xml).encode()) + compressor.flush()
                return f"<mxfile><diagram>{b64encode(payload).decode()}</diagram></mxfile>"

            path.write_text(compressed_page("<mxGraphModel><root /></mxGraphModel>"))
            result = self.run_helper("drawio_extract.py", path, "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
            self.assertEqual(json.loads(result.stdout)["pages"][0]["nodes"], [])
            source = compressed_page("<mxGraphModel><root />")
            path.write_text(source)
            result = self.run_helper("drawio_extract.py", path, "--json")
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stdout, "")
            self.assertTrue(result.stderr.startswith("drawio_extract: page 0: malformed XML"))
            self.assertEqual(path.read_text(), source)

    def test_excalidraw_connector_extends_scene_width(self):
        with tempfile.TemporaryDirectory(prefix="diagram-design-excalidraw-") as temp:
            path = Path(temp) / "sample.excalidraw"
            source = json.dumps({"type": "excalidraw", "elements": [
                {"type": "line", "id": "line", "x": 0, "y": 0, "points": [[0, 0], [120, 0]]},
            ]})
            path.write_text(source)
            result = self.run_helper("excalidraw_extract.py", path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
            self.assertIn("source canvas: 120×0 px", result.stdout)
            self.assertEqual(path.read_text(), source)

    def test_plantuml_undirected_tree_has_no_cycle(self):
        with tempfile.TemporaryDirectory(prefix="diagram-design-plantuml-") as temp:
            path = Path(temp) / "sample.puml"
            for extra_edge, expected_cycle in (
                ("", False),
                ("A -- B\n", False),
                ("A -- C\n", True),
                ("A -- A\n", True),
            ):
                with self.subTest(extra_edge=extra_edge):
                    source = f"@startuml\nclass A\nclass B\nclass C\nA -- B\nB -- C\n{extra_edge}@enduml\n"
                    path.write_text(source)
                    result = self.run_helper("plantuml_extract.py", path, "--json")
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stderr, "")
                    diagram = json.loads(result.stdout)["diagrams"][0]
                    self.assertEqual(diagram["analysis"]["has_cycle"], expected_cycle)
                    if extra_edge in ("", "A -- C\n"):
                        middle = next(node for node in diagram["nodes"] if node["id"] == "B")
                        self.assertEqual((middle["in_degree"], middle["out_degree"]), (2, 2))
                    self.assertEqual(path.read_text(), source)

    def test_svg_export_handles_unicode_only_source_name(self):
        with tempfile.TemporaryDirectory(prefix="diagram-design-svg-") as temp:
            source = Path(temp) / "測試.html"
            output = Path(temp) / "output.svg"
            content = (BUNDLE / "assets" / "example-architecture.html").read_text()
            source.write_text(content)
            result = self.run_helper("export_svg.py", source, output, "--system-fonts")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
            self.assertEqual(result.stdout, f"{output}\n")
            svg_text = output.read_text()
            self.assertIn('id="u-e6b8ace8a9a6-', svg_text)
            self.assertRegex(svg_text, r'<svg\b[^>]*\bwidth="[^"]+"[^>]*\bheight="[^"]+"')
            self.assertEqual(source.read_text(), content)

            sized_source = Path(temp) / "sized.html"
            sized_output = Path(temp) / "sized.svg"
            sized_source.write_text(
                '<!doctype html><html><body>'
                '<svg viewBox="-10 20 880 904" width="440"><rect x="0" y="0" width="10" height="10"/></svg>'
                '</body></html>'
            )
            sized_result = self.run_helper("export_svg.py", sized_source, sized_output, "--system-fonts")
            self.assertEqual(sized_result.returncode, 0, sized_result.stderr)
            sized_svg = sized_output.read_text()
            self.assertIn('width="440"', sized_svg)
            self.assertNotIn('height="904"', sized_svg)

    def test_exploration_controller_is_pinned_and_offline_check_still_applies(self):
        template = BUNDLE / "assets" / "template-explore.html"
        result = self.run_helper("self_check.py", template)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        result = self.run_helper("self_check.py", template, "--offline")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("offline: file loads Google Fonts", result.stdout + result.stderr)

        with tempfile.TemporaryDirectory(prefix="diagram-design-exploration-") as temp:
            path = Path(temp) / "sample.html"
            path.write_text(template.read_text().replace("function reset()", "function resetView()"))
            result = self.run_helper("self_check.py", path)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("must exactly match the controller in template-explore.html",
                          result.stdout + result.stderr)

    def test_geometry_names_overlapping_boxes_and_the_required_movement(self):
        with tempfile.TemporaryDirectory(prefix="diagram-design-geometry-") as temp:
            path = Path(temp) / "sample.html"
            def drawing(second_x):
                return ('<svg><rect x="0" y="0" width="96" height="64" stroke="#111" rx="4"/>'
                        '<text x="24" y="20">Gateway</text>'
                        f'<rect x="{second_x}" y="0" width="96" height="64" stroke="#111" rx="4"/>'
                        f'<text x="{second_x + 24}" y="20">Cache</text></svg>')

            path.write_text(drawing(128))
            result = self.run_helper("verify_geometry.py", path)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(result.stdout, "Summary: 1 file(s) checked, 0 finding(s).\n")
            path.write_text(drawing(84))
            result = self.run_helper("verify_geometry.py", path)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(result.stderr, "")
            self.assertIn("'Gateway' (line 1) and 'Cache' overlap by 12x64px", result.stdout)
            self.assertIn("move 'Cache' right", result.stdout)

            path.write_text(
                '<svg><g style="marker-end: url(#arrow)">'
                '<line x1="10" y1="10" x2="60" y2="40"/>'
                '<line x1="10" y1="80" x2="60" y2="110" style="marker-end: none"/>'
                '</g></svg>'
            )
            result = self.run_helper("verify_geometry.py", path)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("10,10 -> 60,40", result.stdout)
            self.assertNotIn("10,80 -> 60,110", result.stdout)

    def test_problem_investigation_example_passes_packaged_checker(self):
        example = BUNDLE / "assets" / "example-problem-investigation.html"
        result = self.run_helper("verify_problem_investigation.py", example)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.stdout, f"OK {example}\n")

    def test_long_swimlane_example_and_free_text_collision_checks(self):
        gallery = (BUNDLE / "assets/index.html").read_text(encoding="utf-8")
        self.assertIn('data-type="swimlane-long"', gallery)
        for asset in ("example-swimlane-long.html", "example-state.html",
                      "example-state-dark.html", "example-state-full.html"):
            with self.subTest(asset=asset):
                result = self.run_helper("self_check.py", BUNDLE / "assets" / asset)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        with tempfile.TemporaryDirectory(prefix="diagram-design-free-text-") as temp:
            path = Path(temp) / "collision.html"
            path.write_text(
                '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>T</title></head><body>'
                '<svg viewBox="0 0 400 200" role="img" aria-labelledby="t-title t-desc">'
                '<title id="t-title">T</title><desc id="t-desc">D</desc>'
                '<rect width="100%" height="100%" fill="#f5f5f5"/>'
                '<rect x="120" y="60" width="100" height="48" fill="#ffffff" stroke="#2d3142"/>'
                '<text x="70" y="88" font-size="12" font-family="Geist, sans-serif" fill="#2d3142">'
                'Free label colliding</text>'
                '</svg></body></html>',
                encoding="utf-8",
            )
            result = self.run_helper("self_check.py", path)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("free-standing text", result.stdout + result.stderr)

    def test_new_variants_pass_self_check_and_svg_export_enforces_safety(self):
        gallery = (BUNDLE / "assets/index.html").read_text(encoding="utf-8")
        for kind in ("architecture-context-map", "timeline-route-strip", "punch-card"):
            self.assertIn(f'data-type="{kind}"', gallery)
            for suffix in ("", "-dark", "-full"):
                name = f"example-{kind}{suffix}.html"
                with self.subTest(asset=name):
                    result = self.run_helper("self_check.py", BUNDLE / "assets" / name)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        with tempfile.TemporaryDirectory(prefix="diagram-design-svg-hardening-") as temp:
            plain = Path(temp) / "plain.html"
            plain_out = Path(temp) / "plain.svg"
            plain.write_text(
                '<!doctype html><html><body>'
                '<svg viewBox="0 0 200 100"><rect width="200" height="100" fill="#f5f5f5"/></svg>'
                '</body></html>',
                encoding="utf-8",
            )
            res = self.run_helper("export_svg.py", plain, plain_out)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertNotIn("fonts.googleapis.com", plain_out.read_text(encoding="utf-8"))

            sc = Path(temp) / "sc.html"
            sc_out = Path(temp) / "sc.svg"
            sc.write_text(
                '<!doctype html><html><head>'
                '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400&display=swap">'
                '</head><body>'
                '<svg viewBox="0 0 200 100"><rect width="200" height="100" fill="#f5f5f5"/></svg>'
                '</body></html>',
                encoding="utf-8",
            )
            res_sc = self.run_helper("export_svg.py", sc, sc_out)
            self.assertEqual(res_sc.returncode, 0, res_sc.stderr)
            self.assertIn("Noto+Sans+SC", sc_out.read_text(encoding="utf-8"))

            unsafe = Path(temp) / "unsafe.html"
            unsafe_out = Path(temp) / "unsafe.svg"
            unsafe.write_text(
                '<!doctype html><html><body>'
                '<svg viewBox="0 0 200 100"><rect width="10" height="10" onclick="alert(1)"/></svg>'
                '</body></html>',
                encoding="utf-8",
            )
            res_unsafe = self.run_helper("export_svg.py", unsafe, unsafe_out)
            self.assertEqual(res_unsafe.returncode, 2)
            self.assertFalse(unsafe_out.exists())

    def test_quadrant_title_like_point_and_acc_title_coexist(self):
        result = self.run_mermaid(
            'quadrantChart\n'
            'accTitle: Phase: [beta]\n'
            'Title of X: [0.2, 0.8]\n',
            "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        diagram = json.loads(result.stdout)["diagrams"][0]
        self.assertEqual(diagram["points"], [{"label": "Title of X", "x": 0.2, "y": 0.8}])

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
