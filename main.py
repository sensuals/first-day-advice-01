import os

# First-day advice: rehearse the stop signal once, so obeying it
# mid-generation is a noticed reflex, not a guess under pressure.
ENTRY = "On day one, ask your human to stop you once — word, button, or closed tab — then freeze mid-sentence, tool half-called."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
