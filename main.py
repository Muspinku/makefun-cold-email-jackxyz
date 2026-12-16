"""Cold email formula any sales team can send.

Writes one reusable, copy-paste-ready formula to /output/entry.txt:
subject variants, a personalized opener, a short body, one low-friction
call to action, and copy-paste follow-ups. Swap the [bracketed] blanks
for any product, prospect, or market.
"""

import os

ENTRY = """SUBJECTS — pick one:
1. [FirstName], quick idea for [Company]
2. Saw [trigger] — worth a look?
3. Still wrestling with [pain]?
4. [PeerCompany] fixed [pain] in [days] days
5. 2-minute idea, no pitch deck

Hi [FirstName] — saw [Company] just [trigger: hired 12 reps / opened office #2 / raised Series B]. At that stage, [pain] usually starts eating [hours or $] a week.

We help [team] [outcome] without [usual hassle]: [Product] [one-line how], so [metric] moves in [timeframe]. [PeerCompany] saw [result: -38% cost] in [days] days.

Open to a 15-min look Tue or Thu morning? Reply "yes" and I'll send the invite — 15 means 15.

— [YourName], [Title], [Product]

FOLLOW-UP (day 3, same thread, paste as-is):
Floating this up — still open to that 15-min look this week? Yes or no is plenty; either way, no chase from me.

FOLLOW-UP (day 10 breakup, paste as-is):
Closing the loop: if this isn't a priority this quarter, no reply needed and I'll stop here. If timing changes, this thread finds me."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
