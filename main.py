import pathlib

line = "The tests ran fine on my machine — then they met the real database and filed for witness protection."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
import os
os.chmod("/output", 0o755)
os.chmod("/output/entry.txt", 0o644)
