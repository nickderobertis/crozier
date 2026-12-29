

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostTaskListIdStatusRequestStatus(enum.StrEnum):
    OPEN = "Open"
    COMPLETED = "Completed"

    def visit(self, open: typing.Callable[[], T_Result], completed: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostTaskListIdStatusRequestStatus.OPEN:
            return open()
        if self is PostTaskListIdStatusRequestStatus.COMPLETED:
            return completed()
