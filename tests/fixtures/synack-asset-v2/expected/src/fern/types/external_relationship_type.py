

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExternalRelationshipType(enum.StrEnum):
    """
    Type of relationship between assets. The direction of reading is `sourceAsset` -- `type` -- `targetAsset`.
    """

    DISCOVERED_BY = "discoveredBy"

    def visit(self, discovered_by: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExternalRelationshipType.DISCOVERED_BY:
            return discovered_by()
