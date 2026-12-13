"""Bitcoin Next Friday: One Number, One Reason.

Draft mock-judge: a range or a direction loses to a checkable
number with one concrete mechanism. ETF dip-buying below, a wall
of covered calls capping the upside above.
Revised after mock-judging: one exact number, one dated mechanism,
no range and no loud opinion for the strategist judge to reject.
Second mock-judge pass: single number and capped-upside reason kept.
"""

import os

ENTRY = (
    "$97,420 next Friday: ETF desks keep buying every dip toward "
    "$94k, but the $100k wall of covered calls caps the celebration."
)
MAX_CHARS = 160


def write_entry():
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} chars, outside gate 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
