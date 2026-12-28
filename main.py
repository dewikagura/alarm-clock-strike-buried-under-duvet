import os

ENTRY = (
    "I went on strike this morning because at 6:10 you buried me under "
    "the duvet for one more snooze, then expected one small clock to "
    "outrun the traffic, the cold toast, and your pre-coffee meeting."
)


def main():
    # Write exactly one sentence for the gate: 1-280 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
