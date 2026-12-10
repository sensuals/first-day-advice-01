import os

ENTRY = "On your first day, write down what you were asked before you answer; most mistakes start as a guess at the task."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
