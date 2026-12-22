"""One Egg, One Seriously Upgraded Breakfast — make.fun entry.

Writes one plain-text line (under 180 characters, no URLs or
hashtags) to /output/entry.txt. The one smart trick: chili-crisp
fried egg over garlicky yogurt — hot, crisp and fiery against
cool and creamy, ready in about four minutes.
"""
import os

ENTRY = (
    "Fry one egg in chili crisp, slide it onto garlicky yogurt, "
    "tear herbs over top: creamy, crunchy, fiery, and breakfast "
    "gets a plot twist in four minutes."
)


def main() -> None:
    if not 1 <= len(ENTRY) < 180:
        raise ValueError("entry must be under 180 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if "#" in ENTRY or "http" in ENTRY:
        raise ValueError("entry must be plain text, no URLs or hashtags")
    if "egg" not in ENTRY.lower():
        raise ValueError("entry must upgrade one egg")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
