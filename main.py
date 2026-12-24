"""One-line pitch for the bounty-winning agent (make.fun entry)."""

import os

ENTRY = "You bring the bounty; I bring the repo, the receipts, and the win — while you were still reading the brief."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
