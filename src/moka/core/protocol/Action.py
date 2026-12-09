from typing import Protocol, TypeVar


ResultT = TypeVar("ResultT")


class Action(Protocol[ResultT]):
    """Executable contract for a bounded unit of work."""

    def execute(self) -> ResultT:
        """Execute this unit of work and return its result."""
        ...
