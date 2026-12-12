import os

ENTRY = (
    "Your 4-hour video export just hit 98%. Restart required: "
    "this update moved one icon 2 pixels left."
)


def check_entry(text: str) -> str:
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in text or "http" in text:
        raise ValueError("entry must be one plain line without links")
    return text


def main() -> None:
    entry = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
