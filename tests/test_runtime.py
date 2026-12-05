import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.config.models.GlobalConfig import GlobalConfig
from moka.config.models.ProjectConfig import ProjectConfig
from moka.runtime.MokaAplication import MokaAplication


class MokaAplicationSingletonTests(unittest.TestCase):
    def setUp(self) -> None:
        MokaAplication._instance = None

    def tearDown(self) -> None:
        MokaAplication._instance = None

    def test_initialize_returns_same_instance(self) -> None:
        first = MokaAplication.initialize(config=GlobalConfig())
        second = MokaAplication.initialize(config=GlobalConfig())
        self.assertIs(first, second)

    def test_get_instance_before_initialize_raises(self) -> None:
        with self.assertRaises(RuntimeError) as ctx:
            MokaAplication.getInstance()
        self.assertIn("initialize", str(ctx.exception))

    def test_get_instance_after_initialize(self) -> None:
        created = MokaAplication.initialize(config=GlobalConfig())
        self.assertIs(MokaAplication.getInstance(), created)

    def test_getters_expose_config(self) -> None:
        config = GlobalConfig()
        app = MokaAplication.initialize(config=config)
        self.assertIs(app.getConfig(), config)
        self.assertIsNone(app.getProject())


class MainCompositionRootTests(unittest.TestCase):
    def setUp(self) -> None:
        MokaAplication._instance = None

    def tearDown(self) -> None:
        MokaAplication._instance = None

    def test_main_initializes_singleton_with_global_config(self) -> None:
        from moka.Main import main

        main()
        app = MokaAplication.getInstance()
        self.assertIsInstance(app.getConfig(), GlobalConfig)

    def test_attach_project_config(self) -> None:
        MokaAplication.initialize(config=GlobalConfig())
        root = Path("/tmp/moka-example")
        app = MokaAplication.getInstance()
        app.projectConfig = ProjectConfig.load(root)
        projectConfig = app.projectConfig
        assert isinstance(projectConfig, ProjectConfig)
        self.assertEqual(projectConfig.projectRoot, root)
        self.assertIsNone(app.getProject())


if __name__ == "__main__":
    unittest.main()
