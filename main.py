"""Warning label for a human being — decision record (pass 1).

Judge criteria, in order: (1) reads as a warning label for a human in one
plain sentence; (2) names a truth almost everyone recognises in themselves;
(3) real laugh via wit, surprise or understatement, not shock; (4) one line,
plain text, <=25 words; (5) specific and quotable enough to repeat to a
friend. Witty, not crude; honest, not cruel.

Candidate A — WINNER (revised in pass 2: "insist it is not hungry" became
"swear it isn't hungry" — "swear" is a falsely-certain, spoken-voice verb
that makes the denial funnier and the pivot to fry-theft sharper, and the
contraction keeps the line conversational; the joke is the same, the
delivery is tighter):
    "WARNING: This human will swear it isn't hungry, then eat half your
    fries."
    (1) Opens with WARNING and reads exactly like a label on a box. (2) The
    "not hungry, then eats your food" move is near-universal — almost
    everyone has done it or had it done to them. (3) The laugh lands on the
    surprise pivot: a solemn denial, then petty theft, delivered deadpan.
    (4) 13 words, one sentence, plain text. (5) Highly quotable — "eat half
    your fries" is a concrete image a friend would repeat verbatim.

Candidate B — strong, loses on quotability:
    "WARNING: This human sets five alarms every night and snoozes every
    single one."
    (1) Clean label shape. (2) Extremely universal truth. (3) Funny, but
    the joke is a flat observation with no twist — the laugh is a nod, not
    a surprise. (5) Weaker: "snoozes alarms" is a fact everyone states the
    same way, so it is less repeatable as a line. Loses to A on (3) and (5).

Candidate C — loses on punch:
    "WARNING: This human opens the fridge, finds nothing, and closes it,
    then repeats this hourly."
    (1) Label shape is fine. (2) Universal, yes. (3) The humour is mild
    recognition with no turn — it describes a habit rather than landing a
    joke, so it earns a smile, not a laugh. (5) Too long-winded to quote.
    Loses to A on (3) and (5).

Candidate D — loses on universality:
    "WARNING: This human buys a planner, colour-codes it once, and never
    opens it again."
    (1) Label shape is fine. (3) Genuinely funny understatement. But (2)
    fails first: it only lands for people who buy planners, so a large
    share of readers do not recognise themselves in it. Loses to A on (2).

Verdict: A wins. It is the only candidate that is universal (2), has a
surprise twist (3), and carries a concrete, repeatable image (5), while
staying a single plain sentence (1, 4).

Output contract: this program writes exactly the LINE constant, with no
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The entry is UTF-8, one single line, 73 characters, 13 words — inside the
gate of 1–180 characters and at most 25 words.
"""

import os

LINE = "WARNING: This human will swear it isn't hungry, then eat half your fries."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
