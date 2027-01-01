

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByBBoxRequestClustering(enum.StrEnum):
    HEXBIN = "hexbin"
    QUADBIN = "quadbin"

    def visit(self, hexbin: typing.Callable[[], T_Result], quadbin: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetFeaturesByBBoxRequestClustering.HEXBIN:
            return hexbin()
        if self is GetFeaturesByBBoxRequestClustering.QUADBIN:
            return quadbin()
