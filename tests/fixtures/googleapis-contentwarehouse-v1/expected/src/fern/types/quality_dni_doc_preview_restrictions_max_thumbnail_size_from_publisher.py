

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher(enum.StrEnum):
    THUMBNAIL_UNSPECIFIED = "THUMBNAIL_UNSPECIFIED"
    NONE = "NONE"
    STANDARD = "STANDARD"
    LARGE = "LARGE"

    def visit(
        self,
        thumbnail_unspecified: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        standard: typing.Callable[[], T_Result],
        large: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher.THUMBNAIL_UNSPECIFIED:
            return thumbnail_unspecified()
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher.NONE:
            return none()
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher.STANDARD:
            return standard()
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher.LARGE:
            return large()
