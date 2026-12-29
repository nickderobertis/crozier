

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTaskUpdatedType(enum.StrEnum):
    TASK_UPDATED = "task.updated"

    def visit(self, task_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTaskUpdatedType.TASK_UPDATED:
            return task_updated()
