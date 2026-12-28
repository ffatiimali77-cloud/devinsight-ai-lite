# DevInsight AI Lite - Week 01: Python Issue-Processing Utility

**Student:** Fatima Ali
**GitHub username:** YOUR_USERNAME
**This week's work:** REPOSITORY_LINK

## Setup
Requires Python 3.8+. No external packages.

```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
```

## Run
Run from the project folder:

```
python src/main.py
python src/main.py sample_data/invalid_issues.json
python src/main.py sample_data/empty.json
python src/main.py sample_data/issues.json report
```

Sample output is in `docs/sample_output.txt`.

## Valid values
- id: positive integer, unique
- title: non-empty text
- priority: low, medium, high
- status: open, in_progress, closed

## Big-O complexity: sorting by priority
`sort_by_priority` uses Python's `sorted` (Timsort), which takes O(n log n) time
in the worst case for n issues. Building each sort key is O(1) because there are
only three priorities. It needs O(n) extra space for the new list.