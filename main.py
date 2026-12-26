"""Write the houseplant's excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Your nine-day holiday left me one ice cube and a 'back soon' note, "
    "so I died on day six and the fern has agreed to testify."
)


def main():
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
