from dataclasses import dataclass
from uuid import UUID

from moka.domain.models.Task import Task

@dataclass
class TaskService:

    @staticmethod
    def crateTask(task: Task, projectId: UUID) -> None: ...

    @staticmethod
    def removeTask(task: Task, projectId: UUID) -> None: ...

    @staticmethod
    def listTasks(projectId:UUID) -> None: ...
