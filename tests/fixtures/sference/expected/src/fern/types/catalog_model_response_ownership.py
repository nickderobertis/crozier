

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CatalogModelResponseOwnership(enum.StrEnum):
    PLATFORM = "platform"
    CUSTOM = "custom"
    BYOM = "byom"

    def visit(
        self,
        platform: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
        byom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CatalogModelResponseOwnership.PLATFORM:
            return platform()
        if self is CatalogModelResponseOwnership.CUSTOM:
            return custom()
        if self is CatalogModelResponseOwnership.BYOM:
            return byom()
