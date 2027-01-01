

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediumAttributesMediaType(enum.StrEnum):
    """
    medium type
    """

    VIDEO = "video"
    IMAGE = "image"

    def visit(self, video: typing.Callable[[], T_Result], image: typing.Callable[[], T_Result]) -> T_Result:
        if self is MediumAttributesMediaType.VIDEO:
            return video()
        if self is MediumAttributesMediaType.IMAGE:
            return image()
