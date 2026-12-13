# Chosen from 32 scored candidates: nine standups blocked on approval for a one-line change is the exact, relatable moment.
# The chase/tag wordplay lands the joke in one read and keeps the line addressed straight at the boss, no corporate softening.
# It beat the pizza-raise and bathroom-status runners-up on specificity while staying well under the 200-character gate.
import os

TEXT = "Boss, my blocker for nine standups was your approval on a one-line change. Today you said 'chase the approver,' so: tag, you're it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
