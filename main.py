"""Write the pillow's midnight text to /output/entry.txt."""

from pathlib import Path

ENTRY = "You hid your phone under me and it just buzzed. Now we're both keeping secrets."
LIMIT = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry must be 1-{LIMIT} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("."), "entry must end with a period"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output}")


if __name__ == "__main__":
    main()
