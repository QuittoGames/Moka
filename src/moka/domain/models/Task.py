from ast import Not
from curses import noecho
from dataclasses import dataclass, field
from importlib.resources import read_text
from pickle import NONE
from typing import List
from uuid import UUID
from datetime import UTC, datetime

from moka.domain.enums.Categories import Categories
from moka.domain.enums.State import State
from moka.domain.enums.Priority import Priority

@dataclass
class Task:
    id: UUID

    _title: str
    _state: State

    _tags: List[str] | None
    _category: Categories | None

    _createdAt: datetime
    _updateAt: datetime

    _priority: Priority = Priority.NORMAL
    _completed_at: datetime | None = None

    _depends_on: list[UUID] = field(default_factory=list)
    _subtask_ids: List[UUID] = field(default_factory=list)

    # Strings provided by an LLM to support semantic understanding of the task.
    _references: list[str] = field(default_factory=list)

    def updateDate(self) -> None:
        self._updateAt = datetime.now(UTC)

    def addParentTask(self,depency:UUID) -> None:
        self.depends_on.append(depency)

    def getParentsTask(self) -> List[UUID]:
        if self.depends_on is None:
            raise ValueError("Dependencies are not initialized")

        return self.depends_on

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        self._title = value

    @property
    def state(self) -> State:
        return self._state

    @state.setter
    def state(self, value: State) -> None:
        self._state = value

    @property
    def tags(self) -> List[str] | None:
        return self._tags

    @tags.setter
    def tags(self, value: List[str] | None) -> None:
        self._tags = value

    @property
    def category(self) -> Categories | None:
        return self._category

    @category.setter
    def category(self, value: Categories | None) -> None:
        self._category = value

    @property
    def createdAt(self) -> datetime:
        return self._createdAt

    @createdAt.setter
    def createdAt(self, value: datetime) -> None:
        self._createdAt = value

    @property
    def updateAt(self) -> datetime:
        return self._updateAt

    @property
    def priority(self) -> Priority:
        return self._priority

    @priority.setter
    def priority(self, value: Priority) -> None:
        self._priority = value

    @property
    def completed_at(self) -> datetime | None:
        return self._completed_at

    @completed_at.setter
    def completed_at(self, value: datetime | None) -> None:
        self._completed_at = value

    @property
    def depends_on(self) -> list[UUID]:
        return self._depends_on

    @property
    def references(self) -> list[str]:
        return self._references

    @references.setter
    def references(self, value: list[str]) -> None:
        self._references = value
