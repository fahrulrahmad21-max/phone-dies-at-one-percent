"""Write the one-line entry for the Phone Dies at 1% joke contest."""

OPENING = "At 1%, my phone became a medieval scroll:"
STAKES = "one message left, no map,"
PUNCHLINE = "and everyone I love suddenly lived impossibly far away."

LINE = f"{OPENING} {STAKES} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
