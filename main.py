"""Entry for the make.fun bounty: The Honest Excuse.

Writes one boss-ready excuse for a missed deadline to
$OUTPUT_DIR/entry.txt (default /output/entry.txt). The confession is
reverse procrastination: the work was finished early, and the delay
was theatre staged so the effort would look properly sized.
Output is 100 characters, inside the 280-character gate.
"""

import os

# Mechanism: "it's done" lands first so the boss relaxes, then the
# Tuesday reveal reverses the excuse, and the fake-duration clause
# ("took until Friday") carries the punchline in the final words.
TEXT = "Sorry, it's done — it was done Tuesday. I spent three days making it look like it took until Friday."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
