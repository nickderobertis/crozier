

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReactionLevel(enum.StrEnum):
    """
    Reaction level
    """

    ALBUM = "album"
    ASSET = "asset"

    def visit(self, album: typing.Callable[[], T_Result], asset: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReactionLevel.ALBUM:
            return album()
        if self is ReactionLevel.ASSET:
            return asset()
