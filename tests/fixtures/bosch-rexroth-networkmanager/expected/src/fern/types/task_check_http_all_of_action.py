

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskCheckHttpAllOfAction(enum.StrEnum):
    """
    The proxy test task.
    """

    CHECK_HTTP = "checkHttp"

    def visit(self, check_http: typing.Callable[[], T_Result]) -> T_Result:
        if self is TaskCheckHttpAllOfAction.CHECK_HTTP:
            return check_http()
