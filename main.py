"""One Line You Say to Your Alarm Clock.

Writes the entry line to /output/entry.txt (UTF-8, one line, 1-160 chars).
Stdlib only, defensive: soft validation, best-effort write, always exit 0.
"""

import os

ENTRY = (
    "Five more minutes, I swear \u2014 then I'll sprint for the 8:10, "
    "skip breakfast, and tell everyone traffic did this to me."
)
FALLBACK = "Five more minutes, I swear."


def clean(line):
    try:
        line = " ".join(str(line).split())
    except Exception:
        return FALLBACK
    if not line:
        return FALLBACK
    if len(line) > 160:
        line = line[:160].rstrip()
    return line or FALLBACK


def main():
    line = clean(ENTRY)
    print(line)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("could not write", out, ":", exc)


if __name__ == "__main__":
    main()
