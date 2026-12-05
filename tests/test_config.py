import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.config.ConfigResolver import resolve
from moka.config.models.GlobalConfig import GlobalConfig
from moka.config.models.ResolvedConfig import ResolvedConfig
from moka.domain.interfaces.Config import Config
from moka.domain.models.Project import Project
from moka.infra.persistence.RegisteryService import RegisteryService
from moka.services.config.ConfigService import ConfigService


class ConfigInterfaceTests(unittest.TestCase):
    def test_config_is_abstract(self) -> None:
        with self.assertRaises(TypeError):
            Config()  # ty: ignore[abstract-class-instantiation]

    def test_global_config_implements_contract(self) -> None:
        config = GlobalConfig(data={"theme": "dark"})
        self.assertIsInstance(config, Config)
        self.assertEqual(config.to_dict(), {"theme": "dark"})


class GlobalConfigTests(unittest.TestCase):
    def test_default_global_path_is_platform_aware(self) -> None:
        with patch("moka.config.models.GlobalConfig.system", return_value="Windows"), patch.dict(
            "os.environ", {"APPDATA": "C:/Users/example/AppData/Roaming"}
        ):
            config = GlobalConfig()
        self.assertEqual(config.global_path, Path("C:/Users/example/AppData/Roaming/moka"))

    def test_missing_file_returns_empty_values(self) -> None:
        with patch.object(RegisteryService, "read", return_value=None):
            config = ConfigService.load_global()
        self.assertEqual(config.to_dict(), {})

    def test_valid_json_is_preserved(self) -> None:
        payload = '{"theme":"dark","telemetry":false}'
        with patch.object(RegisteryService, "read", return_value=payload):
            config = ConfigService.load_global()
        self.assertEqual(config.to_dict(), {"theme": "dark", "telemetry": False})

    def test_invalid_json_raises_explicit_error(self) -> None:
        with patch.object(RegisteryService, "read", return_value="{invalid"):
            with self.assertRaisesRegex(ValueError, "Invalid JSON in global configuration"):
                ConfigService.load_global()

    def test_non_object_json_is_rejected(self) -> None:
        with patch.object(RegisteryService, "read", return_value="[1, 2]"):
            with self.assertRaisesRegex(ValueError, "Global configuration must be a JSON object"):
                ConfigService.load_global()

    def test_save_uses_settings_path_and_serializes_values(self) -> None:
        config = GlobalConfig(data={"theme": "dark"}, global_path=Path("/tmp/moka"))
        with patch.object(RegisteryService, "write") as mock_write:
            ConfigService.save_global(config)
        mock_write.assert_called_once_with(
            Path("/tmp/moka/settings.json"), '{\n  "theme": "dark"\n}'
        )


class ProjectLocalConfigTests(unittest.TestCase):
    def setUp(self) -> None:
        self.project = Project(name="example", path=Path("/tmp/example"))

    def test_reads_from_project_config_path(self) -> None:
        with patch.object(RegisteryService, "read", return_value='{"theme":"light"}') as mock_read:
            values = ConfigService.load_project(self.project)
        mock_read.assert_called_once_with(Path("/tmp/example/.moka/config.json"))
        self.assertEqual(values, {"theme": "light"})

    def test_missing_file_returns_empty_overrides(self) -> None:
        with patch.object(RegisteryService, "read", return_value=None):
            self.assertEqual(ConfigService.load_project(self.project), {})

    def test_invalid_json_is_rejected(self) -> None:
        with patch.object(RegisteryService, "read", return_value="not-json"):
            with self.assertRaisesRegex(ValueError, "Invalid JSON in project configuration"):
                ConfigService.load_project(self.project)

    def test_non_object_json_is_rejected(self) -> None:
        with patch.object(RegisteryService, "read", return_value="null"):
            with self.assertRaisesRegex(ValueError, "Project configuration must be a JSON object"):
                ConfigService.load_project(self.project)

    def test_save_uses_project_config_path(self) -> None:
        with patch.object(RegisteryService, "write") as mock_write:
            ConfigService.save_project(self.project, {"theme": "light"})
        mock_write.assert_called_once_with(
            Path("/tmp/example/.moka/config.json"), '{\n  "theme": "light"\n}'
        )


class ConfigResolverTests(unittest.TestCase):
    def test_precedence_is_defaults_then_global_then_project_then_cli(self) -> None:
        result = resolve(
            defaults={"a": 1, "b": 1, "c": 1, "d": 1},
            global_config=GlobalConfig(data={"b": 2, "c": 2}),
            project_data={"c": 3, "d": 3},
            cli_overrides={"d": 4},
        )
        self.assertEqual(result.to_dict(), {"a": 1, "b": 2, "c": 3, "d": 4})
        self.assertIsInstance(result, ResolvedConfig)

    def test_empty_inputs_produce_empty_result(self) -> None:
        result = resolve({}, GlobalConfig(), {}, {})
        self.assertEqual(result.to_dict(), {})

    def test_service_resolves_project_local_overrides(self) -> None:
        project = Project(name="example", path=Path("/tmp/example"))
        with patch.object(RegisteryService, "read", return_value='{"theme":"light"}'):
            result = ConfigService.resolve(
                defaults={"theme": "system"},
                global_config=GlobalConfig(data={"theme": "dark"}),
                project=project,
                cli_overrides={"telemetry": False},
            )
        self.assertEqual(result.to_dict(), {"theme": "light", "telemetry": False})


if __name__ == "__main__":
    unittest.main()
