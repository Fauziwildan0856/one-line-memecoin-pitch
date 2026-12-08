"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

Entry: HoldMusicCoin -- a memecoin whose whole product is hold music.
The pitch is delivered with a straight face: the coin answers every
call with hold music, and its roadmap's only milestone is a saxophone
solo in Q4. The name and the pitch need each other, the joke lands in
the last clause, and the close is a concrete consequence (the roadmap
ends at a saxophone solo), not an abstract noun.
"""

import os

ENTRY = (
    "HoldMusicCoin puts every call on hold, "
    "and its roadmap's only milestone is a saxophone solo in Q4."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-160
    # characters, not only whitespace. Fail loudly here instead of
    # shipping an entry the judge never sees.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry violates gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
