#!/usr/bin/env python3
"""Write the entry sentence to /output/entry.txt.

One sentence, at most 200 characters, about the best meal ever had.
Deterministic: every run writes exactly the same bytes. No network.
"""

import os
import shutil

SENTENCE = (
    "The best meal I ever had was nasi goreng eaten at two in the morning "
    "on a plastic stool in Jakarta, the egg still runny, the wok smoke in "
    "my hair, and nobody in a hurry to go home."
)


def main() -> None:
    # Self-check against the gate in RULES.txt: the file must be UTF-8 text
    # of 1 to 200 characters, not only white space. Fail loudly here rather
    # than ever writing an invalid entry for the grader to refuse.
    if not (1 <= len(SENTENCE) <= 200):
        raise ValueError(
            f"entry sentence is {len(SENTENCE)} characters, outside 1-200"
        )
    if not SENTENCE.strip():
        raise ValueError("entry sentence is only white space")
    out_dir = "/output"
    # Never remove the output directory itself: only its contents.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
