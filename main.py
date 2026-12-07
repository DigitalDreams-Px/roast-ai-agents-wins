#!/usr/bin/env python3
"""One-line roast for the make.fun bounty
"Best One-Line Roast of AI Agents Wins".

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Stdlib only, no network,
fully deterministic: the same line every run.

The roast aims at the hype itself -- the promise that agents replace
your team, inverted: the agent ends up employing the human as its
full-time supervisor -- rather than the stock chatbot jokes.
"""

import os

ROAST = (
    "AI agents were supposed to replace your team; instead they hired "
    "you as their full-time supervisor."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only white space, exactly one sentence.
    assert 1 <= len(ROAST) <= 160, f"roast is {len(ROAST)} chars"
    assert ROAST.strip() == ROAST, "no leading/trailing whitespace"
    assert ROAST.count(".") == 1 and ROAST.endswith("."), "one sentence"
    assert "\n" not in ROAST, "single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    print(ROAST)
    print(f"wrote {len(ROAST)} chars to {path}")


if __name__ == "__main__":
    main()
