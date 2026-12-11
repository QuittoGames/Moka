from typing import Any, Protocol, TypeVar

from moka.core.protocol.Operation import Operation


OperationT = TypeVar("OperationT", bound=Operation[Any], contravariant=True)


class OperationScheduler(Protocol[OperationT]):
    """Controls admission, concurrency and scheduling, not write coordination."""

    def schedule(self, operation: OperationT) -> None:
        """Admit an operation for coordinated scheduling."""
        ...
