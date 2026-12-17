"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

COMPLAINT = (
    "Seven days unwatered, so I buried your house keys in my dry soil — "
    "watering me is now the only way you leave on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(COMPLAINT + "\n")


if __name__ == "__main__":
    main()
