

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FusionMetadataMethod(enum.StrEnum):
    WEIGHTED_RRF = "weighted_rrf"

    def visit(self, weighted_rrf: typing.Callable[[], T_Result]) -> T_Result:
        if self is FusionMetadataMethod.WEIGHTED_RRF:
            return weighted_rrf()
