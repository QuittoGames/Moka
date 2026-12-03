from dataclasses import dataclass, field
from pathlib import Path
from platform import platform
from pydoc import cli
from tkinter.filedialog import askopenfile

from moka.core.domain.Interfaces.Config import Config

@dataclass
class GlobalConfig(Config):
    clientPlatform: str = platform()
    globalPath: Path = (
        Path.home() / "AppData" / "Roaming" / "Moka"
        if clientPlatform == "Windows"
        else Path.home() / ".config" / "Moka"
    )

    @staticmethod
    def load() -> "GlobalConfig":
        file = (GlobalConfig.globalPath / "setings.json")
        if not file.exists(): raise FileNotFoundError("Sentigs File Not Exits")

        return GlobalConfig()

    def save(self) -> None:
        pass
