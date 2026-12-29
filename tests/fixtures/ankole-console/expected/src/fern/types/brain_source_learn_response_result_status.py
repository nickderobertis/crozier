

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BrainSourceLearnResponseResultStatus(enum.StrEnum):
    ENQUEUED = "enqueued"

    def visit(self, enqueued: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainSourceLearnResponseResultStatus.ENQUEUED:
            return enqueued()
