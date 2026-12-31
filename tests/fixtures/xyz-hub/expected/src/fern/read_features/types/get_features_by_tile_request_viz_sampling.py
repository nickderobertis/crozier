

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByTileRequestVizSampling(enum.StrEnum):
    LOW = "low"
    MED = "med"
    HIGH = "high"
    OFF = "off"

    def visit(
        self,
        low: typing.Callable[[], T_Result],
        med: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesByTileRequestVizSampling.LOW:
            return low()
        if self is GetFeaturesByTileRequestVizSampling.MED:
            return med()
        if self is GetFeaturesByTileRequestVizSampling.HIGH:
            return high()
        if self is GetFeaturesByTileRequestVizSampling.OFF:
            return off()
