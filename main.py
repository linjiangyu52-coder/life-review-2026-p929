"""Entry for: Funniest One-Line Review of Your Own Life in 2026.

Writes exactly one sentence to /output/entry.txt. The joke is built
like a film review: a heroic January setup (planner, gym, 6 a.m.
alarm) that collapses into hostage negotiations from under a blanket.
"""

import os

LINE = (
    "A gripping thriller: in January I bought a planner, a gym "
    "membership and a 6 a.m. alarm, then spent 2026 negotiating "
    "with all three from under a blanket."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the gate locally: one sentence, 1-200 characters."""
    text = line.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    # "6 a.m." carries periods that do not end a sentence, so count
    # sentence breaks as a period followed by a space and a capital.
    breaks = sum(
        1 for i in range(len(text) - 2)
        if text[i] == "." and text[i + 1] == " " and text[i + 2].isupper()
    )
    if breaks != 0 or not text.endswith("."):
        raise ValueError("line must be a single sentence ending in a period")
    if "\n" in text:
        raise ValueError("line must fit on one line")
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters, within the {MAX_CHARS}-character gate)")


if __name__ == "__main__":
    main()
