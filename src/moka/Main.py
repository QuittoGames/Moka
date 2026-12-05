from moka.core.runtime.MokaAplication import MokaAplication
from moka.services.config.ConfigService import ConfigService


def main() -> None:
    global_config = ConfigService.load_global()
    MokaAplication.initialize(config=global_config)


if __name__ == "__main__":
    main()
