"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I barked at the mailman for six years so the sandwich thief could stroll right past me. We are not the same, and today the truth is out."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
