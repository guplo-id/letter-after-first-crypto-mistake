"""Letter to a friend after their first crypto mistake.

Writes the entry text to /output/entry.txt (falls back to ./entry.txt
when /output is not writable, for local runs).
"""

import os

ENTRY = """Hey. I heard about the coin. The group chat was screaming, the chart was a green wall, and you bought near the top so you would not be left out. I know that shame — refreshing the price at 2 a.m., doing maths to make it hurt less. It does not.

One lesson my own first loss taught me: before you buy, write one sentence saying why. If the only honest sentence is "everyone else is," close the app and sleep. The market will be there tomorrow; that sentence has saved me more than any tip.

You are not behind, and not foolish. You paid a small tuition early, while it was cheap. Keep the screenshot — one day it will be the funniest page of your story, and I will be there to laugh with you."""

assert len(ENTRY) <= 700, len(ENTRY)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
