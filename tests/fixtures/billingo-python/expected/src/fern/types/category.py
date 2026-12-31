

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Category(enum.StrEnum):
    ADVERTISEMENT = "advertisement"
    DEVELOPMENT = "development"
    OTHER = "other"
    OVERHEADS = "overheads"
    SERVICE = "service"
    STOCK = "stock"
    TANGIBLE_ASSETS = "tangible_assets"

    def visit(
        self,
        advertisement: typing.Callable[[], T_Result],
        development: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        overheads: typing.Callable[[], T_Result],
        service: typing.Callable[[], T_Result],
        stock: typing.Callable[[], T_Result],
        tangible_assets: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Category.ADVERTISEMENT:
            return advertisement()
        if self is Category.DEVELOPMENT:
            return development()
        if self is Category.OTHER:
            return other()
        if self is Category.OVERHEADS:
            return overheads()
        if self is Category.SERVICE:
            return service()
        if self is Category.STOCK:
            return stock()
        if self is Category.TANGIBLE_ASSETS:
            return tangible_assets()
