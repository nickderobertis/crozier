

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByTileRequestType(enum.StrEnum):
    QUADKEY = "quadkey"
    WEB = "web"
    TMS = "tms"
    HERE = "here"

    def visit(
        self,
        quadkey: typing.Callable[[], T_Result],
        web: typing.Callable[[], T_Result],
        tms: typing.Callable[[], T_Result],
        here: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesByTileRequestType.QUADKEY:
            return quadkey()
        if self is GetFeaturesByTileRequestType.WEB:
            return web()
        if self is GetFeaturesByTileRequestType.TMS:
            return tms()
        if self is GetFeaturesByTileRequestType.HERE:
            return here()
