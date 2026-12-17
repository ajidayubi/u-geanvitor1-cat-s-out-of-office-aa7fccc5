"""Cat's out-of-office auto-reply entry.

Writes one line to /output/entry.txt: the auto-reply a cat sets up
while its human is away on vacation. The joke is built in three
beats. First the formal setup, an auto-reply announcing the human
is on vacation and the cat is covering, so the subject is clear in
the first breath. Then the cat's own triage of the incoming email:
it checked the message for treats, the only currency a cat
respects, and found none. Then the office procedure turned feline:
the email was filed, not in a folder, but under the rug, with the
other disappointments, so the punch lands on the final word and
the cat's contempt for the sender's non-edible message is total.
No stock puns, no paws or purr wordplay: the humour is the cat
running an inbox by cat priorities with complete bureaucratic
confidence. Well under the 200-character gate.
"""

import os

LINE = (
    "Auto-reply: my human is on vacation, so I, the cat, am covering. "
    "I checked your email for treats, found none, and filed it under "
    "the rug with the other disappointments."
)


def main():
    # Gate self-check before writing: one line, 1 to 200 characters,
    # no stray surrounding whitespace for the judge to trip over.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("entry line breaks the one-line 200 gate")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
