

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDniDocPreviewRestrictionsMaxThumbnailSize(enum.StrEnum):
    """
    The max thumbnail size allowed. Based on document markup Default value NONE is the strictest restriction, to avoid violating mistakenly. If not set, there is no thumbnail policy to enforce.
    """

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
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSize.THUMBNAIL_UNSPECIFIED:
            return thumbnail_unspecified()
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSize.NONE:
            return none()
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSize.STANDARD:
            return standard()
        if self is QualityDniDocPreviewRestrictionsMaxThumbnailSize.LARGE:
            return large()
