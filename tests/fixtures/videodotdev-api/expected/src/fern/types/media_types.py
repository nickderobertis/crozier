

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaTypes(enum.StrEnum):
    """
    Type of media
    """

    VIDEO = "video"
    AUDIO = "audio"
    IMAGE = "image"

    def visit(
        self,
        video: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediaTypes.VIDEO:
            return video()
        if self is MediaTypes.AUDIO:
            return audio()
        if self is MediaTypes.IMAGE:
            return image()
