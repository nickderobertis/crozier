

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamEventMode(enum.StrEnum):
    TEXT = "text"
    IMAGE = "image"
    BOTH = "both"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StreamEventMode.TEXT:
            return text()
        if self is StreamEventMode.IMAGE:
            return image()
        if self is StreamEventMode.BOTH:
            return both()
