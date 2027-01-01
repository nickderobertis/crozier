

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaEntityResponseContentType(enum.StrEnum):
    """
    Media type
    """

    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    ANIMATION = "ANIMATION"
    THREE_D = "THREE_D"
    TEXT = "TEXT"
    GIF = "GIF"
    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    SVG = "SVG"
    AUDIO = "AUDIO"

    def visit(
        self,
        image: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        animation: typing.Callable[[], T_Result],
        three_d: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        gif: typing.Callable[[], T_Result],
        unknown_type: typing.Callable[[], T_Result],
        svg: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediaEntityResponseContentType.IMAGE:
            return image()
        if self is MediaEntityResponseContentType.VIDEO:
            return video()
        if self is MediaEntityResponseContentType.ANIMATION:
            return animation()
        if self is MediaEntityResponseContentType.THREE_D:
            return three_d()
        if self is MediaEntityResponseContentType.TEXT:
            return text()
        if self is MediaEntityResponseContentType.GIF:
            return gif()
        if self is MediaEntityResponseContentType.UNKNOWN_TYPE:
            return unknown_type()
        if self is MediaEntityResponseContentType.SVG:
            return svg()
        if self is MediaEntityResponseContentType.AUDIO:
            return audio()
