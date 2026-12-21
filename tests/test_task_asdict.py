"""Tests for what ``contentTask = asdict(task)`` produces in TasksService.crateTask.

Verifies the exact structure returned by ``dataclasses.asdict`` for a ``Task``:
field keys, value types, deep-copy isolation and JSON-serializability.
"""

import json
import sys
import unittest
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from moka.domain.enums.Categories import Categories
from moka.domain.enums.Priority import Priority
from moka.domain.enums.State import State
from moka.domain.models.Task import Task

TASK_ID = UUID("11111111-2222-3333-4444-555555555555")
DEPENDENCY_ID = UUID("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee")
CREATED_AT = datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)
UPDATED_AT = datetime(2026, 1, 3, 4, 5, 6, tzinfo=UTC)


class TaskAsdictTests(unittest.TestCase):
    def setUp(self) -> None:
        self.task = Task(
            id=TASK_ID,
            _title="Demo task",
            _state=State.READY,
            _tags=["backend", "persistence"],
            _category=Categories.BUG,
            _createdAt=CREATED_AT,
            _updateAt=UPDATED_AT,
            _priority=Priority.NORMAL,
            _completed_at=None,
            _depends_on=[DEPENDENCY_ID],
            _subtask_ids=[],
            _references=["spec section 10.1"],
        )
        self.content = asdict(self.task)

    def test_asdict_returns_dict_with_dataclass_field_keys(self) -> None:
        self.assertIsInstance(self.content, dict)
        self.assertEqual(
            list(self.content.keys()),
            [
                "id",
                "_title",
                "_state",
                "_tags",
                "_category",
                "_createdAt",
                "_updateAt",
                "_priority",
                "_completed_at",
                "_depends_on",
                "_subtask_ids",
                "_references",
            ],
        )

    def test_asdict_uses_private_field_names_not_properties(self) -> None:
        # dataclasses.asdict uses the declared field names (with underscore),
        # not the Task properties (title, state, tags, ...).
        self.assertIn("_title", self.content)
        self.assertNotIn("title", self.content)
        self.assertNotIn("state", self.content)
        self.assertNotIn("createdAt", self.content)

    def test_asdict_preserves_value_types(self) -> None:
        self.assertEqual(self.content["id"], TASK_ID)
        self.assertIsInstance(self.content["id"], UUID)
        self.assertEqual(self.content["_title"], "Demo task")
        self.assertIs(self.content["_state"], State.READY)
        self.assertIsInstance(self.content["_state"], State)
        self.assertEqual(self.content["_tags"], ["backend", "persistence"])
        self.assertIs(self.content["_category"], Categories.BUG)
        self.assertEqual(self.content["_createdAt"], CREATED_AT)
        self.assertIsInstance(self.content["_createdAt"], datetime)
        self.assertEqual(self.content["_updateAt"], UPDATED_AT)
        self.assertIs(self.content["_priority"], Priority.NORMAL)
        self.assertIsNone(self.content["_completed_at"])
        self.assertEqual(self.content["_depends_on"], [DEPENDENCY_ID])
        self.assertEqual(self.content["_subtask_ids"], [])
        self.assertEqual(self.content["_references"], ["spec section 10.1"])

    def test_asdict_deep_copies_nested_lists(self) -> None:
        self.content["_tags"].append("mutated")
        self.content["_depends_on"].append(UUID("99999999-9999-9999-9999-999999999999"))

        self.assertEqual(self.task.tags, ["backend", "persistence"])
        self.assertEqual(self.task.depends_on, [DEPENDENCY_ID])

    def test_asdict_result_is_not_json_serializable(self) -> None:
        # UUID, datetime and Enum members survive as objects, so the dict
        # cannot be written to tasks.json without explicit conversion.
        with self.assertRaises(TypeError):
            json.dumps(self.content)

    def test_asdict_matches_task_property_values(self) -> None:
        self.assertEqual(self.content["_title"], self.task.title)
        self.assertIs(self.content["_state"], self.task.state)
        self.assertEqual(self.content["_tags"], self.task.tags)
        self.assertIs(self.content["_category"], self.task.category)
        self.assertEqual(self.content["_createdAt"], self.task.createdAt)
        self.assertEqual(self.content["_updateAt"], self.task.updateAt)
        self.assertIs(self.content["_priority"], self.task.priority)


if __name__ == "__main__":
    unittest.main()
