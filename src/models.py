"""Issue record definition and allowed values."""
from dataclasses import dataclass

PRIORITIES = ("low", "medium", "high")
STATUSES = ("open", "in_progress", "closed")


@dataclass(frozen=True)
class Issue:
    id: int
    title: str
    priority: str
    status: str

    def __str__(self):
        return f"#{self.id:<4} {self.priority:<7} {self.status:<12} {self.title}"
    