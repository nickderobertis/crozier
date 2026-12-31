

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarketplaceListingStatus(enum.StrEnum):
    DRAFT = "draft"
    LIVE = "live"
    ARCHIVED = "archived"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        live: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MarketplaceListingStatus.DRAFT:
            return draft()
        if self is MarketplaceListingStatus.LIVE:
            return live()
        if self is MarketplaceListingStatus.ARCHIVED:
            return archived()
