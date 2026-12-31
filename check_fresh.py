"""Alarm: the site knows no bulletin / 100 News newer than 30 hours.

Runs AFTER the pages are committed, so it never blocks an update; it only turns
the workflow red. Usual cause: the video titles changed and build.classify()
does not know the new lead (24 Nov - 31 Dec 2026: 38 bulletins filed as stories).
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

MAX_AGE = timedelta(hours=30)   # the longest normal gap since November is 27.6 h


def stale(vids, now):
    out = []
    for kind in ("bulletin", "hundred"):
        times = [datetime.fromisoformat(v["published"].replace("Z", "+00:00"))
                 for v in vids if v["kind"] == kind]
        if not times or now - max(times) > MAX_AGE:
            out.append(f"{kind}: newest is {max(times).isoformat() if times else 'none'}")
    return out


if __name__ == "__main__":
    data = Path(__file__).parent / "data" / "videos.json"
    problems = stale(json.loads(data.read_text(encoding="utf8")), datetime.now(timezone.utc))
    for p in problems:
        print(f"::error::{p} - new video titles? see build.classify()")
    raise SystemExit(1 if problems else 0)
