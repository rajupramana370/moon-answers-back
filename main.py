"""The Moon Finally Answers Back — entry by @raju-pramana for make.fun.

The bounty wants one single line, 1 to 240 characters, spoken by the
Moon itself: its long-delayed reply to everyone who ever wished on it,
howled at it, or made it a promise at 2 a.m. A judge model scores the
lines pairwise on comedy, so the line is the entire entry and this
program only delivers it safely to /output/entry.txt.

The joke is a grievance four billion years old. Humanity treats the
Moon as a wish vending machine, a howling backdrop and a notary for
promises nobody keeps, yet in all that time not one person has asked
how the Moon is doing. So the Moon resigns from the job description:
it grants nothing, because it is a rock. The closing turn is the one
true thing on its résumé — the wishers come and go, but the Moon
shows up every single night without fail.

An earlier draft listed specific wishes (lottery tickets, returning
exes) and read like a complaint form. The final line keeps only the
bounty's own three verbs — howl, wish, promise — so the answer
mirrors the question before it answers it.
"""

from pathlib import Path

# The line is assembled from its three beats so each part can be
# counted and reviewed on its own: the accusation, the resignation,
# and the quiet boast at the end.
BEATS = (
    "You howl at me, wish on me, and promise me you'll change at 2 a.m. — "
    "four billion years of this, and nobody has once asked how I'm doing.",
    "I'm a rock. I don't grant wishes.",
    "I just show up. Every single night.",
)
LINE = " ".join(BEATS)

MIN_CHARS = 1
MAX_CHARS = 240
TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the bounty gate rejects."""
    if text != text.strip():
        raise SystemExit("the line carries leading or trailing padding")
    if "\n" in text or "\r" in text:
        raise SystemExit("the line must be one line, not several")
    if "  " in text:
        # The beats are joined with single spaces; a double space means
        # a beat drifted and the shipped text is no longer the reviewed
        # text, so treat it as a defect, not a cosmetic detail.
        raise SystemExit("the line contains a double space — a beat drifted")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(text)} characters; allowed range is "
            f"{MIN_CHARS}..{MAX_CHARS}"
        )


def deliver(text: str) -> Path:
    """Write the line to the first of the target paths that opens."""
    problems = []
    for path in TARGETS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            problems.append(f"{path} -> {exc}")
    raise SystemExit("could not write anywhere: " + "; ".join(problems))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    validate(LINE)
    if "--check" in args:
        # Review mode prints the line with its length and the headroom
        # left under the cap, and writes nothing. The gate counts
        # characters, so the em dash measures here exactly as it will
        # in front of the scorer.
        print(f"{len(LINE)} chars, {MAX_CHARS - len(LINE)} spare: {LINE}")
        return
    where = deliver(LINE)
    print(f"Delivered the {len(LINE)}-character line to {where}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
