"""The Moon Finally Answers Back — an entry by @raju-pramana for make.fun's
"The Moon Finally Answers Back" bounty.

The bounty asks for exactly one line, 1 to 240 characters long: the line
the Moon says back to everyone who has ever stared up at it — an answer
to the wishes, the howls and the late-night promises. A judge model
compares the lines pairwise and keeps the funnier one, so the line
carries the whole entry and this program is just its courier.

What makes the line work is the Moon's grievance. For four billion
years humanity has treated it as a vending machine for wishes, a
backing track for howling, and a witness to 2 a.m. promises nobody
keeps — and nobody has once asked how the Moon itself is doing. The
comeback lands because the Moon refuses the job description: it is a
rock, not a genie, it grants nothing, and the quiet punchline is the
one thing it does do, without fail — it shows up, every single night,
while the wishers come and go.

The first draft leaned on the lottery ticket and the exes coming back,
a list of specific wishes. It read like a complaint form. The final
line drops the list and keeps the three verbs the bounty itself names
— howl, wish, promise — so the answer mirrors the question, then
answers it with the Moon's own résumé: a rock that keeps its
appointments.
"""

from pathlib import Path

FIRST_HALF = (
    "You howl at me, wish on me, and promise me you'll change at 2 a.m. — "
    "four billion years of this, and nobody has once asked how I'm doing."
)
SECOND_HALF = "I'm a rock. I don't grant wishes. I just show up. Every single night."
LINE = f"{FIRST_HALF} {SECOND_HALF}"

MIN_CHARS = 1
MAX_CHARS = 240
TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def check_line(text: str) -> None:
    """Refuse to ship a line the bounty gate would bounce."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("the line must be a single clean line, no padding")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"the line is {len(text)} characters; the gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )


def write_line(text: str) -> Path:
    """Write the line to the first target path that accepts it."""
    failures = []
    for path in TARGETS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            failures.append(f"{path}: {exc}")
    raise SystemExit("no writable target — " + "; ".join(failures))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    check_line(LINE)
    if "--check" in args:
        # Review mode: show the line, its length and the headroom left
        # under the cap, then write nothing. The gate counts characters,
        # not bytes, so the em-dash in the line measures the same here as
        # it will in front of the scorer.
        spare = MAX_CHARS - len(LINE)
        print(f"{len(LINE)} characters ({spare} to spare): {LINE}")
        return
    written = write_line(LINE)
    print(f"Wrote the {len(LINE)}-character line to {written}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
