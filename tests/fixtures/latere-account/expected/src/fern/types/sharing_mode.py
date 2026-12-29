

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharingMode(enum.StrEnum):
    """
    `anyone`: a person shares a conversation they started with anyone who holds the link. `off`: no link is made, and a link made before stops working until sharing is on again. `members` is reserved for sharing with an organization's members alone and is not offered yet. A person's default is `anyone`, an organization's `off`.
    """

    OFF = "off"
    MEMBERS = "members"
    ANYONE = "anyone"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        members: typing.Callable[[], T_Result],
        anyone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SharingMode.OFF:
            return off()
        if self is SharingMode.MEMBERS:
            return members()
        if self is SharingMode.ANYONE:
            return anyone()
