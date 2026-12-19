import os

TEXT = (
    "I didn't vanish; I defected to the puddles \u2014 no handle, no broken ribs, "
    "and nobody stuffing me into a wet bag when the fun's over."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
