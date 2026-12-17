from pathlib import Path

ENTRY = "My neighbor locked his U-lock through mine at the bike rack, so we waited for a locksmith to divorce us politely."


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            break
        except OSError:
            continue
    print(ENTRY)


if __name__ == "__main__":
    main()
