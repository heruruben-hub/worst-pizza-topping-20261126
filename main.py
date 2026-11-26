"""Write one funny line pitching a terrible pizza topping to /output/entry.txt."""

import os

ENTRY_LINE = (
    "Try our new pizza topped with cold baked beans straight from the tin — "
    "soggy, sweet, and the only topping that slides off the slice before you do."
)


def _write_and_verify(line: str, path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"


def main() -> None:
    _write_and_verify(ENTRY_LINE)


if __name__ == "__main__":
    main()
