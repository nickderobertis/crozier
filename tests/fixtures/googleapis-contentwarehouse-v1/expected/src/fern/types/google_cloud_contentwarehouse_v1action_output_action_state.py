

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1ActionOutputActionState(enum.StrEnum):
    """
    State of an action.
    """

    UNKNOWN = "UNKNOWN"
    ACTION_SUCCEEDED = "ACTION_SUCCEEDED"
    ACTION_FAILED = "ACTION_FAILED"
    ACTION_TIMED_OUT = "ACTION_TIMED_OUT"
    ACTION_PENDING = "ACTION_PENDING"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        action_succeeded: typing.Callable[[], T_Result],
        action_failed: typing.Callable[[], T_Result],
        action_timed_out: typing.Callable[[], T_Result],
        action_pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1ActionOutputActionState.UNKNOWN:
            return unknown()
        if self is GoogleCloudContentwarehouseV1ActionOutputActionState.ACTION_SUCCEEDED:
            return action_succeeded()
        if self is GoogleCloudContentwarehouseV1ActionOutputActionState.ACTION_FAILED:
            return action_failed()
        if self is GoogleCloudContentwarehouseV1ActionOutputActionState.ACTION_TIMED_OUT:
            return action_timed_out()
        if self is GoogleCloudContentwarehouseV1ActionOutputActionState.ACTION_PENDING:
            return action_pending()
