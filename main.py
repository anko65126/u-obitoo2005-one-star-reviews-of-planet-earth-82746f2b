#!/usr/bin/env python3
"""Write one one-star review of Planet Earth to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is inside the contest's 1-159
character gate. It reads as a real one-star review, names concrete
complaints a tenant would actually file, stays flat and factual, and
the last clause is where the joke turns: after 34 years of unanswered
complaints, the reviewer simply will not renew.
"""

import os

# A 34-year tenant files the obvious complaints: the heating is stuck
# on, the landlord never answers, and the neighbours upstairs keep
# dropping rocks on the roof.
ENTRY = (
    "One star. Tenant for 34 years. The heating is stuck on, "
    "the landlord never answers, and the upstairs neighbours keep "
    "dropping rocks. Would not renew the lease."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 159


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-159")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
