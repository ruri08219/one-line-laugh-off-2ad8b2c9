"""One-line entry for make.fun "The One-Line Laugh-Off".

Writes the chosen line to /output/entry.txt. Gate: UTF-8 text, 1-200
characters, single line, non-blank. Stdlib only.
"""

import hashlib
import os
import stat

LINE = "The librarian shushed me for laughing, so I whispered, 'Sorry \u2014 the book did it first,' and she fined me for snitching."
OUT = "/output/entry.txt"


def main():
    if not (1 <= len(LINE) <= 200):
        raise SystemExit("gate: line must be 1-200 chars, got %d" % len(LINE))
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("gate: line must be a single non-blank line")
    data = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, OUT)
    mode = stat.S_IMODE(os.stat(OUT).st_mode)
    if mode != 0o644:
        raise SystemExit("gate: entry.txt mode is %o, expected 0644" % mode)
    with open(OUT, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("gate: written bytes do not match the chosen line")
    # Gate says UTF-8 text: prove the written bytes decode cleanly.
    written.decode("utf-8")
    print("sha256:", hashlib.sha256(written).hexdigest())
    print("chars:", len(LINE))


if __name__ == "__main__":
    main()
