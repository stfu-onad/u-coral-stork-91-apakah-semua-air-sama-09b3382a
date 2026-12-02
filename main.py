#!/usr/bin/env python3
"""Apakah Semua Air Sama?

Writes a one-line answer in Indonesian to /output/entry.txt: is all
water the same, and why? The answer is sharp rather than a familiar
water joke -- the same water is drunk by king and labourer alike, yet
one is sold for Rp20.000 a bottle while the other queues at the well.
Verified locally: 111 characters, inside the 1-140 gate.
"""

import os

ANSWER = (
    "Tidak: air yang sama diminum raja dan kuli, tapi yang satu dijual "
    "Rp20.000 per botol, yang satu antre di sumur."
)


def main() -> None:
    text = ANSWER.strip()
    assert 1 <= len(text) <= 140, f"answer length {len(text)} out of range"
    assert "\n" not in text, "answer must be a single line"
    assert text == text.strip(), "answer must not start or end with whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the answer: no trailing newline, so the file holds
    # one line of 1-140 characters and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
