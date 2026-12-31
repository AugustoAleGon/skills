"""Standalone packaging and adaptation checks for the 21st skill bundles."""

import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class TwentyFirstSkillTests(unittest.TestCase):
    def test_consolidated_21st_bundles_have_provenance_and_notices(self):
        manifest = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
        skills = manifest["skills"]

        for removed in ("21st-cli-use", "21st-ui-build", "21st-ui-explore", "21st-ui-review"):
            self.assertNotIn(removed, skills)
            self.assertFalse((ROOT / "skills" / removed).exists())

        for name in ("21st", "21st-design-sync", "21st-registry"):
            with self.subTest(skill=name):
                record = skills[name]
                bundle = ROOT / "skills" / name
                self.assertEqual(record["repository"], "https://github.com/21st-dev/skill")
                self.assertEqual(record["license"], "Apache-2.0")
                self.assertEqual(record["paths"], [f"skills/{name}", "LICENSE"])
                self.assertIn(record["revision"], (bundle / "UPSTREAM.md").read_text(encoding="utf-8"))
                self.assertIn("Apache License", (bundle / "LICENSE").read_text(encoding="utf-8"))
                skill_md = (bundle / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("Use the active agent and its current model", skill_md)
                self.assertIn("[provenance](UPSTREAM.md)", skill_md)

    def test_21st_entry_point_preserves_local_adaptations(self):
        bundle = ROOT / "skills/21st"
        skill_md = (bundle / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("A components.json file alone does not activate this skill.", skill_md)
        self.assertIn("Do not invoke 21st hosted AI generation or iteration", skill_md)
        self.assertIn("21st help all", skill_md)
        self.assertIn("21st create sharing local", skill_md)

        openai_yaml = (bundle / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$21st", openai_yaml)
        self.assertIn("current model", openai_yaml)


if __name__ == "__main__":
    unittest.main()
