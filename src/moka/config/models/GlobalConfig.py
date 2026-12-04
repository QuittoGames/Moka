import json
from dataclasses import dataclass
from pathlib import Path
from platform import platform

from moka.domain.enums.ConfigScope import ConfigScope
from moka.domain.interfaces.Config import Config
from moka.infra.persistence.RegisteryService import RegisteryService


@dataclass
class GlobalConfig(Config):
    clientPlatform: str = platform()
    globalPath: Path = (
        Path.home() / "AppData" / "Roaming" / "moka"
        if clientPlatform == "Windows"
        else Path.home() / ".config" / "moka"
    )

    @staticmethod
    def load() -> "GlobalConfig":
        file = GlobalConfig.globalPath / "settings.json"
        content = RegisteryService.read(file)
        if content is None:
            return GlobalConfig()

        try:
            data = json.loads(content)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON in global configuration file: {file}"
            ) from error

        if not isinstance(data, dict):
            raise ValueError(f"Global configuration must be a JSON object: {file}")

        return GlobalConfig()

    def write(self) -> None:
        file = self.globalPath / "settings.json"
        RegisteryService.write(file, json.dumps({}))

    @property
    def scope(self) -> ConfigScope:
        return ConfigScope.GLOBAL
