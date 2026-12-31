"""Standalone packaging and adaptation checks for the emilkowalski/skills imports."""

import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/emilkowalski/skills"
NAMES = [
    "animate-expo",
    "animation-vocabulary",
    "apple-design",
    "ask-emil",
    "ask-sonner",
    "break-ui",
    "choreograph",
    "emil-design-eng",
    "fix-layout-shift",
    "gestures",
    "improve-animations",
    "learn-taste",
    "mobile-native",
    "pick-ui-library",
    "prototype",
    "ui-research",
    "write-swift",
]


class EmilKowalskiSkillsTests(unittest.TestCase):
    def test_all_seventeen_are_self_contained_public_imports(self):
        manifest = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
        for name in NAMES:
            with self.subTest(skill=name):
                self.assertIn(name, manifest["skills"])
                source = manifest["skills"][name]
                self.assertEqual(source["repository"], REPO_URL)
                self.assertEqual(source["license"], "MIT")
                self.assertEqual(source["paths"], [f"skills/{name}", "LICENSE"])
                bundle = ROOT / source["local_path"]
                self.assertIn(source["revision"], (bundle / "UPSTREAM.md").read_text(encoding="utf-8"))
                self.assertIn("Copyright (c) 2026 Emil Kowalski", (bundle / "LICENSE").read_text(encoding="utf-8"))
                self.assertFalse((bundle / ".claude-plugin").exists())
                for doc in bundle.rglob("*.md"):
                    text = doc.read_text(encoding="utf-8")
                    if doc.name != "UPSTREAM.md":
                        self.assertNotIn("/emil:", text, str(doc))
                        self.assertNotIn("../", text, str(doc))
                    for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                        if "://" not in link and not link.startswith("#"):
                            target = (doc.parent / link.split("#", 1)[0]).resolve()
                            self.assertTrue(target.is_relative_to(bundle.resolve()), str(doc))
                            self.assertTrue(target.exists(), str(target))

    def test_portable_adaptations_preserved(self):
        ask_emil = (ROOT / "skills/ask-emil/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Each skill installs independently.", ask_emil)
        self.assertNotIn("skills in this repo.", ask_emil)

        design_eng = (ROOT / "skills/emil-design-eng/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("optional `pick-ui-library` skill", design_eng)

        gestures = (ROOT / "skills/gestures/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("optional `pick-ui-library` skill", gestures)

        layout_shift = (ROOT / "skills/fix-layout-shift/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("user's permission to install dev tooling", layout_shift)


if __name__ == "__main__":
    unittest.main()
