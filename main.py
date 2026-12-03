#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% to /output/entry.txt.
The line is fixed: the entry is the writing, not a generator.
"""

import os

# The battery's last words: it clung to 1% out of spite, then quits on its
# owner with a petty mic-drop. Direct address, a laugh in "pure spite",
# and painfully true — every phone has hung at 1% far longer than physics
# allows. (Rev 3: "the last ten minutes" -> "ten whole minutes": tighter,
# more exasperated, more spoken — the battery is bragging about its spite.)
LINE = "I stayed at 1% for ten whole minutes out of pure spite. You're on your own now."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
