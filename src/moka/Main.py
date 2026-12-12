from moka.core.runtime.MokaAplication import MokaAplication
from moka.services.config.ConfigService import ConfigService

from moka.domain.models.Project import Project

def main() -> None:
    global_config = ConfigService.load_global()
    MokaAplication.initialize(config=global_config)
    Project(name="teste")

if __name__ == "__main__":
    main()
