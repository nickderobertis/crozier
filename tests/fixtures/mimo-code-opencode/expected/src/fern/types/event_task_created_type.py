

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTaskCreatedType(enum.StrEnum):
    TASK_CREATED = "task.created"

    def visit(self, task_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTaskCreatedType.TASK_CREATED:
            return task_created()
