

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetOrigin(enum.StrEnum):
    """
    Indicates the origin for the asset, i.e. whether the asset was provided manually or it was discovered by some sort of automation.
    """

    PROVIDED = "provided"
    DISCOVERED = "discovered"

    def visit(self, provided: typing.Callable[[], T_Result], discovered: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssetOrigin.PROVIDED:
            return provided()
        if self is AssetOrigin.DISCOVERED:
            return discovered()
