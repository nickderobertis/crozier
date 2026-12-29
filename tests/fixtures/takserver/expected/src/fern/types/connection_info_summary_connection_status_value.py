

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionInfoSummaryConnectionStatusValue(enum.StrEnum):
    DISABLED = "DISABLED"
    CONNECTED = "CONNECTED"
    CONNECTING = "CONNECTING"
    WAITING_TO_RETRY = "WAITING_TO_RETRY"
    RETRY_SCHEDULED = "RETRY_SCHEDULED"

    def visit(
        self,
        disabled: typing.Callable[[], T_Result],
        connected: typing.Callable[[], T_Result],
        connecting: typing.Callable[[], T_Result],
        waiting_to_retry: typing.Callable[[], T_Result],
        retry_scheduled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConnectionInfoSummaryConnectionStatusValue.DISABLED:
            return disabled()
        if self is ConnectionInfoSummaryConnectionStatusValue.CONNECTED:
            return connected()
        if self is ConnectionInfoSummaryConnectionStatusValue.CONNECTING:
            return connecting()
        if self is ConnectionInfoSummaryConnectionStatusValue.WAITING_TO_RETRY:
            return waiting_to_retry()
        if self is ConnectionInfoSummaryConnectionStatusValue.RETRY_SCHEDULED:
            return retry_scheduled()
