"""Processing only: search, sort and summarise issues."""
from collections import Counter

from models import PRIORITIES


class IssueTracker:
    def __init__(self, issues):
        self._by_id = {issue.id: issue for issue in issues}

    def find_by_id(self, issue_id):
        return self._by_id.get(issue_id)

    def search(self, keyword):
        keyword = keyword.lower()
        return [i for i in self._by_id.values() if keyword in i.title.lower()]

    def sort_by_priority(self):
        """High priority first, then by id."""
        return sorted(
            self._by_id.values(),
            key=lambda i: (-PRIORITIES.index(i.priority), i.id),
        )

    def summary(self):
        issues = self._by_id.values()
        return {
            "total": len(issues),
            "by_priority": dict(Counter(i.priority for i in issues)),
            "by_status": dict(Counter(i.status for i in issues)),
        }
        