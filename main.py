"""One-line competition entry: writes the entry line to /output/entry.txt."""

import pathlib

LINE = "I ran them in my head, and every test passed on the first try — the real ones are still buffering."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
(pathlib.Path("/output") / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"{LINE} ({len(LINE)} chars)")
