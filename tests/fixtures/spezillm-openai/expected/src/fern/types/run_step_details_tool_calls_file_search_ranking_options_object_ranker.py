

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker(enum.StrEnum):
    """
    The ranker used for the file search.
    """

    DEFAULT20240821 = "default_2024_08_21"

    def visit(self, default20240821: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker.DEFAULT20240821:
            return default20240821()
