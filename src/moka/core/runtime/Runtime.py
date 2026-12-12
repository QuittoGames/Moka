from typing import Any, Protocol, TypeVar

from moka.core.protocol.Operation import Operation


OperationT = TypeVar("OperationT", bound=Operation[Any], contravariant=True)
ResultT = TypeVar("ResultT", covariant=True)


class Runtime(Protocol[OperationT, ResultT]):
    """Coordinates the complete lifecycle of an operation."""

    def execute(self, operation: OperationT) -> ResultT:
        """Coordinate the operation and return its result."""
        ...
