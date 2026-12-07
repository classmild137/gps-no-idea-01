"""The GPS Has No Idea Where You Are.

Writes exactly one line of dialogue to /output/entry.txt: a GPS unit
speaking to a driver who is completely lost. The comedy comes from the
situation itself -- the calm, chirpy navigation voice delivering a
confident instruction a moment after admitting it has no idea where
the driver is. Deterministic: fixed text, no network, no clock,
no randomness.
"""

import os

LINE = (
    "Turn left in 200 metres. I have no idea where you are, "
    "but I have never sounded more confident."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace. Fail loudly here rather than shipping an invalid line.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == LINE, "line must be a single line with no extra space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
