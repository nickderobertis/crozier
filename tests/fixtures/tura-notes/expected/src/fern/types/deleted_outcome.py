

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeletedOutcome(enum.StrEnum):
    TRASHED = "trashed"
    PERMANENT = "permanent"

    def visit(self, trashed: typing.Callable[[], T_Result], permanent: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeletedOutcome.TRASHED:
            return trashed()
        if self is DeletedOutcome.PERMANENT:
            return permanent()
