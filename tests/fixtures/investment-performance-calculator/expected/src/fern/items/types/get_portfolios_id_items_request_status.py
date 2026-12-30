

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetPortfoliosIdItemsRequestStatus(enum.StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetPortfoliosIdItemsRequestStatus.ACTIVE:
            return active()
        if self is GetPortfoliosIdItemsRequestStatus.INACTIVE:
            return inactive()
        if self is GetPortfoliosIdItemsRequestStatus.ARCHIVED:
            return archived()
