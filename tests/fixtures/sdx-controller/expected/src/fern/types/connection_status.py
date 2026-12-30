

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionStatus(enum.StrEnum):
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
        if self is ConnectionStatus.SUCCESS:
            return success()
        if self is ConnectionStatus.FAIL:
            return fail()
        if self is ConnectionStatus.SCHEDULED:
            return scheduled()
        if self is ConnectionStatus.PROVISIOINING:
            return provisioining()
