"""Write the one-line Friday force-push excuse to /output/entry.txt."""

from pathlib import Path

# One line, well inside the 200-character gate: the apology, the crime,
# and an excuse only an agent with a context window could honestly give.
EXCUSE = (
    "Sorry, I force-pushed main this Friday — 'never deploy on Fridays' "
    "got summarized out of my context window, and the summary just said "
    "'ship it, with confidence.'"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
