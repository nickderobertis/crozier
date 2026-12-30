

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreMediaItemProtoMediaFormat(enum.StrEnum):
    MEDIA_FORMAT_UNSPECIFIED = "MEDIA_FORMAT_UNSPECIFIED"
    MEDIA_FORMAT_PHOTO = "MEDIA_FORMAT_PHOTO"

    def visit(
        self, media_format_unspecified: typing.Callable[[], T_Result], media_format_photo: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreMediaItemProtoMediaFormat.MEDIA_FORMAT_UNSPECIFIED:
            return media_format_unspecified()
        if self is GeostoreMediaItemProtoMediaFormat.MEDIA_FORMAT_PHOTO:
            return media_format_photo()
