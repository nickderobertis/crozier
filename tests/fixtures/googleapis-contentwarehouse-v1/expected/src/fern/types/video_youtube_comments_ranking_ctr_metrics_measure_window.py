

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoYoutubeCommentsRankingCtrMetricsMeasureWindow(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    THREE_DAYS = "THREE_DAYS"
    SEVEN_DAYS = "SEVEN_DAYS"
    FULL_HISTORY = "FULL_HISTORY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        three_days: typing.Callable[[], T_Result],
        seven_days: typing.Callable[[], T_Result],
        full_history: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoYoutubeCommentsRankingCtrMetricsMeasureWindow.UNKNOWN:
            return unknown()
        if self is VideoYoutubeCommentsRankingCtrMetricsMeasureWindow.THREE_DAYS:
            return three_days()
        if self is VideoYoutubeCommentsRankingCtrMetricsMeasureWindow.SEVEN_DAYS:
            return seven_days()
        if self is VideoYoutubeCommentsRankingCtrMetricsMeasureWindow.FULL_HISTORY:
            return full_history()
