# DevInsight AI Lite - Week 01: Python Issue-Processing Utility

**Student:** Fatima Ali
**GitHub username:** ffatiimali77-cloud
**This week's work:** https://github.com/ffatiimali77-cloud/devinsight-ai-lite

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
## Week 02: Requirements and Design
- [Software Requirements Specification](docs/week02/SRS.md)
- [User stories, backlog and requirement mapping](docs/week02/backlog.md)
- [Use-case, ERD and architecture diagrams](docs/week02/diagrams.md)
- [Project board](https://github.com/users/ffatiimali77-cloud/projects/4)

Week 02 contains design documents only; there is nothing new to run.

## Week 03: Backend and Database
FastAPI + SQLAlchemy + SQLite backend. Python 3.10+.

```
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
Then open http://127.0.0.1:8000/docs

- [Backend source](backend/)
- [API documentation, setup and sample responses](docs/week03/api.md)

## Week 04: Full-Stack Web Application
```
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
Open http://127.0.0.1:8000 (Bootstrap loads from a CDN, so internet is needed for styling).

Pages: issue list with search and filters, create, details, edit, status change and delete.
Sign-in is not implemented yet, so run it locally only.

- [Templates](backend/templates/) and [script](backend/static/app.js)
- [Screenshots](docs/week04/screenshots/)
