

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AskForTheGalleryRequestCategory(enum.StrEnum):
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
        if self is AskForTheGalleryRequestCategory.BUSINESS:
            return business()
        if self is AskForTheGalleryRequestCategory.EVENTS:
            return events()
        if self is AskForTheGalleryRequestCategory.EXPLAINERS:
            return explainers()
        if self is AskForTheGalleryRequestCategory.TOOLS:
            return tools()
        if self is AskForTheGalleryRequestCategory.GAMES:
            return games()
        if self is AskForTheGalleryRequestCategory.MAPS_AND_DATA:
            return maps_and_data()
        if self is AskForTheGalleryRequestCategory.LEARNING:
            return learning()
        if self is AskForTheGalleryRequestCategory.PORTFOLIOS:
            return portfolios()
