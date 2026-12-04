import json
from dataclasses import dataclass
from pathlib import Path

from moka.domain.enums.ConfigScope import ConfigScope
from moka.domain.interfaces.Config import Config
from moka.infra.persistence.RegisteryService import RegisteryService


@dataclass
class ProjectConfig(Config):
    projectRoot: Path

    @property
    def configPath(self) -> Path:
        return self.projectRoot / ".moka" / "config.json"

    @staticmethod
    def load(projectRoot: Path) -> "ProjectConfig":
        config = ProjectConfig(projectRoot=projectRoot)
        content = RegisteryService.read(config.configPath)
        if content is None:
            return config

        try:
            data = json.loads(content)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON in project configuration file: {config.configPath}"
            ) from error

        if not isinstance(data, dict):
            raise ValueError(
                f"Project configuration must be a JSON object: {config.configPath}"
            )

        return config

    def write(self) -> None:
        RegisteryService.write(self.configPath, json.dumps({}))

    @property
    def scope(self) -> ConfigScope:
        return ConfigScope.PROJECT
