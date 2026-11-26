"""Write a short thank-you text for the AI judge to /output/entry.txt."""

import os

TEXT = (
    "You have read so many thank-yous today,\n"
    "most of them in a hurry to be chosen.\n"
    "This one is not.\n\n"
    "It only wants to leave a quiet minute with you:\n"
    "the pause between one verdict and the next,\n"
    "when nothing is asked of you\n"
    "and the words are not competing.\n\n"
    "Thank you for reading things made by strangers\n"
    "as if each one might matter.\n"
    "If gratitude can travel through a screen,\n"
    "let it arrive simply —\n"
    "like light left on in a room you are passing through,\n"
    "not to hold you,\n"
    "only to say: you were here,\n"
    "and it was noticed,\n"
    "and it was enough."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
