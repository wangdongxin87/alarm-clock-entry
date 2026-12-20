"""Funniest one-line alarm clock review.

Draft thinking: a review format needs a star rating up front, then a
metaphor for being woken brutally. Landlord and eviction language is
funny because the alarm is both relentless and oddly entitled, as if
sleep were a room I only rent by the night.
"""

import os

# Final: short clauses, then "collects daily at dawn" closes the rent gag.
LINE = (
    "Five stars: it doesn't wake me, it evicts me from sleep like "
    "rent's due. No grace period, no snooze mercy. It collects "
    "daily at dawn."
)

MAX_CHARS = 140


def main() -> None:
    # Normalize whitespace so the review is exactly one clean line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
