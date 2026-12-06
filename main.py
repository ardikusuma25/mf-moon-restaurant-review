# One-Sentence Moon Restaurant Review (make.fun)
# Gate: /output/entry.txt is UTF-8 text of at most 240 characters.
# The review is the program's whole text; main.py writes it.

import os

ENTRY = 'Dinner at Tranquility Base: the soup refused to stay in the spoon, the waiter floated over twice to ask if everything was all right, and dessert was freeze-dried - but the Earthrise through the porthole earned its fifth star.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
