

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceCardType(enum.StrEnum):
    WEBPAGE = "webpage"
    VIDEO = "video"
    PAPER = "paper"

    def visit(
        self,
        webpage: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        paper: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceCardType.WEBPAGE:
            return webpage()
        if self is ResourceCardType.VIDEO:
            return video()
        if self is ResourceCardType.PAPER:
            return paper()
