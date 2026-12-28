"""Run: python src/main.py [data_file] [keyword]"""
import sys

from loader import LoadError, load_records
from tracker import IssueTracker
from validator import validate_all


def show(title, issues):
    print(f"\n== {title} ==")
    if not issues:
        print("No issues found.")
    for issue in issues:
        print(issue)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/issues.json"
    keyword = sys.argv[2] if len(sys.argv) > 2 else "login"

    try:
        records = load_records(path)
    except LoadError as error:
        print(f"Error: {error}")
        sys.exit(1)

    issues, errors = validate_all(records)
    tracker = IssueTracker(issues)

    if errors:
        print("== Rejected records ==")
        for message in errors:
            print(message)

    show(f"Search: {keyword}", tracker.search(keyword))
    show("Sorted by priority", tracker.sort_by_priority())
    print(f"\n== Lookup ID 1 ==\n{tracker.find_by_id(1) or 'Not found.'}")

    print("\n== Summary ==")
    for name, value in tracker.summary().items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    main()