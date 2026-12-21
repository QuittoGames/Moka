"""Tests for RegisteryService.readJson — returns the parsed JSON class, not raw text.

The config file exercised here follows the path computed by
``TasksService.crateTask`` (``config.settings_path.absolute() / "tasks.json"``).
That file is NOT described in the spec, so the tests create it explicitly
inside a temporary config directory.
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.config.models.GlobalConfig import GlobalConfig
from moka.domain.exceptions.NotAFileError import NotAFileError
from moka.infra.persistence.RegisteryService import RegisteryService


class ReadJsonConfigFileTests(unittest.TestCase):
    def setUp(self) -> None:
        self._temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self._temporary_directory.cleanup)
        self.config = GlobalConfig(global_path=Path(self._temporary_directory.name))
        # Same path TasksService.crateTask builds from the config.
        self.tasks_path: Path = self.config.settings_path.absolute() / "tasks.json"

    def _write_config_file(self, content: str) -> Path:
        self.tasks_path.parent.mkdir(parents=True, exist_ok=True)
        self.tasks_path.write_text(content, encoding="utf-8")
        return self.tasks_path

    def test_read_json_returns_parsed_dict_class(self) -> None:
        self._write_config_file('{"tasks": [{"id": 1, "title": "demo"}], "version": 1}')

        result = RegisteryService.readJson(path=self.tasks_path)

        self.assertIsInstance(result, dict)
        self.assertNotIsInstance(result, str)
        self.assertEqual(result, {"tasks": [{"id": 1, "title": "demo"}], "version": 1})
        self.assertIsInstance(result["tasks"], list)
        self.assertIsInstance(result["tasks"][0], dict)

    def test_read_json_returns_list_class_for_array_root(self) -> None:
        self._write_config_file("[1, 2, 3]")

        result = RegisteryService.readJson(path=self.tasks_path)

        self.assertIsInstance(result, list)
        self.assertEqual(result, [1, 2, 3])

    def test_read_json_preserves_utf8_values(self) -> None:
        self._write_config_file('{"titulo": "configuração"}')

        result = RegisteryService.readJson(path=self.tasks_path)

        self.assertEqual(result, {"titulo": "configuração"})

    def test_read_json_missing_config_file_returns_none(self) -> None:
        self.assertIsNone(RegisteryService.readJson(path=self.tasks_path))

    def test_read_json_directory_raises_not_a_file(self) -> None:
        with self.assertRaises(NotAFileError):
            RegisteryService.readJson(path=Path(self._temporary_directory.name))

    def test_read_json_invalid_json_raises_decode_error(self) -> None:
        self._write_config_file("{invalid")

        with self.assertRaises(json.JSONDecodeError):
            RegisteryService.readJson(path=self.tasks_path)


if __name__ == "__main__":
    unittest.main()
