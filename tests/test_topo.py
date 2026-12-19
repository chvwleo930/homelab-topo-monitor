from pathlib import Path
import unittest
import yaml

import topo_build

ROOT = Path(__file__).resolve().parent.parent


class TopoTests(unittest.TestCase):
    def test_render_full_and_redacted(self):
        inv = yaml.safe_load((ROOT / "inventory.example.yaml").read_text(encoding="utf-8"))
        full_svg = topo_build.render_svg(inv, redact=False)
        redacted_svg = topo_build.render_svg(inv, redact=True)

        self.assertIn("<svg", full_svg)
        self.assertIn("us.lab.example.net", full_svg)
        self.assertNotIn("us.lab.example.net", redacted_svg)
        self.assertIn("redacted.example.org", redacted_svg)


if __name__ == "__main__":
    unittest.main()
