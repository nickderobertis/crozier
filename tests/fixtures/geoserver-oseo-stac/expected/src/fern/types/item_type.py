

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemType(enum.StrEnum):
    """
    The GeoJSON type
    """

    FEATURE = "Feature"

    def visit(self, feature: typing.Callable[[], T_Result]) -> T_Result:
        if self is ItemType.FEATURE:
            return feature()
