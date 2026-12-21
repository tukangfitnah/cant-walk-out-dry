"""Can't Walk Out Dry: one sleepy excuse, delivered to the alarm.

Writes a single English sentence to /output/entry.txt: a sleepy
person asking their alarm for five more minutes, because Mom has
already told Dad they are in the shower and emerging dry would
expose the cover story. The line is a fixed string, written by
hand for this bounty on 21 Dec 2026. No network, no clock, no
randomness, no input -- every run is byte-identical.

Usage: python3 main.py (writes /output/entry.txt)
   or  python3 main.py <outdir>.
"""

import os
import sys

# The cover story is the joke: Mom's lie only survives if he stays in bed.
ENTRY_TEXT = (
    "Five more minutes, alarm — Mom told Dad I'm in the shower, "
    "and I can't walk out dry."
)
MAX_CHARS = 200


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"

    if "\n" in ENTRY_TEXT:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY_TEXT) > MAX_CHARS:
        print("error: entry exceeds MAX_CHARS", file=sys.stderr)
        return 1
    if not ENTRY_TEXT.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
