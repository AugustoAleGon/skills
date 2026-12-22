"""Public CLI regression checks for the adapted ASD-STE100 import."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
LINTER = ROOT / "skills/asd-ste100/scripts/ste-lint.py"


class SteLintTests(unittest.TestCase):
    def run_linter(self, text, *args):
        result = subprocess.run(
            [sys.executable, str(LINTER), "--json", *args],
            input=text, text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.stderr, "")
        return result.returncode, json.loads(result.stdout)

    def test_description_frontmatter_is_linted_and_preserves_locations(self):
        text = "---\nname: x\ndescription: robust; scalable\n---\nThe job is robust.\n"
        code, report = self.run_linter(text)
        self.assertEqual(code, 1)
        self.assertEqual(report["words"], 6)
        self.assertEqual(
            [(finding["line"], finding["rule"]) for finding in report["violations"]],
            [(3, "marketing-adjective"), (3, "semicolon"),
             (5, "marketing-adjective")],
        )

    def test_description_like_text_in_other_quoted_metadata_is_excluded(self):
        values = (
            '"foo\ndescription: robust;"',
            "'foo\ndescription: robust;'",
            '"foo\\"\ndescription: robust;"',
            "'foo''\ndescription: robust;'",
        )
        for value in values:
            for description in ("", "description: visible; text\n"):
                with self.subTest(value=value, description=description):
                    text = f"---\nexample: {value}\n{description}---\n"
                    code, report = self.run_linter(text)
                    expected = [(4, 21, "semicolon")] if description else []
                    self.assertEqual(code, int(bool(description)))
                    self.assertEqual(report["count"], len(expected))
                    self.assertEqual(report["words"], 2 if description else 0)
                    self.assertEqual(
                        [(v["line"], v["col"], v["rule"])
                         for v in report["violations"]], expected,
                    )

    def test_repeated_disable_flags_accumulate(self):
        text = "a; b. " + " ".join(["word"] * 30) + ".\n"
        code, report = self.run_linter(text, "--disable", "semicolon",
                                       "--disable", "long-sentence")
        self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))

    def test_single_disable_flag_keeps_comma_separated_rules(self):
        code, report = self.run_linter("The robust system; runs.\n", "--disable",
                                       "semicolon,marketing-adjective")
        self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))

    def test_baseline_changes_exit_status_not_findings(self):
        code, report = self.run_linter("The system; runs.\n")
        allowed_code, allowed = self.run_linter("The system; runs.\n", "--baseline", "1")
        self.assertEqual((code, allowed_code), (1, 0))
        self.assertEqual(report["violations"], allowed["violations"])
        self.assertEqual(report["count"], 1)

    def test_modal_adverbs_and_wrapped_code_do_not_raise_findings(self):
        for text in ("The job may already have failed.\n", "Use `a;\nb` now.\n"):
            with self.subTest(text=text):
                code, report = self.run_linter(text)
                self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))

    def test_code_spans_do_not_hide_prose_across_blocks(self):
        cases = (
            ("Use ` as the literal delimiter.\n# Important\n"
             "Do not continue; stop.\nUse ` again.\n", 3),
            ("Use ` as the literal delimiter.\n- Do not continue; stop.\n"
             "- Use ` again.\n", 2),
            ("Use ` as the literal delimiter.\n~~~\nsample\n~~~\n"
             "Do not continue; stop.\nUse ` again.\n", 5),
        )
        for text, line in cases:
            with self.subTest(line=line):
                code, report = self.run_linter(text)
                self.assertEqual(code, 1)
                self.assertEqual(
                    [(v["line"], v["rule"]) for v in report["violations"]],
                    [(line, "semicolon")],
                )

    def test_markdown_inline_markup_is_not_counted_as_prose(self):
        cases = (
            ('See [the docs](https://example.test/a(b;c) "Title; text") now; stop.', [62]),
            ('Use <span title="hidden; text">visible; text</span> now.', [39]),
            ('Read <!-- hidden; text --> visible; text.', [35]),
        )
        for text, columns in cases:
            with self.subTest(text=text):
                code, report = self.run_linter(text)
                self.assertEqual(code, 1)
                self.assertEqual(
                    [(v["col"], v["rule"]) for v in report["violations"]
                     if v["rule"] == "semicolon"],
                    [(column, "semicolon") for column in columns],
                )

    def test_emphasis_closers_end_sentences_without_autolink_interference(self):
        tail = "The " + " ".join(["word"] * 20) + " more words here now."
        for lead in ("**`make test` passes.**", "_Read <https://example.com/a_> first._"):
            with self.subTest(lead=lead):
                code, report = self.run_linter(f"{lead} {tail}\n")
                self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))

    def test_literal_glob_does_not_end_a_sentence(self):
        text = "The " + " ".join(["word"] * 20) + " words match file.* against the list.\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["rule"], v["match"]) for v in report["violations"]],
            [(1, "long-sentence", "27 words")],
        )

    def test_list_fence_does_not_hide_following_item(self):
        code, report = self.run_linter("- ~~~\n  <!--\n- Run tests and\n")
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["rule"]) for v in report["violations"]],
            [(3, "dangling-conjunction")],
        )

    def test_wrapped_phrase_starts_at_its_original_location(self):
        text = "> We spin\nup the server.\n\nThe job may have\nrun twice.\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"], v["match"]) for v in report["violations"]],
            [(1, 6, "phrasal-verb", "spin up")],
        )

    def test_lazy_quote_continues_the_sentence(self):
        text = "> " + " ".join(["word"] * 13) + "\n" + " ".join(["word"] * 13) + ".\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["rule"], v["match"]) for v in report["violations"]],
            [(1, "long-sentence", "26 words")],
        )

    def test_list_fence_masks_code_but_ends_with_the_item(self):
        code, report = self.run_linter("- ```python\n  a; b\n- next; item\n")
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(3, 7, "semicolon")],
        )

    def test_nested_list_can_return_to_parent_prose(self):
        text = "- Parent\n    - Child\n\n    Back in the parent.\n\n    Another; paragraph.\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(6, 12, "semicolon")],
        )

    def test_fence_left_of_quoted_child_uses_parent_quote_depth(self):
        text = "- outer\n  > -    inner\n  >   ```\n  > code; x\n  >   ```\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))

    def test_list_prose_resumes_after_quoted_fence(self):
        cases = (
            ("- a\n  > - ```\n  >   code\n\n    more; y\n", [(5, 9)]),
            ("- outer\n  > - middle\n  >   > - ```\n  >   >   code\n"
             "  >\n    more; text\n  - next; item\n", [(6, 9), (7, 9)]),
        )
        for text, positions in cases:
            with self.subTest(text=text):
                code, report = self.run_linter(text)
                self.assertEqual((code, report["count"], report["hard_count"]),
                                 (1, len(positions), len(positions)))
                self.assertEqual(
                    [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
                    [(line, col, "semicolon") for line, col in positions],
                )

    def test_top_level_blocks_end_list_before_later_fence(self):
        for block in ("```\ncode\n```", "<div>\n</div>", "<!-- note -->"):
            with self.subTest(block=block):
                text = f"- a\n\n{block}\n\n  ```\nmore; x\n  ```\nOut; y.\n"
                code, report = self.run_linter(text)
                self.assertEqual((code, report["count"], report["hard_count"]), (1, 1, 1))
                self.assertEqual(
                    [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
                    [(text.count("\n"), 4, "semicolon")],
                )

    def test_top_level_fence_does_not_close_at_four_columns(self):
        text = "  ```md\n    ```\n    x\n    ```\n  ```\n\nLater; z.\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"], report["hard_count"], report["words"]),
                         (1, 1, 1, 2))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(7, 6, "semicolon")],
        )

    def test_indented_marker_continues_the_paragraph_lazily(self):
        code, report = self.run_linter(" 1.  Run the job\n    -     then; wait\n")
        self.assertEqual((code, report["count"], report["hard_count"]), (1, 1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(2, 15, "semicolon")],
        )

    def test_quoted_list_item_does_not_extend_indented_code_beyond_the_quote(self):
        code, report = self.run_linter("> -     ```\n    code; here\n\nLater; z.\n")
        self.assertEqual((code, report["count"], report["hard_count"], report["words"]),
                         (1, 1, 1, 2))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(4, 6, "semicolon")],
        )

    def test_list_item_starting_with_code_ends_the_previous_sentence(self):
        text = ("Alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi\n"
                "-     code here\n"
                "  omicron pi rho sigma tau upsilon phi chi psi omega one two three end.\n")
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"], report["hard_count"], report["words"],
                          report["violations"]), (0, 0, 0, 28, []))

    def test_autolinks_mask_findings_in_prose_and_in_description(self):
        text = (
            "---\ndescription: See www.x.io/a;b for it.\n---\n"
            "Mail <robust@x.io> or see https://x.io/robust/a;b; then stop.\n"
        )
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(4, 50, "semicolon")],
        )

    def test_backtick_in_table_does_not_close_prose_code_span(self):
        text = "Press the ` key; it opens.\n| a | b ` c |\n|---|---|\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
            [(1, 16, "semicolon")],
        )

    def test_synonym_check_excludes_bare_file_names(self):
        code, report = self.run_linter("Check the figure. Then run Verify.PY now.\n")
        self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))
        text = "Check the figure. Then verify the exported file.\n"
        code, report = self.run_linter(text)
        self.assertEqual((code, report["count"]), (1, 1))
        self.assertEqual(
            [(v["line"], v["col"], v["rule"], v["match"]) for v in report["violations"]],
            [(1, 24, "synonym-rotation", "verify")],
        )

    def test_synonym_check_matches_regular_verb_inflections(self):
        for text, expected_match in (
            ("Remove the old logs. Then the script is deleting the cache.\n", "deleting"),
            ("Check the hash. The tool verified the file.\n", "verified"),
            ("Halt the job. Then the next job stopped.\n", "stopped"),
        ):
            with self.subTest(text=text):
                code, report = self.run_linter(text)
                self.assertEqual((code, report["count"]), (1, 1))
                self.assertEqual(
                    [(v["rule"], v["match"]) for v in report["violations"]],
                    [("synonym-rotation", expected_match)],
                )
        code, report = self.run_linter("Start the service. Read the log from the beginning.\n")
        self.assertEqual((code, report["count"], report["violations"]), (0, 0, []))

    def test_blank_list_items_and_list_html_blocks_preserve_boundaries(self):
        cases = (
            ("-    \n    ```\n  code;\n", []),
            ("-\n\n  text; y\n", [(3, 7)]),
            ("- <div>\n  text; y\n\n  after; z\n", [(2, 7), (4, 8)]),
            ("- a\n  > - <div>\n>   ~~~\n>   code; y\n>   ~~~\n", []),
        )
        for text, positions in cases:
            with self.subTest(text=text):
                code, report = self.run_linter(text)
                self.assertEqual((code, report["count"]), (int(bool(positions)), len(positions)))
                self.assertEqual(
                    [(v["line"], v["col"], v["rule"]) for v in report["violations"]],
                    [(line, col, "semicolon") for line, col in positions],
                )

    def test_invalid_utf8_file_is_a_cli_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.md"
            path.write_bytes(b"Text \xff here.\n")
            result = subprocess.run(
                [sys.executable, str(LINTER), str(path)],
                text=True, capture_output=True, check=False,
            )
        self.assertEqual((result.returncode, result.stdout), (2, ""))
        self.assertIn(f"ste-lint.py: error: cannot read {path}:", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
