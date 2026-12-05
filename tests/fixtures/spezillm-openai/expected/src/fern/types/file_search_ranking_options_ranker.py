

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileSearchRankingOptionsRanker(enum.StrEnum):
    """
    The ranker to use for the file search. If not specified will use the `auto` ranker.
    """

    AUTO = "auto"
    DEFAULT20240821 = "default_2024_08_21"

    def visit(self, auto: typing.Callable[[], T_Result], default20240821: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileSearchRankingOptionsRanker.AUTO:
            return auto()
        if self is FileSearchRankingOptionsRanker.DEFAULT20240821:
            return default20240821()
