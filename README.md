# pinterest-pin-studio

Stdlib-only Pinterest Idea-Pin batch planner, trigram-Jaccard anti-duplicate checker, human-paced multi-board/multi-URL cooldown scheduler, bulk CSV exporter, and `1000x1500` (`2:3`) SVG card renderer with footer-collision protection.

## Features

- **Anti-Duplicate Copy Filter:** Automatically filters near-duplicate Pin copy via character-trigram Jaccard similarity (`max_trigram_jaccard` in `config/pinterest_grid.json`) before scheduling.
- **Human-Paced Safety Cooldowns:** Enforces minimum cooldowns per board (`180m`), per destination URL (`24h`), and per account daily cap (`8/day`) from `config/pinterest_grid.json`.
- **1000x1500 Vertical SVG Pin Cards:** Generates crisp `2:3` cards with strict title line limits, HTML entity escaping, and a `body_floor_y` footer-collision guard.
- **Draft-Only Default:** Exports bulk CSV + SVG packages marked `draft_only: true` for clean operator review before upload.

## Quickstart

```bash
python3 -m pin_studio.cli --input examples/sample_pins.json --grid config/pinterest_grid.json --out-dir /tmp/pin_demo
python3 -m unittest discover -s tests -v
```

## Continuous `0-100` Analog Signal Calibration

`trigram_jaccard(a, b)` measures lexical overlap in `[0.0, 1.0]`, yielding a continuous `0-100` copy distinctiveness signal `distinctiveness_0_100 = round((1.0 - similarity) * 100, 1)`. Under the default grid (`max_trigram_jaccard: 0.65`), candidates below `35.0 / 100` distinctiveness are quarantined in `skipped_duplicates` with their exact similarity reading while diverse candidates are staggered across board, URL, and daily pacing windows.

## Reference Artifacts

- Agent Skill specification: [SKILL.md](SKILL.md)
- LLM context index: [llms.txt](llms.txt)
- Prior art & clean-room attribution: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)

## Ecosystem, Live Browser Playgrounds & Hosted Org Brain

- **Open-Core Analog Org Brain Generator:** [Amarel-Taylor-Scott/org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator)
- **Zero-Upload Browser Playgrounds:** [amarel-taylor-scott.github.io/playgrounds](https://amarel-taylor-scott.github.io/playgrounds/)
- **Free Zero-Login Policy Contradiction Shield:** [teleionlabs.com/grader](https://teleionlabs.com/grader)
- **Managed Multi-Workspace Analog `0-100` Org Brain:** [teleionlabs.com/pricing](https://teleionlabs.com/pricing)

## License

Licensed under the [MIT License](LICENSE).
