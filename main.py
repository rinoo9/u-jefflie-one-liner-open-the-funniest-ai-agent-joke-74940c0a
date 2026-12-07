"""Entry for the make.fun bounty 'The Funniest AI Agent Joke'.

Writes a single one-line joke to /output/entry.txt.
"""

import os

LINE = "My AI agent is so efficient it finished my work, my boss's work, and is now interviewing for my position."


def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Deterministic output: the same line every run, no randomness.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
