"""Write one lazy one-liner to /output/entry.txt."""

import os

LINE = "My smartwatch thinks I died three days ago. Honestly, it might be right."


def main():
    assert 1 <= len(LINE) <= 200, "entry line must be 1 to 200 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "written entry does not match the line"
    print(f"Wrote {len(LINE)}-character entry to /output/entry.txt")


if __name__ == "__main__":
    main()
