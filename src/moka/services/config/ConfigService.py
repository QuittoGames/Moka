import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from moka.config.ConfigResolver import resolve
from moka.config.models.GlobalConfig import GlobalConfig
from moka.config.models.ResolvedConfig import ResolvedConfig
from moka.domain.models.Project import Project
from moka.infra.persistence.RegisteryService import RegisteryService


class ConfigService:
    """Load and persist configuration sources, then compose effective values.

    Global settings are represented by GlobalConfig. Project-local overrides are
    intentionally read from Project.config_path as plain data; there is no
    ProjectConfig model and the Project entity itself performs no file I/O.
    """

    @staticmethod
    def load_global() -> GlobalConfig:
        config = GlobalConfig()
        data = ConfigService._read_object(config.settings_path, "global")
        return GlobalConfig(data=data, global_path=config.global_path)

    @staticmethod
    def load_project(project: Project) -> dict[str, Any]:
        """Read optional project-local overrides from the project's .moka folder."""
        return ConfigService._read_object(project.config_path, "project")

    @staticmethod
    def resolve(
        defaults: Mapping[str, Any],
        global_config: GlobalConfig,
        project: Project | None = None,
        cli_overrides: Mapping[str, Any] | None = None,
    ) -> ResolvedConfig:
        project_data = ConfigService.load_project(project) if project is not None else {}
        return resolve(defaults, global_config, project_data, cli_overrides)

    @staticmethod
    def save_global(config: GlobalConfig) -> None:
        RegisteryService.write(
            config.settings_path,
            json.dumps(config.to_dict(), ensure_ascii=False, indent=2),
        )

    @staticmethod
    def save_project(project: Project, values: Mapping[str, Any]) -> None:
        RegisteryService.write(
            project.config_path,
            json.dumps(dict(values), ensure_ascii=False, indent=2),
        )

    @staticmethod
    def _read_object(path: Path, scope: str) -> dict[str, Any]:
        content = RegisteryService.read(path)
        if content is None:
            return {}

        try:
            data = json.loads(content)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid JSON in {scope} configuration file: {path}") from error

        if not isinstance(data, dict):
            raise ValueError(f"{scope.capitalize()} configuration must be a JSON object: {path}")

        return data
