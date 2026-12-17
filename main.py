"""Explain your job to grandma: one sentence, at most 25 words."""
import os

ENTRY = (
    "Grandma, I'm a data annotator: I teach computers manners by labelling "
    "thousands of sentences, like correcting homework for a toddler who never sleeps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
