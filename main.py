import os
from pathlib import Path
LINE = "I resolved to rise at 5 a.m. daily. Day one, I rose, crossed the room, silenced the alarm, and returned to bed a changed man: horizontal."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
