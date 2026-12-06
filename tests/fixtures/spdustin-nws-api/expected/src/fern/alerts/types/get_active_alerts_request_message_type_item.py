

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetActiveAlertsRequestMessageTypeItem(enum.StrEnum):
    ALERT = "alert"
    UPDATE = "update"
    CANCEL = "cancel"

    def visit(
        self,
        alert: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetActiveAlertsRequestMessageTypeItem.ALERT:
            return alert()
        if self is GetActiveAlertsRequestMessageTypeItem.UPDATE:
            return update()
        if self is GetActiveAlertsRequestMessageTypeItem.CANCEL:
            return cancel()
