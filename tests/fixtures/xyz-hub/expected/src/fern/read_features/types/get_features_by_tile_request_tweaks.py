

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByTileRequestTweaks(enum.StrEnum):
    SAMPLING = "sampling"
    SIMPLIFICATION = "simplification"
    ENSURE = "ensure"

    def visit(
        self,
        sampling: typing.Callable[[], T_Result],
        simplification: typing.Callable[[], T_Result],
        ensure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesByTileRequestTweaks.SAMPLING:
            return sampling()
        if self is GetFeaturesByTileRequestTweaks.SIMPLIFICATION:
            return simplification()
        if self is GetFeaturesByTileRequestTweaks.ENSURE:
            return ensure()
