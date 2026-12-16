#!/usr/bin/env python3
"""Write a one-line funny 2030 prediction to /output/entry.txt.

Uses only the Python standard library. The output path defaults to
/output/entry.txt and can be overridden with the ENTRY_OUTPUT_PATH
environment variable for local testing.
"""

import os
from pathlib import Path

LINE = (
    "In 2030, our family group-chat AI summarizes 412 messages: "
    "'Mom: wear a jacket. Dad: 9 identical duck photos. "
    "Dinner Sunday — soup's on, don't be late again.'"
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
