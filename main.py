from pathlib import Path

LINE = "Restart required. Your computer has completed the update side quest. Reward: losing all your unsaved work. Press F to pay respects."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
