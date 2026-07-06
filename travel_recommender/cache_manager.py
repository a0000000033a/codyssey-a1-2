import json
from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent / "results"


def get_cache(date: str) -> dict | None:
    """Load cached result JSON if it exists for the given date."""
    cache_path = RESULTS_DIR / f"{date}_data.json"
    if cache_path.exists():
        with cache_path.open("r", encoding="utf-8") as f:
            return json.load(f)
    return None


def save_cache(date: str, data: dict) -> None:
    """Save the result JSON for a date into the results folder."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = RESULTS_DIR / f"{date}_data.json"
    with cache_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_report(date: str, report: str) -> None:
    """Save the Markdown travel report for a date."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    report_path = RESULTS_DIR / f"{date}_report.md"
    with report_path.open("w", encoding="utf-8") as f:
        f.write(report)
