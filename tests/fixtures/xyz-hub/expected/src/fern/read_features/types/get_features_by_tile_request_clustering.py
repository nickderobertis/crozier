

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByTileRequestClustering(enum.StrEnum):
    HEXBIN = "hexbin"
    QUADBIN = "quadbin"

    def visit(self, hexbin: typing.Callable[[], T_Result], quadbin: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetFeaturesByTileRequestClustering.HEXBIN:
            return hexbin()
        if self is GetFeaturesByTileRequestClustering.QUADBIN:
            return quadbin()
