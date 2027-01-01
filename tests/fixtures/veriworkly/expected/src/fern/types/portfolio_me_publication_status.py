

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioMePublicationStatus(enum.StrEnum):
    LIVE = "LIVE"
    GRACE = "GRACE"
    SUSPENDED = "SUSPENDED"

    def visit(
        self,
        live: typing.Callable[[], T_Result],
        grace: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PortfolioMePublicationStatus.LIVE:
            return live()
        if self is PortfolioMePublicationStatus.GRACE:
            return grace()
        if self is PortfolioMePublicationStatus.SUSPENDED:
            return suspended()
