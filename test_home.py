"""python test_home.py  (offline): the newest day's videos lead the home page, whatever their type."""
import build


def v(i, kind, day, h=1):
    return {"id": i, "kind": kind, "published": f"2026-12-{day}T{h:02d}:00:00+00:00", "title": i, "desc": ""}


ids = lambda vids: [x["id"] for x in build.current_videos(vids)]
full = [v("recap", "story", 31, 8), v("h", "hundred", 31, 3), v("p", "pulse", 31, 2), v("b", "bulletin", 31), v("old", "bulletin", 30)]
assert ids(full) == ["b", "h", "p", "recap"]
# a bulletin the site could not classify is still at the top
assert "new" in ids([v("new", "story", 31), v("old", "bulletin", 23)])
# early morning: only the bulletin is up, filled with the newest earlier ones; Shorts never
assert ids([v("s", "short", 31, 5), v("b", "bulletin", 31), v("h", "hundred", 30), v("p", "pulse", 29)]) == ["b", "h", "p"]
assert ids([]) == []
print("ok")
