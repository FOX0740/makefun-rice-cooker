"""make.fun entry: What Your Rice Cooker Has Been Waiting to Say.

Writes the one line a rice cooker finally says after years on the
counter, to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Deterministic, Python standard library only.
"""

import os

LINE = (
    "Seven years on this counter, and tonight I say it: you have never "
    "once cleaned me \u2014 and the crust on my bottom knows all your "
    "secrets."
)

MAX_CHARS = 140


def main():
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} characters (max {MAX_CHARS})"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()
