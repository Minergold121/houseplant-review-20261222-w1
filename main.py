import os

ENTRY = (
    "Rating: Needs Improvement. Watered twice in Q3, both for guests; "
    "left me three weeks with one ice cube; called my yellowing 'autumnal.' "
    "You're on a PIP. The cactus is my counsel."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
