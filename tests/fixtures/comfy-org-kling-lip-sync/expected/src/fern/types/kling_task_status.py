

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KlingTaskStatus(enum.StrEnum):
    """
    Task Status
    """

    SUBMITTED = "submitted"
    PROCESSING = "processing"
    SUCCEED = "succeed"
    FAILED = "failed"

    def visit(
        self,
        submitted: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        succeed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KlingTaskStatus.SUBMITTED:
            return submitted()
        if self is KlingTaskStatus.PROCESSING:
            return processing()
        if self is KlingTaskStatus.SUCCEED:
            return succeed()
        if self is KlingTaskStatus.FAILED:
            return failed()
