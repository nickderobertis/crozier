

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CatalogStatus(enum.StrEnum):
    """
    Provider catalog availability and freshness.
    """

    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    STALE = "stale"
    UNKNOWN = "unknown"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CatalogStatus.AVAILABLE:
            return available()
        if self is CatalogStatus.UNAVAILABLE:
            return unavailable()
        if self is CatalogStatus.STALE:
            return stale()
        if self is CatalogStatus.UNKNOWN:
            return unknown()
