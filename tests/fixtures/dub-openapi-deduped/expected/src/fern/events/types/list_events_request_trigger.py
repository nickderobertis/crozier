

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListEventsRequestTrigger(enum.StrEnum):
    """
    The trigger to retrieve analytics for. If undefined, return both QR and link clicks.
    """

    QR = "qr"
    LINK = "link"

    def visit(self, qr: typing.Callable[[], T_Result], link: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListEventsRequestTrigger.QR:
            return qr()
        if self is ListEventsRequestTrigger.LINK:
            return link()
