import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left inside, your "
    "soup becomes an exhibit and the queue buys tickets at noon today."
)


def main():
    # Challenger class: soup becomes a museum exhibit, 133 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
