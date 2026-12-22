"""Write the pajama-excuse entry for the make.fun bounty.

Candidates drafted in-session (all original, limit 120 chars):
1. CHOSEN (114 chars): "I lost a bet to my 7-year-old nephew: pajamas until
   he beats the final boss. He has died 43 times since breakfast."
   Sharpest: a concrete age and death count, a fresh angle (a child's
   video-game bet, not working from home or laundry), and an escalating
   twist -- the excuse gets worse with every one of the 43 deaths.
2. REJECTED (112 chars): "My cat Biscuit scheduled a 9 a.m. nap audit, and
   changing out of these pajamas would be tampering with evidence."
   Cute and specific, but cat-rules-the-house is a familiar angle and the
   legal-evidence twist lands softer than the bet.
3. REJECTED (109 chars): "The building fire drill is at 3 p.m., and I
   refuse to evacuate in anything less dignified than flannel ducks."
   Vivid image, but the excuse is a preference, not a trap -- nothing
   actually stops the narrator from changing.
"""

import os

EXCUSE = (
    "I lost a bet to my 7-year-old nephew: pajamas until he beats "
    "the final boss. He has died 43 times since breakfast."
)


def check_excuse(text: str) -> None:
    """Gate self-check: 1-120 chars, single line, no stray whitespace."""
    assert 1 <= len(text) <= 120, len(text)
    assert "\n" not in text and text.strip() == text


def main() -> None:
    check_excuse(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    # Read-back verification: the file on disk must be exactly the
    # chosen line plus one trailing newline, nothing more.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == EXCUSE + "\n", repr(written)
    check_excuse(written.rstrip("\n"))
    print(EXCUSE)


if __name__ == "__main__":
    main()
