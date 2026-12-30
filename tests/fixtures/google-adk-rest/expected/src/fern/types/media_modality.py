

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaModality(enum.StrEnum):
    """
    The modality that this token count applies to.
    """

    MODALITY_UNSPECIFIED = "MODALITY_UNSPECIFIED"
    TEXT = "TEXT"
    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    AUDIO = "AUDIO"
    DOCUMENT = "DOCUMENT"

    def visit(
        self,
        modality_unspecified: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        document: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediaModality.MODALITY_UNSPECIFIED:
            return modality_unspecified()
        if self is MediaModality.TEXT:
            return text()
        if self is MediaModality.IMAGE:
            return image()
        if self is MediaModality.VIDEO:
            return video()
        if self is MediaModality.AUDIO:
            return audio()
        if self is MediaModality.DOCUMENT:
            return document()
