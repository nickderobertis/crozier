

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BillingSummaryPublicationStatus(enum.StrEnum):
    LIVE = "LIVE"
    GRACE = "GRACE"
    SUSPENDED = "SUSPENDED"

    def visit(
        self,
        live: typing.Callable[[], T_Result],
        grace: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BillingSummaryPublicationStatus.LIVE:
            return live()
        if self is BillingSummaryPublicationStatus.GRACE:
            return grace()
        if self is BillingSummaryPublicationStatus.SUSPENDED:
            return suspended()
