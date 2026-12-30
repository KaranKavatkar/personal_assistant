# def decide_action(command):
#     if "add task" in command or "add todo" in command:
#         return "add_task"
#     elif "show tasks" in command or "list tasks" in command:
#         return "show_tasks"
#     elif "remove task" in command or "delete task" in command:
#         return "remove_task"
#     elif "exit" in command or "quit" in command:
#         return "exit"
#     else:
#         return "unknown"


import json
from pathlib import Path

# Always points to personal_assistant/data/tasks.json,
# no matter which folder you run the program from
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


class TodoList:
    def __init__(self, file_path=DATA_FILE):
        self.file_path = file_path
        self.tasks = self._load()      # read saved tasks at startup

    def _load(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []                  # first run: nothing saved yet
        except json.JSONDecodeError:
            backup = self.file_path.with_suffix(".bak")
            self.file_path.replace(backup)   # keep the damaged file safe
            print(f"tasks.json was damaged, moved it to {backup.name}")
            return []

    def _save(self):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, task):
        if not task:
            return "What task should I add?"
        self.tasks.append(task)
        self._save()
        return f"Added: '{task}'. You have {len(self.tasks)} task(s)."

    def show_tasks(self):
        if not self.tasks:
            return "Your task list is empty."
        tasks = "\n".join(f"{i+1}. {t}" for i, t in enumerate(self.tasks))
        return f"Your tasks:\n{tasks}"

    def remove_task(self, text):
        if text.isdigit():
            index = int(text) - 1
            if 0 <= index < len(self.tasks):
                removed = self.tasks.pop(index)
                self._save()
                return f"Removed: '{removed}'"
        return "Tell me the task number to remove, e.g. 'remove task 1'."