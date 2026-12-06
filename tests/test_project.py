import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.domain.models.Project import Project


class ProjectPersistencePathTests(unittest.TestCase):
    def setUp(self) -> None:
        self.project = Project(name="example", path=Path("/workspace/example"))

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
