

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageFormat(enum.StrEnum):
    """
    Image format
    """

    JPEG = "jpeg"
    WEBP = "webp"

    def visit(self, jpeg: typing.Callable[[], T_Result], webp: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImageFormat.JPEG:
            return jpeg()
        if self is ImageFormat.WEBP:
            return webp()
