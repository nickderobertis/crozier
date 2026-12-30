

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLocalizedStringSourceType(enum.StrEnum):
    """
    Which querybase pipeline the data comes from.
    """

    SOURCE_NAVBOOST = "SOURCE_NAVBOOST"
    SOURCE_SCRAPE = "SOURCE_SCRAPE"
    SOURCE_INSTANT_NAVBOOST = "SOURCE_INSTANT_NAVBOOST"

    def visit(
        self,
        source_navboost: typing.Callable[[], T_Result],
        source_scrape: typing.Callable[[], T_Result],
        source_instant_navboost: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLocalizedStringSourceType.SOURCE_NAVBOOST:
            return source_navboost()
        if self is RepositoryWebrefLocalizedStringSourceType.SOURCE_SCRAPE:
            return source_scrape()
        if self is RepositoryWebrefLocalizedStringSourceType.SOURCE_INSTANT_NAVBOOST:
            return source_instant_navboost()
