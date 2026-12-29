

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetImpressionsUsageRequestRequestPlatformsItem(enum.StrEnum):
    EDGE = "edge"
    FULLSTACK = "fullstack"
    WEB = "web"

    def visit(
        self,
        edge: typing.Callable[[], T_Result],
        fullstack: typing.Callable[[], T_Result],
        web: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetImpressionsUsageRequestRequestPlatformsItem.EDGE:
            return edge()
        if self is GetImpressionsUsageRequestRequestPlatformsItem.FULLSTACK:
            return fullstack()
        if self is GetImpressionsUsageRequestRequestPlatformsItem.WEB:
            return web()
