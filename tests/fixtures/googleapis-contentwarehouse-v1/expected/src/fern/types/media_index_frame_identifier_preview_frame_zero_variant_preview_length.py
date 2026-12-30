

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaIndexFrameIdentifierPreviewFrameZeroVariantPreviewLength(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    THREE_SECONDS = "THREE_SECONDS"
    SIX_SECONDS = "SIX_SECONDS"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        three_seconds: typing.Callable[[], T_Result],
        six_seconds: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediaIndexFrameIdentifierPreviewFrameZeroVariantPreviewLength.UNSPECIFIED:
            return unspecified()
        if self is MediaIndexFrameIdentifierPreviewFrameZeroVariantPreviewLength.THREE_SECONDS:
            return three_seconds()
        if self is MediaIndexFrameIdentifierPreviewFrameZeroVariantPreviewLength.SIX_SECONDS:
            return six_seconds()
