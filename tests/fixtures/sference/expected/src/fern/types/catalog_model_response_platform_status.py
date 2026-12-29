

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CatalogModelResponsePlatformStatus(enum.StrEnum):
    AVAILABLE = "available"
    COMING_SOON = "coming_soon"
    DEPRECATED = "deprecated"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        coming_soon: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CatalogModelResponsePlatformStatus.AVAILABLE:
            return available()
        if self is CatalogModelResponsePlatformStatus.COMING_SOON:
            return coming_soon()
        if self is CatalogModelResponsePlatformStatus.DEPRECATED:
            return deprecated()
