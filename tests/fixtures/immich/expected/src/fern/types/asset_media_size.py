

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetMediaSize(enum.StrEnum):
    """
    Asset media size
    """

    ORIGINAL = "original"
    FULLSIZE = "fullsize"
    PREVIEW = "preview"
    THUMBNAIL = "thumbnail"

    def visit(
        self,
        original: typing.Callable[[], T_Result],
        fullsize: typing.Callable[[], T_Result],
        preview: typing.Callable[[], T_Result],
        thumbnail: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetMediaSize.ORIGINAL:
            return original()
        if self is AssetMediaSize.FULLSIZE:
            return fullsize()
        if self is AssetMediaSize.PREVIEW:
            return preview()
        if self is AssetMediaSize.THUMBNAIL:
            return thumbnail()
