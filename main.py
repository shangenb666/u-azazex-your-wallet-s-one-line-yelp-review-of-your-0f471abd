"""Wallet Yelp-review entry (199-character cap).

Craft: star-rating format tax first, then wallet-only evidence with
exact times and prices (02:13 sneakers, a $14.99 app unopened since
March), ending on an already-happened third-party reaction -- the
bank's fraud text, already answered. 198 of 199 characters.
"""

import os

# One line, no variants: the wallet has already filed its review.

ENTRY = (
    "★★☆☆☆ He tapped me for $86 sneakers at 02:13, renewed the $14.99 "
    "meditation app he last opened in March, and by 09:40 the bank had "
    "texted 'unusual activity?' — I answered for both of us: yes, again."
)


def main() -> None:
    # Print for local runs; the grader reads /output/entry.txt.
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
