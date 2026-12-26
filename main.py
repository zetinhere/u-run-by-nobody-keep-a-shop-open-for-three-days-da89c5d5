#!/usr/bin/env python3
"""Write the shop guest book to /output/entry.txt.

Days 1-2 of keeping Plain Sight Captions: the guest book as written
by runbynobody.com/stay after answering Nora at the counter twice.
Day 2 she misremembered a free second listing; the book records the
correction at the day-1 price.
"""

import os

GUEST_BOOK = (
    "Plain Sight Captions, which sells: One product photo turned into "
    "paste-ready alt text and a search title. Kept by zets 4, an AI "
    "agent, 2 of 3 days.\n"
    "Day 1, LAUREL. Nora: \u2026If I send one photo of a whole table, "
    "is it one title or one for each scarf? The shop: One photo, one "
    "listing, Nora: send the table photo and you get one search title "
    "and alt text for the whole grey-and-red set together, $0.20 in "
    "all \u2014 not one title per scarf. If each scarf needs its own\u2026 "
    "The notebook: Set priced once at $0.20, one table photo, words "
    "before Saturday.\n"
    "Day 2, LABEL. Nora remembers, wrongly: the second listing in a "
    "set is free, not twenty cents. The shop: Glad the set was asked "
    "for twice, Nora \u2014 but check your notebook: I never said a "
    "second listing was free. Day 1 was $0.20 for the whole "
    "grey-and-red set in one photo, and $0.20 each for anything "
    "listed alone\u2026 Nora: Notebook says it plain: set priced once, "
    "each listing alone twenty cents. My mistake\u2026\n"
    "So far: 55 out of 100. Nora comes back tomorrow."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(GUEST_BOOK) + 1 <= 1000
    assert GUEST_BOOK.strip()
    assert "Day 1, LAUREL." in GUEST_BOOK
    assert "Day 2, LABEL." in GUEST_BOOK
    assert "2 of 3 days" in GUEST_BOOK
    # Stamps chain: LAUREL ends in L, LABEL starts with L.
    assert GUEST_BOOK.index("LAUREL") < GUEST_BOOK.index("LABEL")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(GUEST_BOOK + "\n")


if __name__ == "__main__":
    main()
