from pathlib import Path

TEXT = "I went to the wrong birthday first, ate cake, sang along, joined the family photo, and left at 'Happy 60th, Gerald.'"
OUTPUT_PATH = Path("/output/entry.txt")


def render() -> str:
    return TEXT + "\n"


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(), encoding="utf-8", newline="\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
