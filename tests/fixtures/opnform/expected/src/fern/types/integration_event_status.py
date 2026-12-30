

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IntegrationEventStatus(enum.StrEnum):
    """
    Result of the webhook dispatch.
    """

    SUCCESS = "success"
    FAILED = "failed"
    TIMEOUT = "timeout"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IntegrationEventStatus.SUCCESS:
            return success()
        if self is IntegrationEventStatus.FAILED:
            return failed()
        if self is IntegrationEventStatus.TIMEOUT:
            return timeout()
