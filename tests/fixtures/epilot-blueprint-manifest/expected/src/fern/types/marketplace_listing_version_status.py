

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarketplaceListingVersionStatus(enum.StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        published: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MarketplaceListingVersionStatus.DRAFT:
            return draft()
        if self is MarketplaceListingVersionStatus.PUBLISHED:
            return published()
        if self is MarketplaceListingVersionStatus.ARCHIVED:
            return archived()
