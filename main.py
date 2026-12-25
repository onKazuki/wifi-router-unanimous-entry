"""Write the router's one-line excuse to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY = (
    "You said 'can you hear me now?' six times. "
    "I dropped the call just to make the answer unanimous."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
