

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertMessageType(enum.StrEnum):
    ALERT = "Alert"
    UPDATE = "Update"
    CANCEL = "Cancel"
    ACK = "Ack"
    ERROR = "Error"

    def visit(
        self,
        alert: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        ack: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertMessageType.ALERT:
            return alert()
        if self is AlertMessageType.UPDATE:
            return update()
        if self is AlertMessageType.CANCEL:
            return cancel()
        if self is AlertMessageType.ACK:
            return ack()
        if self is AlertMessageType.ERROR:
            return error()
