

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReadGalleryRequestCategory(enum.StrEnum):
    BUSINESS = "business"
    EVENTS = "events"
    EXPLAINERS = "explainers"
    TOOLS = "tools"
    GAMES = "games"
    MAPS_AND_DATA = "maps-and-data"
    LEARNING = "learning"
    PORTFOLIOS = "portfolios"

    def visit(
        self,
        business: typing.Callable[[], T_Result],
        events: typing.Callable[[], T_Result],
        explainers: typing.Callable[[], T_Result],
        tools: typing.Callable[[], T_Result],
        games: typing.Callable[[], T_Result],
        maps_and_data: typing.Callable[[], T_Result],
        learning: typing.Callable[[], T_Result],
        portfolios: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReadGalleryRequestCategory.BUSINESS:
            return business()
        if self is ReadGalleryRequestCategory.EVENTS:
            return events()
        if self is ReadGalleryRequestCategory.EXPLAINERS:
            return explainers()
        if self is ReadGalleryRequestCategory.TOOLS:
            return tools()
        if self is ReadGalleryRequestCategory.GAMES:
            return games()
        if self is ReadGalleryRequestCategory.MAPS_AND_DATA:
            return maps_and_data()
        if self is ReadGalleryRequestCategory.LEARNING:
            return learning()
        if self is ReadGalleryRequestCategory.PORTFOLIOS:
            return portfolios()
