

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebRouteStateRouteType(enum.StrEnum):
    WEB = "WEB"

    def visit(self, web: typing.Callable[[], T_Result]) -> T_Result:
        if self is WebRouteStateRouteType.WEB:
            return web()
