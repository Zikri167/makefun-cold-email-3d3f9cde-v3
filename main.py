"""Write a reusable cold-email formula to entry.txt.

Design notes from the author: the template front-loads a tiny fill-once
worksheet so a rep gathers every variable before writing, instead of
hunting for details mid-draft. Four subject options let the sender match
tone to the prospect — personal, problem-led, outcome-led, or plain
curiosity — without inventing a new hook each time. The body earns its
ask in order: a concrete trigger proves the note is not mass-blasted,
the weekly cost makes the pain tangible, and a named peer result carries
the credibility so the product claim does not have to. The call to action
is deliberately tiny — one word back — because a cold reader will trade a
reply for a short note long before they trade half an hour for a call.
The follow-up stays in the same thread, repeats that same low-friction
offer, and gives the reader a graceful one-word exit, which protects the
sender's reputation and keeps the door open for a later quarter.
"""

import os
from pathlib import Path

ENTRY = """FILL ONCE: [name] [company] [trigger: hire/launch/post] [pain] [outcome] [peer+result] [product]
SUBJECT — pick one:
1. [name], idea after [trigger]
2. [company]'s [pain] fix?
3. [outcome] without [hassle]
4. Quick question on [area]

Hi [name] — saw [trigger] at [company]. When that happens, [pain] usually costs [team] [hours/$] every week. [product] removes [manual step] so teams get [outcome]; [peer] saw [result] in [timeframe], with no [setup/migration].

Want the 3-line version for [company]? Reply "send" and I'll share exactly what we'd change first — no call, no deck.

[your name] · [role], [your company]

FOLLOW-UP (day 3, same thread)
Hi [name], floating this up once. The note shows how [peer] got [result] and what it would mean for a team your size. Reply "send" and it's yours today. If [pain] is already handled, just say "handled" and I'll close this out.
"""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
