

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryFrameIdentifierPreviewFrameZeroVariantPreviewLength(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    THREE_SECONDS = "THREE_SECONDS"
    SIX_SECONDS = "SIX_SECONDS"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        three_seconds: typing.Callable[[], T_Result],
        six_seconds: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryFrameIdentifierPreviewFrameZeroVariantPreviewLength.UNSPECIFIED:
            return unspecified()
        if self is ImageRepositoryFrameIdentifierPreviewFrameZeroVariantPreviewLength.THREE_SECONDS:
            return three_seconds()
        if self is ImageRepositoryFrameIdentifierPreviewFrameZeroVariantPreviewLength.SIX_SECONDS:
            return six_seconds()
