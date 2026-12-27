from pathlib import Path

LINE = "Sorry, I replied in my head so confidently that I've only just realized my phone wasn't included."


def main() -> None:
    try:
        output = Path("/output")
        output.mkdir(parents=True, exist_ok=True)
        (output / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
