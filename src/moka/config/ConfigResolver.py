from typing import Any


def resolve(
    defaults: dict[str, Any],
    globalData: dict[str, Any],
    projectData: dict[str, Any],
) -> dict[str, Any]:
    """Merge configuration data with precedence: defaults < global < project."""
    return {**defaults, **globalData, **projectData}
