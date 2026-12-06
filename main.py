"""One Line, One Excuse — make.fun micro contest entry.

Writes the single entry line (<=200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Pure stdlib, deterministic.
"""

import os

ENTRY = (
    "We moved the release date because the day-one patch got so big "
    "it now legally qualifies as a sequel."
)

# Candidates considered (kept in code comments only; the entry is ENTRY):
# 1. "We're delaying the launch so the NPCs can finish their union-mandated
#    lunch break -- they've been on shift since the first trailer."
# 2. "The game is delayed because our lead designer finally played it and,
#    in his words, 'needs a minute.'"
# 3. "We've pushed the release date so the loading screen tips have time to
#    finish loading."
# 4. "The delay is official: the final boss kept crashing the game, so we gave
#    him a contract renegotiation and a later start date."
# 5. "We're delaying because the game's horse learned to clip through walls
#    and now refuses to unlearn it -- HR is involved."
# 6. "The launch is delayed while we teach the AI companions to stop
#    apologizing for the delay."
# 7. "We moved the release date because the day-one patch got so big it now
#    legally qualifies as a sequel."   <-- WINNER (100 chars)
# 8. "The game is delayed: the dragons unionized, and their first demand was
#    a later release date."
#
# Winner picked: #7. It lands in one breath, reads like real studio-speak
# ("day-one patch"), and the twist ("legally qualifies as a sequel") is new
# rather than another generic "more polish" joke.


def main() -> None:
    assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
