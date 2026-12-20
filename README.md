# pinterest-pin-studio

Stdlib-only Pinterest Idea-Pin batch planner, trigram-Jaccard anti-duplicate checker, human-paced multi-board/multi-URL cooldown scheduler, bulk CSV exporter, and `1000x1500` (`2:3`) SVG card renderer with footer-collision protection.

## Features
- **Anti-Duplicate Copy Filter:** Automatically rejects near-duplicate Pin copy via trigram Jaccard similarity before scheduling.
- **Human-Paced Safety Cooldowns:** Enforces minimum cooldowns per board (`180m`), per destination URL (`24h`), and per account daily cap (`8/day`) from `config/pinterest_grid.json`.
- **1000x1500 Vertical SVG Pin Cards:** Generates crisp `2:3` cards with strict title line limits and `body_floor_y` collision guard.
- **Draft-Only Default:** Exports bulk CSV + SVG packages marked `draft_only: true` for clean review before upload.

## Quickstart
```bash
python3 -m pin_studio.cli --input examples/sample_pins.json --out-dir /tmp/pin_demo
python3 -m unittest discover -s tests -v
```

---

## Ecosystem & Related Work

Built as part of the open tooling suite by **Taylor Amarel** / **Teleion Labs**:

- **Hosted Multi-Agent Org-Brain:** [teleionlabs.com](https://teleionlabs.com)
- **Public Benchmarks & Portfolio:** [benchmarks.teleionlabs.com/portfolio/](https://benchmarks.teleionlabs.com/portfolio/)
- **AI Prompting & Workflows Newsletter:** [luxeprompting.com](https://luxeprompting.com)
- **Company & Market Research Briefings:** [lotsofcompanies.com](https://lotsofcompanies.com)

Licensed under the [MIT License](LICENSE).
