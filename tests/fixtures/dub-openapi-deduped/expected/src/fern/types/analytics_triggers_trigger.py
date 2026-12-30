

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyticsTriggersTrigger(enum.StrEnum):
    """
    The type of trigger method: link click or QR scan
    """

    QR = "qr"
    LINK = "link"

    def visit(self, qr: typing.Callable[[], T_Result], link: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnalyticsTriggersTrigger.QR:
            return qr()
        if self is AnalyticsTriggersTrigger.LINK:
            return link()
