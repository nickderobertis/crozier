

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperEncodedThumbnailEncodingType(enum.StrEnum):
    """
    Image encoding type.
    """

    UNKNOWN = "UNKNOWN"
    JPEG = "JPEG"
    WEBP = "WEBP"
    PNG = "PNG"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        jpeg: typing.Callable[[], T_Result],
        webp: typing.Callable[[], T_Result],
        png: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperEncodedThumbnailEncodingType.UNKNOWN:
            return unknown()
        if self is DrishtiVesperEncodedThumbnailEncodingType.JPEG:
            return jpeg()
        if self is DrishtiVesperEncodedThumbnailEncodingType.WEBP:
            return webp()
        if self is DrishtiVesperEncodedThumbnailEncodingType.PNG:
            return png()
