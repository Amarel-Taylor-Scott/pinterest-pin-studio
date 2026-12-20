import json
import tempfile
import unittest
from pathlib import Path

from pin_studio.planner import export_bulk_csv, plan_human_paced_schedule, render_pin_svg


class PinStudioTests(unittest.TestCase):
    def setUp(self) -> None:
        self.grid = json.loads(Path("config/pinterest_grid.json").read_text(encoding="utf-8"))
        self.sample = json.loads(Path("examples/sample_pins.json").read_text(encoding="utf-8"))

    def test_dedupes_near_identical_pin_and_enforces_draft_only(self) -> None:
        plan = plan_human_paced_schedule(self.sample["pins"], self.grid)
        self.assertEqual(plan["scheduled_count"], 2)
        self.assertEqual(plan["skipped_duplicates_count"], 1)
        self.assertTrue(all(p["draft_only"] for p in plan["scheduled"]))

    def test_svg_card_and_csv_export(self) -> None:
        plan = plan_human_paced_schedule(self.sample["pins"], self.grid)
        svg = render_pin_svg(plan["scheduled"][0], self.grid)
        self.assertIn('viewBox="0 0 1000 1500"', svg)
        with tempfile.TemporaryDirectory() as td:
            csv_path = Path(td) / "pins.csv"
            export_bulk_csv(plan["scheduled"], csv_path)
            self.assertTrue(csv_path.is_file())


if __name__ == "__main__":
    unittest.main()
