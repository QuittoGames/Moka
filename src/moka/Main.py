from moka.config.models.GlobalConfig import GlobalConfig
from moka.runtime.MokaAplication import MokaAplication


def main() -> None:
    globalConfig = GlobalConfig.load()
    MokaAplication.initialize(config=globalConfig)


if __name__ == "__main__":
    main()
