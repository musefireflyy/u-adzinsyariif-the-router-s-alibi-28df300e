#!/usr/bin/env python3
"""The Router's Alibi — writes one funny line to /output/entry.txt.

The router speaks for itself: it dropped the connection on purpose,
as a favour, because somebody in the house said the call could have
been an email. It took that literally.
"""

import os

LINE = "I heard you say 'this call could have been an email,' so I dropped it and made it one. You're welcome."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
