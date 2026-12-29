

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchResultType(enum.StrEnum):
    """
    Type of the entity.
    """

    EXPERIMENT = "experiment"
    CAMPAIGN = "campaign"
    FEATURE = "feature"
    AUDIENCE = "audience"
    PAGE = "page"
    EVENT = "event"

    def visit(
        self,
        experiment: typing.Callable[[], T_Result],
        campaign: typing.Callable[[], T_Result],
        feature: typing.Callable[[], T_Result],
        audience: typing.Callable[[], T_Result],
        page: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchResultType.EXPERIMENT:
            return experiment()
        if self is SearchResultType.CAMPAIGN:
            return campaign()
        if self is SearchResultType.FEATURE:
            return feature()
        if self is SearchResultType.AUDIENCE:
            return audience()
        if self is SearchResultType.PAGE:
            return page()
        if self is SearchResultType.EVENT:
            return event()
