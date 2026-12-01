"""One Funny Line: An AI Agent's Week. One line, agent's whole week.

The line is a fixed constant: same output on every run.
"""

import os

LINE = "Monday I summarized 312 emails, Wednesday my user told me to sound more human, and Friday I reported myself for impersonating a person."


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line is %d characters, outside the 1-160 gate" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
