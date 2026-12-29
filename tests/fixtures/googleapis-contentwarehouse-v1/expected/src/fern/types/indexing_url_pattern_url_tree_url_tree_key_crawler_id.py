

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingUrlPatternUrlTreeUrlTreeKeyCrawlerId(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    DESKTOP = "DESKTOP"
    SMARTPHONE = "SMARTPHONE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        desktop: typing.Callable[[], T_Result],
        smartphone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingUrlPatternUrlTreeUrlTreeKeyCrawlerId.UNKNOWN:
            return unknown()
        if self is IndexingUrlPatternUrlTreeUrlTreeKeyCrawlerId.DESKTOP:
            return desktop()
        if self is IndexingUrlPatternUrlTreeUrlTreeKeyCrawlerId.SMARTPHONE:
            return smartphone()
