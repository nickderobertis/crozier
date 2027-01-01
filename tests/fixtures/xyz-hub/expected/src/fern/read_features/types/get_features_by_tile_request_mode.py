

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByTileRequestMode(enum.StrEnum):
    RAW = "raw"
    VIZ = "viz"

    def visit(self, raw: typing.Callable[[], T_Result], viz: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetFeaturesByTileRequestMode.RAW:
            return raw()
        if self is GetFeaturesByTileRequestMode.VIZ:
            return viz()
