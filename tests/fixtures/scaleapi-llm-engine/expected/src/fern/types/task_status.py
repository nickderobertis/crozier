

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskStatus(enum.StrEnum):
    PENDING = "PENDING"
    STARTED = "STARTED"
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    TIMEOUT = "TIMEOUT"
    UNDEFINED = "UNDEFINED"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        started: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
        undefined: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskStatus.PENDING:
            return pending()
        if self is TaskStatus.STARTED:
            return started()
        if self is TaskStatus.SUCCESS:
            return success()
        if self is TaskStatus.FAILURE:
            return failure()
        if self is TaskStatus.TIMEOUT:
            return timeout()
        if self is TaskStatus.UNDEFINED:
            return undefined()
