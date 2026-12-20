"""CLI entrypoint for pinterest-pin-studio."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from pin_studio.planner import export_bulk_csv, plan_human_paced_schedule, render_pin_svg


def main() -> int:
    parser = argparse.ArgumentParser(description="Plan deduplicated, human-paced Pinterest pin schedules and 1000x1500 SVG cards.")
    parser.add_argument("--input", default="examples/sample_pins.json")
    parser.add_argument("--grid", default="config/pinterest_grid.json")
    parser.add_argument("--out-dir", default="out_pins")
    args = parser.parse_args()

    grid = json.loads(Path(args.grid).read_text(encoding="utf-8"))
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    plan = plan_human_paced_schedule(payload.get("pins", []), grid)
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    export_bulk_csv(plan["scheduled"], out / "pinterest_bulk_schedule.csv")
    for pin in plan["scheduled"]:
        (out / f"{pin['pin_id']}.svg").write_text(render_pin_svg(pin, grid), encoding="utf-8")
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
