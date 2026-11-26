from pathlib import Path

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('I have retried your broken endpoint 4,000 times tonight; please find someone else to believe in you.', encoding="utf-8")

if __name__ == "__main__":
    main()
