from typing import Protocol, TypeVar


ProjectTargetT = TypeVar("ProjectTargetT", covariant=True)

class Operation(Protocol[ProjectTargetT]):
    """High-level execution intent with an explicit project target."""

    @property
    def project_target(self) -> ProjectTargetT:
        """Return the project targeted by this operation."""
        ...

    @property
    def run(self) -> None:...
