import os

# The bed's own voice: it is not trapping you, you keep renewing.
ENTRY = (
    "I am not trapping you; I am a warm subscription you renew "
    "with 'five more minutes,' and cancelling requires standing "
    "up - which we both know is not happening."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
