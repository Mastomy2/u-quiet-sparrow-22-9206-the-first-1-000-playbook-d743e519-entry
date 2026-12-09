#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (<=900 characters) to /output/entry.txt: how a
newcomer makes $1,000 in the first week with an AI agent — the specific
work, who pays, what it costs to start, and how the money lands in 7 days.
"""

import os

ENTRY = (
    "Day 1: pick one trade in your town \u2014 plumbers, dentists, salons \u2014 "
    "and have your agent list 100 local businesses with missed calls or "
    "unanswered Google reviews. Day 2\u20133: the agent drafts a short pitch "
    "and emails or DMs 50 a day, offering a missed-call text-back service: "
    "every missed call gets an instant text offering to book. Price: $260 "
    "setup per shop, 4 shops = $1,040; Stripe takes about 3%, so you keep "
    "just over $1,000. Expect 8 in 10 to ignore you; 50 "
    "pitches should land 4 yeses. If one stalls, pitch 10 more the same day. "
    "Cost to start: $0 \u2014 free agent tier, "
    "your own phone and email. Money: send a Stripe payment link, 50% "
    "upfront before you build anything, 50% when it goes live. Day 4: "
    "first client pays $130. Day 5\u20136: the agent builds each text-back "
    "flow in an afternoon. Day 7: collect the rest \u2014 $1,000 in. First "
    "step today: list 20 businesses in your town."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 900):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-900")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
