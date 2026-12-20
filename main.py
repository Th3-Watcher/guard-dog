"""World's worst guard dog: the snack heist, told in one line. make.fun entry."""
import os
from pathlib import Path

# One comedy line: the guard dog finally confesses the pecking order.
LINE = (
    "I barked at the mailman for six years while the real sandwich thief"
    " strolled past unescorted, tail high, snacks secured. We are not the"
    " same, and today the truth is out."
)

target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE, encoding="utf-8")
