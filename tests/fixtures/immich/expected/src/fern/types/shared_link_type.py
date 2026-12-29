

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharedLinkType(enum.StrEnum):
    """
    Shared link type
    """

    ALBUM = "ALBUM"
    INDIVIDUAL = "INDIVIDUAL"

    def visit(self, album: typing.Callable[[], T_Result], individual: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharedLinkType.ALBUM:
            return album()
        if self is SharedLinkType.INDIVIDUAL:
            return individual()
