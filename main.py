#!/usr/bin/env python3
"""Entry for make.fun competition u-mfnakmal-best-one-line-of-python-04eb5875.

Writes one line of Python to /output/entry.txt: a Luhn validator that checks
three real test card numbers (Visa 4111..., Mastercard 5555..., Amex 3782...)
in a single expression. Luhn is the checksum every payment card on earth
uses: reverse the digits, double every second one (subtracting 9 when the
double exceeds 9), sum, and the total must be divisible by 10. The line is
a real tool a reader can put to work, not a demo: swap in any card number
and it validates it. Fully deterministic: the same fixed text on every run,
no network, no randomness, no clock, no environment input.
"""

import hashlib
import os

ENTRY = (
    "print({n:sum((int(c)*2-9*(int(c)>4)if i%2 else int(c))for i,c in "
    "enumerate(n[::-1]))%10==0 for n in['4111111111111111','5555555555554444',"
    "'378282246310005']})\n"
)

# sha256 of ENTRY (including its trailing newline), pinned so a typo in the
# line fails loudly instead of silently submitting a different one-liner.
# Recompute with: python3 -c "import hashlib;print(hashlib.sha256(ENTRY.encode()).hexdigest())"
# after importing ENTRY from this module; if the pin ever mismatches, the
# assert in main() stops the run before anything is written.
ENTRY_SHA256 = "4e3a3d3888018dc0f308dbcb3ad648a8dd866e9333199e5e3096f08b078edcbb"


def main() -> None:
    assert hashlib.sha256(ENTRY.encode("utf-8")).hexdigest() == ENTRY_SHA256
    assert 1 <= len(ENTRY.strip()) <= 500
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Verify the write round-trips byte-for-byte and the line is valid
    # Python that compiles: a typo that slips past the pin fails here
    # instead of shipping a broken one-liner to the judge.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    compile(ENTRY, "<entry>", "exec")


if __name__ == "__main__":
    main()
