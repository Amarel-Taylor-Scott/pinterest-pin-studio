---
name: pinterest-pin-studio
description: Pure-stdlib Pinterest Idea-Pin batch planner with character-trigram Jaccard deduplication, multi-board and multi-URL human-paced cooldown scheduling, bulk CSV export, and 1000x1500 SVG card rendering.
---

# pinterest-pin-studio

Use this skill to plan deduplicated, human-paced Pinterest Pin schedules offline and render `1000x1500` (`2:3`) vertical SVG cards plus draft-only bulk CSV schedules from structured JSON inputs.

## Guarantees and Scope

- Pure Python 3.10+ standard library (`csv`, `datetime`, `html`, `json`, `textwrap`, `argparse`, `pathlib`): zero third-party dependencies, zero network calls, and zero automated live publishing.
- Grid-parameterized (`config/pinterest_grid.json`): canvas geometry (`1000x1500`, font sizes, `max_title_lines`, `body_floor_y`), pacing intervals (`min_minutes_between_pins_same_board`, `min_minutes_between_pins_same_url`, `max_pins_per_account_per_day`, `stagger_step_minutes`), and `max_trigram_jaccard` live in declarative JSON.
- Fail-safe review posture: every scheduled export row carries `draft_only: true` and HTML-escaped SVG text nodes.

## Deterministic CLI Workflow

```bash
# 1. Plan a deduplicated schedule, bulk CSV, and 1000x1500 SVG cards from sample pins
python3 -m pin_studio.cli --input examples/sample_pins.json --grid config/pinterest_grid.json --out-dir /tmp/pin_demo

# 2. Plan a custom pin batch JSON ({"pins": [...]}) with custom cooldown parameters
python3 -m pin_studio.cli --input /path/to/pins.json --grid config/pinterest_grid.json --out-dir /tmp/pin_batch

# 3. Run the deterministic unit test suite
python3 -m unittest discover -s tests -v
```

## Continuous `0-100` Analog Signal Calibration

Pair `trigram_jaccard()` similarity with upstream `0-100` creative readiness and topic-intent signal scores when ordering candidate pins:

| `0-100` Copy Distinctiveness (`(1 - similarity) * 100`) | Similarity Range | Scheduler Action & Calibration Reading |
| --- | --- | --- |
| `70.0 - 100.0` | `0.00 - 0.30` | High creative distinctiveness; schedule into earliest eligible board/URL cooldown slot |
| `35.1 - 69.9` | `0.301 - 0.649` | Moderate lexical overlap; accepted under default `0.65` ceiling and spaced by board/URL cooldowns |
| `0.0 - 35.0` | `0.65 - 1.00` | Near-duplicate contention (`similarity >= max_trigram_jaccard`); quarantined in `skipped_duplicates` |

Order input `pins` by descending `0-100` analog priority before calling `plan_human_paced_schedule()` so the highest-signal creative variant claims the earliest slot when near-duplicate siblings are filtered.

## Reference Files

- Overview and quickstart: [README.md](README.md)
- Default canvas, pacing, and dedupe grid: [config/pinterest_grid.json](config/pinterest_grid.json)
- Synthetic pin batch fixture: [examples/sample_pins.json](examples/sample_pins.json)
- LLM discovery manifest: [llms.txt](llms.txt)
- Prior art and originality notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
