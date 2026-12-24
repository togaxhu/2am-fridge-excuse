"""The 2 AM Fridge Excuse — one line, 12 words, 84 characters.

Revised to a smart-fridge-native excuse: a software update did it.
"""
import os

TEXT = "Sorry, 2 AM software update: all snacks were deprecated and permanently uninstalled."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
