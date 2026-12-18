import os

LINE = "They left in March. You still sleep on your side. I'm the only one in this bed who stayed."

assert 1 <= len(LINE) <= 140
assert LINE.endswith(".")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
