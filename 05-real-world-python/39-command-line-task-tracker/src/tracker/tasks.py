"""Tasks, priorities and the JSON file they are kept in."""
import json
import logging
import os
from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from pathlib import Path

log = logging.getLogger("tracker.tasks")      # a child of "tracker", so it shares that logger's settings


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    @property
    def rank(self):
        """0 for the most urgent, so sorting by rank puts HIGH first."""
        return ["high", "medium", "low"].index(self.value)


class StoreError(Exception):
    """The tasks file cannot be read."""


class TaskNotFound(Exception):
    pass


@dataclass
class Task:
    id: int
    title: str
    priority: Priority
    created: date
    due: date | None = None
    tags: list = field(default_factory=list)
    done: bool = False

    def is_overdue(self, today):
        return not self.done and self.due is not None and self.due < today

    def to_dict(self):
        return {"id": self.id, "title": self.title, "priority": self.priority.value,
                "created": self.created.isoformat(), "due": self.due.isoformat() if self.due else None,
                "tags": list(self.tags), "done": self.done}

    @classmethod
    def from_dict(cls, data):
        due = data["due"]
        return cls(int(data["id"]), str(data["title"]), Priority(data["priority"]),
                   date.fromisoformat(data["created"]), date.fromisoformat(due) if due else None,
                   list(data["tags"]), bool(data["done"]))


class TaskStore:
    def __init__(self, path):
        self.path = Path(path)
        self.tasks = []
        self.next_id = 1                        # ids are never reused, even after a task is removed
        self._load()

    def _load(self):
        if not self.path.exists():
            log.debug("no tasks file yet, starting with an empty list")
            return
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            self.tasks = [Task.from_dict(item) for item in data["tasks"]]
            self.next_id = int(data["next_id"])
        except (OSError, ValueError, KeyError, TypeError):
            raise StoreError("the tasks file is damaged or unreadable") from None
        log.debug("loaded %d task(s)", len(self.tasks))

    def save(self):
        """Write to a temporary file first, then swap it in, so a crash never leaves half a file."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        text = json.dumps({"next_id": self.next_id, "tasks": [t.to_dict() for t in self.tasks]}, indent=2) + "\n"
        temporary = self.path.with_name(self.path.name + ".tmp")
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, self.path)
        log.info("saved %d task(s)", len(self.tasks))

    def add(self, title, priority, due, tags, today):
        clean_tags = list(dict.fromkeys(t.strip().lower() for t in tags if t.strip()))
        task = Task(self.next_id, title, priority, today, due, clean_tags)
        self.next_id += 1
        self.tasks.append(task)
        self.save()
        log.info("added task %d", task.id)
        return task

    def get(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise TaskNotFound(f"no task with id {task_id}")

    def mark_done(self, task_id):
        """Returns False if the task was already done."""
        task = self.get(task_id)
        if task.done:
            return False
        task.done = True
        self.save()
        log.info("task %d marked done", task_id)
        return True

    def remove(self, task_id):
        task = self.get(task_id)
        self.tasks.remove(task)
        self.save()
        log.info("task %d removed", task_id)
        return task

    def select(self, status="open", tag=None, priority=None, overdue=False, sort="id", today=None):
        chosen = [t for t in self.tasks
                  if (status == "all" or (status == "done") == t.done)
                  and (tag is None or tag.lower() in t.tags)
                  and (priority is None or t.priority.value == priority)
                  and (not overdue or t.is_overdue(today))]
        if sort == "due":
            chosen.sort(key=lambda t: (t.due is None, t.due or date.max, t.id))   # no due date goes last
        elif sort == "priority":
            chosen.sort(key=lambda t: (t.priority.rank, t.id))
        else:
            chosen.sort(key=lambda t: t.id)
        return chosen
