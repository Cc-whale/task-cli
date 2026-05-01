import json
from task import Task

class Storage:
    def __init__(self, data_file='tasks.json'):
        self.data_file = data_file
        self._tasks = {}
        self._load()

    def _load(self):
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        tasks = {}
        for item in data:
            task = Task.from_dict(item)
            tasks[task.id] = task
        self._tasks = tasks

    def _save(self):
        data = [task.to_dict() for task in self._tasks.values()]
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)

    def _next_id(self):
        if not self._tasks:
            return 1
        return max(self._tasks.keys()) + 1

    def add(self, task):
        task.id = self._next_id()
        self._tasks[task.id] = task
        self._save()
        return task

    def get(self, task_id):
        return self._tasks.get(task_id)

    def get_all(self):
        return list(self._tasks.values())

    def update(self, task):
        if task.id not in self._tasks:
            raise ValueError(f"Task with id {task.id} not found")
        self._tasks[task.id] = task
        self._save()
        return task

    def delete(self, task_id):
        if task_id not in self._tasks:
            raise ValueError(f"Task with id {task_id} not found")
        del self._tasks[task_id]
        self._save()
