

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetRelationshipType(enum.StrEnum):
    """
    Type or relationship between assets.
    """

    DISCOVERED_BY = "discoveredBy"

    def visit(self, discovered_by: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssetRelationshipType.DISCOVERED_BY:
            return discovered_by()
