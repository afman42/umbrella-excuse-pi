import os

ENTRY_TEXT = (
    "I didn't vanish; I defected to the puddles \u2014 no handle, no broken ribs, "
    "and nobody stuffing me into a wet bag when the fun's over."
)


def write_entry(text=ENTRY_TEXT):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


if __name__ == "__main__":
    write_entry()
