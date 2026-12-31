

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListTenantDestinationAttemptsRequestStatus(enum.StrEnum):
    SUCCESS = "success"
    FAILED = "failed"

    def visit(self, success: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListTenantDestinationAttemptsRequestStatus.SUCCESS:
            return success()
        if self is ListTenantDestinationAttemptsRequestStatus.FAILED:
            return failed()
