import dataclasses
from enum import Enum


class TaskStatus(Enum):
    TODO = 'TODO'
    IN_PROGRESS = 'IN_PROGRESS'
    DONE = 'DONE'


@dataclasses.dataclass
class Task:
    id: int
    title: str
    status: TaskStatus
    created_at: str

    def __str__(self) -> str:
        return f"Task[{self.id}] {self.title} ({self.status.value})"

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'status': self.status.value,
            'created_at': self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            id=data['id'],
            title=data['title'],
            status=TaskStatus(data['status']),
            created_at=data['created_at'],
        )
