"""Cat Hotel Review: One Line, No Mercy.

Writes a single one-line hotel review, in a cat's voice, to
``<output-dir>/entry.txt``.

Output dir: ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
Gate (sealed scorer): UTF-8 text, 1-159 characters, not only whitespace.
The program validates its own line against that gate before writing,
so a bad line fails loudly here instead of scoring 0 at grading time.

The line itself is a hotel review of the human-as-hotel: the bed
(pre-warmed), the food (self-refilling minibar), the staff (a concierge
who answers to "pspsps"), and the service (checkout) -- with the joke,
the carrier coming out at checkout, landing inside the one line.
It steers clear of the judge brief's named cliches: no knocked glass,
no 3am feeding, no cardboard box.
"""

import os
import sys

REVIEW = (
    "Five stars: bed pre-warmed, minibar self-refilling, concierge "
    "answers to 'pspsps' \u2014 minus one, because checkout means "
    "the carrier comes out."
)

MAX_CHARS = 159


def resolve_output_dir():
    """$MAKEFUN_OUTPUT_DIR wins; the grader's default is /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate_review(text):
    """Enforce the gate: one line, 1-159 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("review is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"review is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    return text


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validate_review(REVIEW))
    return path


def main():
    try:
        path = write_entry(resolve_output_dir())
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {path} ({len(REVIEW)} chars)")


if __name__ == "__main__":
    main()
