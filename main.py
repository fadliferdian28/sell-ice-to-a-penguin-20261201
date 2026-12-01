import os
from pathlib import Path

SENTENCE = "You wear a tuxedo every day and own no jewelry \u2014 this cube is the ice that sparkles, and it's priced for a penguin who appreciates the finer floe."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
