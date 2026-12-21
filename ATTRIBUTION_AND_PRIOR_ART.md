# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library implementations** released under the MIT License ([LICENSE](LICENSE)). No third-party source code, proprietary platform SDKs, or external template packs are copied or vendored into `pin_studio/`, `config/`, or `examples/`.

| Concept Used | Foundational Author(s) / Standard | Reference | Our Implementation |
| --- | --- | --- | --- |
| Jaccard Index & Character N-Gram Shingling | P. Jaccard (1901); A. Z. Broder (1997) | *Distribution de la flore alpine*; *On the resemblance and containment of documents* | Character-trigram set similarity (`_trigrams()` and `trigram_jaccard()`) in `pin_studio/planner.py`. |
| Multi-Constraint Interarrival Cooldown Scheduling | Standard operations research rate-pacing / interval scheduling | Per-resource minimum cooldown & daily quota enforcement | Combined `(board_last, url_last, acct_day_counts)` slot advancement in `plan_human_paced_schedule()`. |
| Scalable Vector Graphics Card Layout | W3C SVG Working Group | Scalable Vector Graphics (SVG) 1.1 Recommendation | HTML-escaped `1000x1500` (`2:3`) SVG card generator with `body_floor_y` collision guard in `render_pin_svg()`. |
| Tabular Schedule Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | `draft_only` bulk schedule exporter in `export_bulk_csv()`. |

Please report any missing attribution or license notice issue via the repository issue tracker.
