

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PipelineStatus(enum.StrEnum):
    CREATED = "CREATED"
    DELETING = "DELETING"

    def visit(self, created: typing.Callable[[], T_Result], deleting: typing.Callable[[], T_Result]) -> T_Result:
        if self is PipelineStatus.CREATED:
            return created()
        if self is PipelineStatus.DELETING:
            return deleting()
