import os
from pathlib import Path

SENTENCE = "You wear a tuxedo every day and own no jewelry \u2014 this cube is the ice that sparkles, and it's priced for a penguin who appreciates the finer floe."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / "entry.txt"
target.write_text(SENTENCE + "\n", encoding="utf-8")
# Fail loudly instead of silently leaving a truncated entry: the grader
# copies this file verbatim, so read it back and prove it matches.
assert target.read_text(encoding="utf-8") == SENTENCE + "\n"
