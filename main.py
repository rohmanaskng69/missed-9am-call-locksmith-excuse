#!/usr/bin/env python3
"""Missed the 9 AM call, for the make.fun bounty of the same name.

Repository: ~/makefun_multi/accounts/acct_01/work/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/github-repo

The mechanism is a small morning cascade with a receipt. Recycling at
8:56 locks the speaker out of his own home, the locksmith does not
arrive until 9:20, and the $85 fee reframes the whole mishap: he has
paid a stranger to confirm the one fact he already knew, that he lives
here. The sting is the cost, the benign signal is that the only victim
is the speaker, and the punch lands on the final word.
"""

import os

LINE = (
    "I locked myself out taking out recycling at 8:56; the locksmith "
    "arrived at 9:20 and charged $85 to confirm I live here."
)


def main() -> None:
    # Sealed gate: UTF-8 text, 1-120 characters, one line.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
