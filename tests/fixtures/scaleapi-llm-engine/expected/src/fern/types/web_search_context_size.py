

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebSearchContextSize(enum.StrEnum):
    """
    High level guidance for the amount of context window space to use for the
    search. One of `low`, `medium`, or `high`. `medium` is the default.
    """

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    def visit(
        self,
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebSearchContextSize.LOW:
            return low()
        if self is WebSearchContextSize.MEDIUM:
            return medium()
        if self is WebSearchContextSize.HIGH:
            return high()
