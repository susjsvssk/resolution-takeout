"""Write one funny line about a New Year's resolution already broken.

The line is fixed: the same text is printed and written to
/output/entry.txt on every run, with no network, randomness or clock.
"""

import os

LINE = "I swore I'd stop ordering takeout. My delivery driver now texts me 'the usual?' before I even open the app — we've become that couple."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
