

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SortCategory(enum.StrEnum):
    """
    The category to sort the search results by.
    """

    RELEVANCE = "Relevance"
    TRENDING = "Trending"
    TOP = "Top"
    AUDIO_DURATION = "AudioDuration"
    CREATE_TIME = "CreateTime"
    UPDATED_TIME = "UpdatedTime"
    RATINGS = "Ratings"

    def visit(
        self,
        relevance: typing.Callable[[], T_Result],
        trending: typing.Callable[[], T_Result],
        top: typing.Callable[[], T_Result],
        audio_duration: typing.Callable[[], T_Result],
        create_time: typing.Callable[[], T_Result],
        updated_time: typing.Callable[[], T_Result],
        ratings: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SortCategory.RELEVANCE:
            return relevance()
        if self is SortCategory.TRENDING:
            return trending()
        if self is SortCategory.TOP:
            return top()
        if self is SortCategory.AUDIO_DURATION:
            return audio_duration()
        if self is SortCategory.CREATE_TIME:
            return create_time()
        if self is SortCategory.UPDATED_TIME:
            return updated_time()
        if self is SortCategory.RATINGS:
            return ratings()
