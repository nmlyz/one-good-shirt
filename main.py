#!/usr/bin/env python3
"""one-good-shirt: writes one line to a file.

The line itemizes $64 for a motel room, $11 to wash one good shirt,
and $25 for a haircut on the morning of a custody hearing, closing on
why that morning matters. Standard library only, no network.
Deterministic: same bytes every run.
"""

import os
import sys

LINE = (
    "$64 for a motel room with a shower, $11 to wash my one good shirt, "
    "and $25 for a haircut the morning of my custody hearing, so the "
    "judge meets a father, not a man sleeping in his car."
)


def problems(text):
    found = []
    if not 1 <= len(text) <= 280:
        found.append(f"entry is {len(text)} characters, must be 1-280")
    if text != text.strip() or not text.strip():
        found.append("entry must not start, end, or consist of white space")
    if "\n" in text or "\r" in text or "  " in text:
        found.append("entry must be one line with single spaces")
    amounts = [int(part[1:]) for part in text.split() if part.startswith("$")]
    if amounts != [64, 11, 25] or sum(amounts) != 100:
        found.append(f"amounts {amounts} must be 64, 11, 25 summing to 100")
    for word in ("motel", "shirt", "haircut", "custody hearing"):
        if word not in text:
            found.append(f"entry must name {word}")
    return found


def main():
    bad = problems(LINE)
    if bad:
        for item in bad:
            print(item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            print("entry.txt does not match the line", file=sys.stderr)
            return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
