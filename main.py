"""Writes one apology line to /output/entry.txt (fallback: ./output)."""

import os

ENTRY = (
    "Sorry, I was so sure the checkout button was a wiring bug, "
    "I rewired every button. One now emails your boss "
    "'per my last email' at 3 a.m. Yours still does nothing."
)


def main() -> None:
    text = ENTRY.strip()
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(text)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
