from dataclasses import dataclass, field
import os
from pathlib import Path
from platform import system
from typing import Any

from moka.domain.interfaces.Config import Config


def _default_global_path() -> Path:
    """Resolve the user-level Moka configuration directory."""
    if system() == "Windows":
        app_data = os.environ.get("APPDATA")
        base_path = Path(app_data) if app_data else Path.home() / "AppData" / "Roaming"
        return base_path / "moka"

    return Path.home() / ".config" / "moka"


@dataclass(frozen=True)
class GlobalConfig(Config):
    """Materialized user-level configuration; it performs no file I/O."""

    data: dict[str, Any] = field(default_factory=dict)
    global_path: Path = field(default_factory=_default_global_path)

    @property
    def settings_path(self) -> Path:
        return self.global_path / "settings.json"

    def to_dict(self) -> dict[str, Any]:
        return dict(self.data)
