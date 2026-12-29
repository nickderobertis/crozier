

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorStatusPropertiesLastOutcome(enum.StrEnum):
    SUCCESS = "success"
    FAILURE = "failure"
    CANCELLED = "cancelled"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventActorStatusPropertiesLastOutcome.SUCCESS:
            return success()
        if self is EventActorStatusPropertiesLastOutcome.FAILURE:
            return failure()
        if self is EventActorStatusPropertiesLastOutcome.CANCELLED:
            return cancelled()
