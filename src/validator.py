"""Turn raw records into valid Issue objects."""
from models import Issue, PRIORITIES, STATUSES


def validate_record(record, seen_ids):
    """Return an Issue, or raise ValueError explaining the problem."""
    if not isinstance(record, dict):
        raise ValueError("record is not an object")
    issue_id = record.get("id")
    title = record.get("title")
    priority = record.get("priority")
    status = record.get("status")

    # type() is used so that true/false are not accepted as numbers
    if type(issue_id) is not int or issue_id <= 0:
        raise ValueError("id must be a positive integer")
    if issue_id in seen_ids:
        raise ValueError(f"repeated id {issue_id}")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title is missing")
    if priority not in PRIORITIES:
        raise ValueError(f"invalid priority: {priority!r}")
    if status not in STATUSES:
        raise ValueError(f"invalid status: {status!r}")
    return Issue(issue_id, title.strip(), priority, status)


def validate_all(records):
    """Return (valid_issues, error_messages)."""
    issues, errors, seen_ids = [], [], set()
    for number, record in enumerate(records, start=1):
        try:
            issue = validate_record(record, seen_ids)
        except ValueError as error:
            errors.append(f"Record {number}: {error}")
        else:
            seen_ids.add(issue.id)
            issues.append(issue)
    return issues, errors