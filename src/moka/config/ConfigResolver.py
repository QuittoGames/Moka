from collections.abc import Mapping
from typing import Any

from moka.config.models.ResolvedConfig import ResolvedConfig
from moka.domain.interfaces.Config import Config


def resolve(
    defaults: Mapping[str, Any],
    global_config: Config,
    project_data: Mapping[str, Any] | None = None,
    cli_overrides: Mapping[str, Any] | None = None,
) -> ResolvedConfig:
    """Resolve configuration using defaults < global < project < CLI."""
    values: dict[str, Any] = dict(defaults)
    values.update(global_config.to_dict())
    values.update(project_data or {})
    values.update(cli_overrides or {})
    return ResolvedConfig(data=values)
