"""Pinterest Idea-Pin deduplication, human-paced board scheduler, and 1000x1500 SVG renderer."""
from __future__ import annotations

import csv
import datetime as dt
import html
import textwrap
from pathlib import Path
from typing import Any


def _trigrams(text: str) -> set[str]:
    clean = " ".join((text or "").lower().split())
    if len(clean) < 3:
        return {clean} if clean else set()
    return {clean[i : i + 3] for i in range(len(clean) - 2)}


def trigram_jaccard(a: str, b: str) -> float:
    sa, sb = _trigrams(a), _trigrams(b)
    if not sa or not sb:
        return 0.0
    return float(len(sa & sb)) / float(len(sa | sb))


def plan_human_paced_schedule(
    pins: list[dict[str, Any]],
    grid: dict[str, Any],
    start_date_iso: str = "2026-12-20",
) -> dict[str, Any]:
    """Deduplicate near-identical pin copy and enforce per-board, per-URL, and per-account safety cooldowns."""
    sched_cfg = grid["scheduling"]
    max_jacc = float(grid["dedupe"]["max_trigram_jaccard"])
    board_cd = int(sched_cfg["min_minutes_between_pins_same_board"])
    url_cd = int(sched_cfg["min_minutes_between_pins_same_url"])
    daily_cap = int(sched_cfg["max_pins_per_account_per_day"])
    step_min = int(sched_cfg["stagger_step_minutes"])
    start_hr = int(sched_cfg["default_start_hour_utc"])

    base_dt = dt.datetime.fromisoformat(start_date_iso).replace(hour=start_hr, minute=0, tzinfo=dt.timezone.utc)
    accepted_texts: list[str] = []
    board_last: dict[str, dt.datetime] = {}
    url_last: dict[str, dt.datetime] = {}
    acct_day_counts: dict[tuple[str, str], int] = {}

    scheduled: list[dict[str, Any]] = []
    skipped_duplicates: list[dict[str, Any]] = []
    cursor = base_dt

    for pin in pins:
        combo = f"{pin.get('title', '')} {pin.get('description', '')}".strip()
        dup_score = max((trigram_jaccard(combo, prev) for prev in accepted_texts), default=0.0)
        if dup_score >= max_jacc:
            skipped_duplicates.append({**pin, "skip_reason": "near_duplicate_copy", "similarity": round(dup_score, 3)})
            continue

        acct = str(pin.get("account_slug", "default"))
        board = str(pin.get("board", "general"))
        dest_url = str(pin.get("destination_url", ""))

        slot = cursor
        if board in board_last:
            min_b = board_last[board] + dt.timedelta(minutes=board_cd)
            if slot < min_b:
                slot = min_b
        if dest_url and dest_url in url_last:
            min_u = url_last[dest_url] + dt.timedelta(minutes=url_cd)
            if slot < min_u:
                slot = min_u

        while acct_day_counts.get((acct, slot.strftime("%Y-%m-%d")), 0) >= daily_cap:
            slot = (slot + dt.timedelta(days=1)).replace(hour=start_hr, minute=0)

        day_key = (acct, slot.strftime("%Y-%m-%d"))
        acct_day_counts[day_key] = acct_day_counts.get(day_key, 0) + 1
        board_last[board] = slot
        if dest_url:
            url_last[dest_url] = slot
        accepted_texts.append(combo)
        cursor = slot + dt.timedelta(minutes=step_min)

        kws = [str(k).strip() for k in pin.get("keywords", []) if str(k).strip()]
        seo_desc = f"{pin.get('description', '').strip()} | Keywords: {', '.join(kws)}".strip(" |")
        scheduled.append(
            {
                "pin_id": str(pin.get("pin_id", "")),
                "account_slug": acct,
                "board": board,
                "title": str(pin.get("title", "")).strip(),
                "seo_description": seo_desc,
                "destination_url": dest_url,
                "cta": str(pin.get("cta", "")).strip(),
                "scheduled_utc": slot.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "draft_only": True,
            }
        )

    return {
        "scheduled_count": len(scheduled),
        "skipped_duplicates_count": len(skipped_duplicates),
        "scheduled": scheduled,
        "skipped_duplicates": skipped_duplicates,
    }


def render_pin_svg(pin: dict[str, Any], grid: dict[str, Any]) -> str:
    """Render a 1000x1500 vertical Idea Pin SVG card with strict footer-collision floor guard."""
    c = grid["canvas"]
    w, h = int(c["width"]), int(c["height"])
    t_sz, b_sz = int(c["title_font_size"]), int(c["body_font_size"])
    max_t_lines = int(c["max_title_lines"])
    floor_y = int(c["body_floor_y"])

    title_lines = textwrap.wrap(str(pin.get("title", "")), width=24)[:max_t_lines]
    body_lines = textwrap.wrap(str(pin.get("seo_description", pin.get("description", ""))), width=36)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        f'<rect width="{w}" height="{h}" fill="#0d1117"/>',
        f'<rect x="44" y="44" width="{w - 88}" height="{h - 88}" rx="32" fill="#161b22" stroke="#30363d" stroke-width="3"/>',
        f'<text x="90" y="140" fill="#58a6ff" font-family="sans-serif" font-size="26" font-weight="700">{html.escape(str(pin.get("board", "PIN STUDIO")).upper())}</text>',
    ]
    y = 240
    for line in title_lines:
        parts.append(
            f'<text x="90" y="{y}" fill="#f0f6fc" font-family="sans-serif" font-size="{t_sz}" font-weight="800">{html.escape(line)}</text>'
        )
        y += t_sz + 18

    y += 40
    for line in body_lines:
        if y + b_sz >= floor_y:
            break
        parts.append(
            f'<text x="90" y="{y}" fill="#c9d1d9" font-family="sans-serif" font-size="{b_sz}">{html.escape(line)}</text>'
        )
        y += b_sz + 16

    cta = str(pin.get("cta", "Save & explore more"))
    parts.append(f'<rect x="90" y="{floor_y + 20}" width="{w - 180}" height="82" rx="18" fill="#238636"/>')
    parts.append(
        f'<text x="{w // 2}" y="{floor_y + 72}" text-anchor="middle" fill="#ffffff" font-family="sans-serif" font-size="28" font-weight="700">{html.escape(cta[:52])}</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def export_bulk_csv(scheduled: list[dict[str, Any]], out_csv: Path) -> None:
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_csv, "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["pin_id", "account_slug", "board", "title", "seo_description", "destination_url", "scheduled_utc", "draft_only"])
        for row in scheduled:
            writer.writerow(
                [
                    row["pin_id"],
                    row["account_slug"],
                    row["board"],
                    row["title"],
                    row["seo_description"],
                    row["destination_url"],
                    row["scheduled_utc"],
                    row["draft_only"],
                ]
            )
