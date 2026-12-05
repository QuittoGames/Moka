from dataclasses import dataclass
from typing import ClassVar

from moka.config.models.GlobalConfig import GlobalConfig
from moka.domain.models.Project import Project


@dataclass
class MokaAplication:
    config: GlobalConfig
    project: Project | None = None

    _instance: ClassVar["MokaAplication | None"] = None

    @classmethod
    def initialize(
        cls, config: GlobalConfig, project: Project | None = None
    ) -> "MokaAplication":
        if cls._instance is None:
            cls._instance = cls(config=config, project=project)
        return cls._instance

    @classmethod
    def getInstance(cls) -> "MokaAplication":
        if cls._instance is None:
            raise RuntimeError(
                "MokaAplication ainda não foi inicializada. Chame initialize() primeiro."
            )
        return cls._instance

    def getConfig(self) -> GlobalConfig:
        return self.config

    def getProject(self) -> Project | None:
        return self.project
