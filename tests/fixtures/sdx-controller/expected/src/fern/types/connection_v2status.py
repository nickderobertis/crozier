

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionV2Status(enum.StrEnum):
    """
    Connection Status
    """

    SUCCESS = "success"
    FAIL = "fail"
    SCHEDULED = "scheduled"
    PROVISIOINING = "provisioining"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        fail: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        provisioining: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConnectionV2Status.SUCCESS:
            return success()
        if self is ConnectionV2Status.FAIL:
            return fail()
        if self is ConnectionV2Status.SCHEDULED:
            return scheduled()
        if self is ConnectionV2Status.PROVISIOINING:
            return provisioining()
