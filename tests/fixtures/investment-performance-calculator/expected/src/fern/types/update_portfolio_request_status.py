

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePortfolioRequestStatus(enum.StrEnum):
    """
    Portfolio status
    """

    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdatePortfolioRequestStatus.ACTIVE:
            return active()
        if self is UpdatePortfolioRequestStatus.INACTIVE:
            return inactive()
        if self is UpdatePortfolioRequestStatus.ARCHIVED:
            return archived()
