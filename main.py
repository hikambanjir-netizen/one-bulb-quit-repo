"""Write one fictional Christmas gift tag to /output/entry.txt."""

import os

TAG = "To: Dad. From: The Christmas lights. One bulb quit. The other 199 aren't talking."


def main() -> None:
    # Gate: a single tag, 1-120 characters of UTF-8 text.
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG)


if __name__ == "__main__":
    main()
