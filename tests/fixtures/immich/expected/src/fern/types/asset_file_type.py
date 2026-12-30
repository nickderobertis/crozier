

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetFileType(enum.StrEnum):
    """
    Type of file
    """

    FULLSIZE = "fullsize"
    PREVIEW = "preview"
    THUMBNAIL = "thumbnail"
    SIDECAR = "sidecar"
    ENCODED_VIDEO = "encoded_video"

    def visit(
        self,
        fullsize: typing.Callable[[], T_Result],
        preview: typing.Callable[[], T_Result],
        thumbnail: typing.Callable[[], T_Result],
        sidecar: typing.Callable[[], T_Result],
        encoded_video: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetFileType.FULLSIZE:
            return fullsize()
        if self is AssetFileType.PREVIEW:
            return preview()
        if self is AssetFileType.THUMBNAIL:
            return thumbnail()
        if self is AssetFileType.SIDECAR:
            return sidecar()
        if self is AssetFileType.ENCODED_VIDEO:
            return encoded_video()
