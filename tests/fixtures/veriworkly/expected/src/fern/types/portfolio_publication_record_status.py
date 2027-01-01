

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioPublicationRecordStatus(enum.StrEnum):
    LIVE = "LIVE"
    GRACE = "GRACE"
    SUSPENDED = "SUSPENDED"

    def visit(
        self,
        live: typing.Callable[[], T_Result],
        grace: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PortfolioPublicationRecordStatus.LIVE:
            return live()
        if self is PortfolioPublicationRecordStatus.GRACE:
            return grace()
        if self is PortfolioPublicationRecordStatus.SUSPENDED:
            return suspended()
