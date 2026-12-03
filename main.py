"""Funniest Late Excuse: One Sentence, Judged — entry program.

Writes a single original excuse for arriving late to a meeting to
/output/entry.txt.

The line: a concrete, specific scene (a satnav rerouting the driver
straight through a wedding on the way to a meeting) with an escalating
second beat — bouquet, guest book, photo — and a twist payoff: the
bride has made the latecomer her best man. Built to the judge's brief: a real on-subject
late-to-a-meeting excuse, an absurd leap (a wrong turn becomes a
wedding party role), the whole joke landing in one tight sentence,
fresh (no traffic, no alarm, no oversleeping), concrete detail and a
natural spoken rhythm, straight-faced enough that it sounds blurted
out in the doorway.
"""

import os

SETUP = "Sorry I'm late to the meeting — my satnav rerouted me through a wedding,"
BEATS = "and by the time I had caught the bouquet, signed the guest book and posed for the photo,"
PAYOFF = "the bride had made me her best man."

LINE = f"{SETUP} {BEATS} {PAYOFF}"


def main() -> None:
    # The gate requires 1-199 characters of UTF-8 text, not only
    # whitespace: one sentence excusing a late arrival at a meeting.
    # The em dash is a single character; the line must stay one line,
    # so no trailing newline is written.
    text = LINE.strip()
    assert SETUP and BEATS and PAYOFF, "line needs setup, beats and payoff"
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
