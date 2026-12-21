from dataclasses import asdict, dataclass
import json
from logging import config
from multiprocessing import Value
import os
from pathlib import Path
from signal import raise_signal
from uuid import UUID

from moka.core.runtime.MokaAplication import GlobalConfig
from moka.domain.models.Task import Task
from moka.services.config.ConfigService import RegisteryService


@dataclass
class TaskService:

    @staticmethod
    def crateTask(task: Task, projectId: UUID , config: GlobalConfig) -> None:
        path = config.settings_path / "tasks.json"

        tasksFile = RegisteryService.readJson(path=path)

        if tasksFile is None:
            tasksFile = {}

        if not isinstance(tasksFile, dict):
            raise RuntimeError("Invalid tasks registry structure")

        projectTasks = tasksFile.setdefault(str(projectId), [])

        if not isinstance(projectTasks, list):
            raise RuntimeError("Invalid project tasks structure")

        projectTasks.append(asdict(task))

        RegisteryService.write(
            path,
            json.dumps(
                tasksFile,
                ensure_ascii=False,
                indent=4,
                default=str
            )
        )

    @staticmethod
    def removeTask(task: Task, projectId: UUID) -> None: ...

    @staticmethod
    def listTasks(projectId:UUID) -> None: ...
