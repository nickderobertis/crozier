

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinkClickedEventEvent(enum.StrEnum):
    LINK_CLICKED = "link.clicked"

    def visit(self, link_clicked: typing.Callable[[], T_Result]) -> T_Result:
        if self is LinkClickedEventEvent.LINK_CLICKED:
            return link_clicked()
