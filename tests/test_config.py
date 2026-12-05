import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.config.ConfigResolver import resolve
from moka.config.models.GlobalConfig import GlobalConfig
from moka.config.models.ProjectConfig import ProjectConfig
from moka.domain.enums.ConfigScope import ConfigScope
from moka.domain.interfaces.Config import Config
from moka.infra.persistence.RegisteryService import RegisteryService


class ConfigScopeTests(unittest.TestCase):
    def test_scope_values(self) -> None:
        self.assertEqual(ConfigScope.GLOBAL.value, "GLOBAL")
        self.assertEqual(ConfigScope.PROJECT.value, "PROJECT")


class ConfigInterfaceTests(unittest.TestCase):
    def test_config_is_abstract(self) -> None:
        with self.assertRaises(TypeError):
            Config()  # ty: ignore[abstract-class-instantiation]

    def test_implementations_expose_scope(self) -> None:
        globalConfig = GlobalConfig()
        projectConfig = ProjectConfig(projectRoot=Path("/tmp/example"))
        self.assertEqual(globalConfig.scope, ConfigScope.GLOBAL)
        self.assertEqual(projectConfig.scope, ConfigScope.PROJECT)


class GlobalConfigTests(unittest.TestCase):
    def test_missing_file_returns_defaults(self) -> None:
        with patch.object(RegisteryService, "read", return_value=None):
            config = GlobalConfig.load()
        self.assertIsInstance(config, GlobalConfig)
        self.assertEqual(config.scope, ConfigScope.GLOBAL)

    def test_invalid_json_raises_explicit_error(self) -> None:
        with patch.object(RegisteryService, "read", return_value="{invalid"):
            with self.assertRaises(ValueError) as ctx:
                GlobalConfig.load()
        self.assertIn("Invalid JSON", str(ctx.exception))

    def test_non_object_json_raises_explicit_error(self) -> None:
        with patch.object(RegisteryService, "read", return_value="[1, 2]"):
            with self.assertRaises(ValueError) as ctx:
                GlobalConfig.load()
        self.assertIn("JSON object", str(ctx.exception))

    def test_valid_json_object_returns_instance(self) -> None:
        with patch.object(RegisteryService, "read", return_value="{}"):
            config = GlobalConfig.load()
        self.assertIsInstance(config, GlobalConfig)

    def test_write_uses_settings_json_and_registry(self) -> None:
        config = GlobalConfig()
        with patch.object(RegisteryService, "write") as mockWrite:
            config.write()
        mockWrite.assert_called_once()
        path, content = mockWrite.call_args.args
        self.assertEqual(path, config.globalPath / "settings.json")
        self.assertEqual(content, "{}")


class ProjectConfigTests(unittest.TestCase):
    def test_config_path_location(self) -> None:
        config = ProjectConfig(projectRoot=Path("/tmp/example"))
        self.assertEqual(config.configPath, Path("/tmp/example/.moka/config.json"))

    def test_missing_file_returns_defaults(self) -> None:
        with patch.object(RegisteryService, "read", return_value=None):
            config = ProjectConfig.load(Path("/tmp/example"))
        self.assertEqual(config.projectRoot, Path("/tmp/example"))
        self.assertEqual(config.scope, ConfigScope.PROJECT)

    def test_invalid_json_raises_explicit_error(self) -> None:
        with patch.object(RegisteryService, "read", return_value="not-json"):
            with self.assertRaises(ValueError) as ctx:
                ProjectConfig.load(Path("/tmp/example"))
        self.assertIn("Invalid JSON", str(ctx.exception))

    def test_write_uses_project_config_path(self) -> None:
        config = ProjectConfig(projectRoot=Path("/tmp/example"))
        with patch.object(RegisteryService, "write") as mockWrite:
            config.write()
        mockWrite.assert_called_once()
        path, _ = mockWrite.call_args.args
        self.assertEqual(path, Path("/tmp/example/.moka/config.json"))


class IsolationTests(unittest.TestCase):
    def test_global_and_project_paths_are_distinct(self) -> None:
        globalConfig = GlobalConfig()
        projectConfig = ProjectConfig(projectRoot=Path("/tmp/example"))
        self.assertNotEqual(globalConfig.globalPath, projectConfig.configPath)
        self.assertNotEqual(globalConfig.scope, projectConfig.scope)


class ConfigResolverTests(unittest.TestCase):
    def test_project_overrides_global(self) -> None:
        merged = resolve({"a": 1, "b": 1}, {"b": 2, "c": 2}, {"c": 3})
        self.assertEqual(merged, {"a": 1, "b": 2, "c": 3})

    def test_global_overrides_defaults(self) -> None:
        merged = resolve({"a": 1}, {"a": 2}, {})
        self.assertEqual(merged, {"a": 2})

    def test_empty_inputs_produce_empty_result(self) -> None:
        self.assertEqual(resolve({}, {}, {}), {})


if __name__ == "__main__":
    unittest.main()
