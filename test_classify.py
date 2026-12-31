"""python test_classify.py  (offline: titles really used on the channel)"""
import json

import build

CASES = [
    ("Today's Top Breaking News ! आज 31 दिसंबर 2026 की ताजा खबरें, मुख्य समाचार, बड़ी खबरें @DailyBharat10", "bulletin"),
    ("Today Breaking News, आज 16 दिसंबर 2026 के मुख्य समाचार बड़ी खबरें | Current Affairs | @DailyBharat10", "bulletin"),
    ("आज दिन भर की बड़ी ख़बरें | 23 नवंबर 2026 | Petrol Diesel | Current Affairs | @DailyBharat10", "bulletin"),
    ("Top Super Fastest Bullet 100 News Headlines आज 31 दिसंबर 2026 की फटाफट 100 बड़ी खबरें @DailyBharat10", "hundred"),
    ("Fastest Bullet 100 News: 16 दिसंबर 2026: देश-दुनिया की 100 बड़ी खबरें, IND vs SL | @DailyBharat10", "hundred"),
    ("Fastest 100 News, आज 24 नवंबर 2026 की बाकी करीब 100 खबरें | Current Affairs | @DailyBharat10", "hundred"),
    ("आज की बड़ी ख़बरें | 23 नवंबर 2026 | बाकी करीब 100 ख़बरें | Current Affairs | @DailyBharat10", "hundred"),
    ("Market Pulse, Today's Share Market News ! 31 दिसंबर 2026 की बाज़ार और पैसे की खबरें ! @DailyBharat10", "pulse"),
    ("Evening News, आज 12 दिसंबर 2026 की शाम की बड़ी खबरें | Current Affairs | @DailyBharat10", "story"),
    ("2026 Recap, आज 31 दिसंबर 2026 देश के 15 बड़े बदलाव, Drought and Cyclones | @DailyBharat10", "story"),
    ("Breaking News, आज 17 दिसंबर 2026, पाकिस्तान | @DailyBharat10 #Shorts", "short"),
]

bad = [(t, want, got) for t, want in CASES if (got := build.classify({"title": t, "desc": ""})) != want]
for t, want, got in bad:
    print(f"FAIL want {want}, got {got}: {ascii(t)}")

if build.classify({"title": "Any new title", "desc": "", "kind_hint": "bulletin"}) != "bulletin":
    bad.append("kind_hint ignored")
    print("FAIL: kind_hint ignored")

# Nothing already filed right may move: only "story" records change.
moved = {}
for v in json.loads(build.DATA.read_text(encoding="utf8")):
    new = build.classify(v)
    if new != v["kind"]:
        moved[(v["kind"], new)] = moved.get((v["kind"], new), 0) + 1
print("re-filed:", moved)
raise SystemExit(1 if bad or any(old != "story" for old, _ in moved) else 0)
