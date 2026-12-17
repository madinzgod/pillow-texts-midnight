import os

LINE = "You threw the decorative pillows on the floor again. Down there, they're starting to unionize."

assert 1 <= len(LINE) <= 140
assert LINE.endswith(".")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
