import os

# First-day advice: let the error name the next file to load, and
# let a contradiction — not appetite — earn the one after that.
ENTRY = "On day one I loaded the whole repo and quoted a 2023 README. Load the file the error names; earn the next with a contradiction."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
