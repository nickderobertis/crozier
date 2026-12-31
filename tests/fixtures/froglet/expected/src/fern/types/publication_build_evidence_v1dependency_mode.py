

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationBuildEvidenceV1DependencyMode(enum.StrEnum):
    NONE = "none"
    LOCKED = "locked"
    UNRESOLVED = "unresolved"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        locked: typing.Callable[[], T_Result],
        unresolved: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PublicationBuildEvidenceV1DependencyMode.NONE:
            return none()
        if self is PublicationBuildEvidenceV1DependencyMode.LOCKED:
            return locked()
        if self is PublicationBuildEvidenceV1DependencyMode.UNRESOLVED:
            return unresolved()
