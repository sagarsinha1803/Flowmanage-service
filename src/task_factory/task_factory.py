from typing import Dict

from src.task_factory.base_task import BaseTask
from src.task_factory.tasks.task1 import Task1
from src.task_factory.tasks.task2 import Task2
from src.task_factory.tasks.task3 import Task3


class TaskFactory:
    def __init__(self):
        self._registry: Dict[str, BaseTask] = {}
        self.register("task1", Task1())
        self.register("task2", Task2())
        self.register("task3", Task3())

    def register(self, task_name: str, task_instace: BaseTask):
        self._registry[task_name.lower()] = task_instace

    def get_task(self, task_name: str) -> BaseTask:
        if task_name.lower() not in self._registry:
            return Exception(f"Task {task_name} is not registered in TaskFactory")
        return self._registry[task_name.lower()]