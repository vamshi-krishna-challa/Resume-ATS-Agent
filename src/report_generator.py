"""Generate simple text reports."""

from pathlib import Path
from typing import Dict


def save_report(result: Dict[str, object], path: str = "sample_outputs/ats_report.txt") -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(str(result), encoding="utf-8")
