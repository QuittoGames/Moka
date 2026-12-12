import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.domain.exceptions.NotAFileError import NotAFileError
from moka.infra.persistence.RegisteryService import RegisteryService


class RegisteryServiceTests(unittest.TestCase):
    def test_read_missing_file_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "missing.txt"
            self.assertIsNone(RegisteryService.read(path))

    def test_read_existing_file_returns_utf8_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "content.txt"
            path.write_text("configuração", encoding="utf-8")
            self.assertEqual(RegisteryService.read(path), "configuração")

    def test_read_directory_raises_not_a_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            with self.assertRaises(NotAFileError):
                RegisteryService.read(Path(temporary_directory))

    def test_write_creates_parent_directories_and_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "nested" / "settings.json"
            RegisteryService.write(path, '{"enabled": true}')
            self.assertEqual(path.read_text(encoding="utf-8"), '{"enabled": true}')

    def test_write_replaces_existing_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "settings.json"
            path.write_text("old", encoding="utf-8")
            RegisteryService.write(path, "new")
            self.assertEqual(path.read_text(encoding="utf-8"), "new")
            self.assertEqual(sorted(item.name for item in path.parent.iterdir()), ["settings.json"])


if __name__ == "__main__":
    unittest.main()
