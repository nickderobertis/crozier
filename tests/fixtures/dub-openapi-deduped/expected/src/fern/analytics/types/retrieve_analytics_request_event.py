

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RetrieveAnalyticsRequestEvent(enum.StrEnum):
    """
    The type of event to retrieve analytics for. Defaults to `clicks`.
    """

    CLICKS = "clicks"
    LEADS = "leads"
    SALES = "sales"
    COMPOSITE = "composite"

    def visit(
        self,
        clicks: typing.Callable[[], T_Result],
        leads: typing.Callable[[], T_Result],
        sales: typing.Callable[[], T_Result],
        composite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RetrieveAnalyticsRequestEvent.CLICKS:
            return clicks()
        if self is RetrieveAnalyticsRequestEvent.LEADS:
            return leads()
        if self is RetrieveAnalyticsRequestEvent.SALES:
            return sales()
        if self is RetrieveAnalyticsRequestEvent.COMPOSITE:
            return composite()
