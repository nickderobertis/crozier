

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Show(enum.StrEnum):
    """
    indicator of availability, ie away or not
    """

    AWAY = "away"
    CHAT = "chat"
    DND = "dnd"
    XA = "xa"

    def visit(
        self,
        away: typing.Callable[[], T_Result],
        chat: typing.Callable[[], T_Result],
        dnd: typing.Callable[[], T_Result],
        xa: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Show.AWAY:
            return away()
        if self is Show.CHAT:
            return chat()
        if self is Show.DND:
            return dnd()
        if self is Show.XA:
            return xa()
