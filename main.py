"""make.fun entry: The Worst Sentence in a Code Review.

Writes the single worst sentence you could hear in a code review — one
line, said as the line itself, 1 to 280 characters per the sealed gate —
to /output/entry.txt.
"""

import os

LINE = "LGTM. I stopped reading after the third nested ternary, but the PR description had bullet points."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} out of range 1-280"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
# makefun-worst-sentence
