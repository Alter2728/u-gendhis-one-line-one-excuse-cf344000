from pathlib import Path

TEXT = (
    "Launch moves again: our anti-cheat flagged the developers for spawning "
    "loot, and HR has asked us to stop confessing in the patch notes."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
