from pathlib import Path

from moka.config.models.GlobalConfig import GlobalConfig
from moka.config.models.ProjectConfig import ProjectConfig
from moka.runtime.MokaAplication import MokaAplication


def main() -> None:
    globalConfig = GlobalConfig.load()
    MokaAplication.initialize(config=globalConfig)


def initProject(projectRoot: Path) -> MokaAplication:
    projectConfig = ProjectConfig.load(projectRoot)
    app = MokaAplication.getInstance()
    app.projectConfig = projectConfig
    return app
