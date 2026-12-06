

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStepDetailsToolCallsFileSearchResultObjectContentItemType(enum.StrEnum):
    """
    The type of the content.
    """

    TEXT = "text"

    def visit(self, text: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunStepDetailsToolCallsFileSearchResultObjectContentItemType.TEXT:
            return text()
