

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListEventsRequestEvent(enum.StrEnum):
    """
    The type of event to retrieve analytics for. Defaults to 'clicks'.
    """

    CLICKS = "clicks"
    LEADS = "leads"
    SALES = "sales"

    def visit(
        self,
        clicks: typing.Callable[[], T_Result],
        leads: typing.Callable[[], T_Result],
        sales: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListEventsRequestEvent.CLICKS:
            return clicks()
        if self is ListEventsRequestEvent.LEADS:
            return leads()
        if self is ListEventsRequestEvent.SALES:
            return sales()
