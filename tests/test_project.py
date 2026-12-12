import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.domain.models.Project import Project


class ProjectPersistencePathTests(unittest.TestCase):
    def setUp(self) -> None:
        self.project = Project(name="example", path=Path("/workspace/example"))

    def test_constructor_accepts_all_parameters(self) -> None:
        project = Project(name="example", path=Path("/workspace/example"))
        self.assertEqual(project.name, "example")
        self.assertEqual(project.path, Path("/workspace/example"))

    def test_constructor_accepts_only_name(self) -> None:
        project = Project(name="example")
        self.assertEqual(project.name, "example")
        self.assertEqual(project.path, Path.cwd())

    def test_empty_constructor_uses_empty_name_and_current_directory(self) -> None:
        project = Project()
        self.assertEqual(project.name, "")
        self.assertEqual(project.path, Path.cwd())

    def test_tasks_path_is_the_project_tasks_directory(self) -> None:
        self.assertEqual(
            self.project.tasks_path,
            Path("/workspace/example/.moka/tasks"),
        )

    def test_history_path_is_the_project_events_file(self) -> None:
        self.assertEqual(
            self.project.history_path,
            Path("/workspace/example/.moka/history/events.jsonl"),
        )


if __name__ == "__main__":
    unittest.main()
