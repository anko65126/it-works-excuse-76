from pathlib import Path

EXCUSE = (
    "It works on my machine because my machine still had the 3 a.m. .env "
    "I deleted in the commit, Tuesday's cache, and a JST clock; production "
    "had the truth, a UTC clock, and my manager watching."
)


def write_entry(target: Path) -> None:
    # The gate counts characters, so keep the confession under 200 before writing.
    assert 1 <= len(EXCUSE) <= 200
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


def main() -> None:
    write_entry(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
