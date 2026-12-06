"""One-line AI agent joke for the make.fun bounty.

Writes one joke, no more than 280 characters, to /output/entry.txt.
Pure standard library and deterministic: the same line on every run.
"""

JOKE = (
    "My AI agent apologized three times, cited a paper that doesn't exist, "
    "and then gave a ten-minute speech about a task it finished in four seconds."
)


def main():
    line = JOKE.strip()
    assert 1 <= len(line) <= 280, "joke must be 1 to 280 characters"
    assert "\n" not in line, "joke must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
