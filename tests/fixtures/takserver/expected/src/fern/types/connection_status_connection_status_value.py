

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionStatusConnectionStatusValue(enum.StrEnum):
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
        if self is ConnectionStatusConnectionStatusValue.DISABLED:
            return disabled()
        if self is ConnectionStatusConnectionStatusValue.CONNECTED:
            return connected()
        if self is ConnectionStatusConnectionStatusValue.CONNECTING:
            return connecting()
        if self is ConnectionStatusConnectionStatusValue.WAITING_TO_RETRY:
            return waiting_to_retry()
        if self is ConnectionStatusConnectionStatusValue.RETRY_SCHEDULED:
            return retry_scheduled()
