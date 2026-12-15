"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single short excuse to /output/entry.txt, per the kit rules:
UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

LINE = (
    "Sorry I'm late: I got stuck behind a goldfish's funeral procession "
    "— tiny coffin, forty cars, and nobody dared pass."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"

    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
