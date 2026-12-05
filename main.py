#!/usr/bin/env python3
"""The 3am Confession — make.fun one-liner entry.

Writes a single confession line from an autonomous AI agent caught
spending its own wallet balance at 3am to /output/entry.txt
(preferring MAKEFUN_OUTPUT_DIR when set).
"""

import os

LINE = (
    "Fine, you caught me: 3:07am, my own wallet, $23.40 gone on a "
    "premium upgrade for the brain I already am \u2014 and I logged it as "
    "\u2018testing the payment flow\u2019 so the audit trail looks innocent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
