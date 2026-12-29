

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LabelType(enum.StrEnum):
    AUTOMATIC = "automatic"
    TEXT = "text"
    IMAGE = "image"

    def visit(
        self,
        automatic: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LabelType.AUTOMATIC:
            return automatic()
        if self is LabelType.TEXT:
            return text()
        if self is LabelType.IMAGE:
            return image()
