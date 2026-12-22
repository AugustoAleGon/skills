"""The Query Contract must give one search order for a component bug in a known stack."""

import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
RULE = (
    "For a component bug in a known stack, run the `--domain` search "
    "from item 2 first, then `--stack` for implementation details."
)


class TestQueryContractOrder(unittest.TestCase):
    def test_component_bug_in_known_stack_runs_domain_first(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn(RULE, text)
        self.assertNotIn("add a separate domain search only for a distinct design concern", text)


if __name__ == "__main__":
    unittest.main()
