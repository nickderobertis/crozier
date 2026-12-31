

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioPublicationStatus(enum.StrEnum):
    LIVE = "LIVE"
    GRACE = "GRACE"
    SUSPENDED = "SUSPENDED"

    def visit(
        self,
        live: typing.Callable[[], T_Result],
        grace: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PortfolioPublicationStatus.LIVE:
            return live()
        if self is PortfolioPublicationStatus.GRACE:
            return grace()
        if self is PortfolioPublicationStatus.SUSPENDED:
            return suspended()
