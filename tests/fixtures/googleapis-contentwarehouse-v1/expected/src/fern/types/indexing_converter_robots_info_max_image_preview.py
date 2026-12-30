

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterRobotsInfoMaxImagePreview(enum.StrEnum):
    """
    Max image preview restriction applied to this data. A value of THUMBNAIL_UNSPECIFIED can be treated as though there is no restriction.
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
        if self is IndexingConverterRobotsInfoMaxImagePreview.THUMBNAIL_UNSPECIFIED:
            return thumbnail_unspecified()
        if self is IndexingConverterRobotsInfoMaxImagePreview.NONE:
            return none()
        if self is IndexingConverterRobotsInfoMaxImagePreview.STANDARD:
            return standard()
        if self is IndexingConverterRobotsInfoMaxImagePreview.LARGE:
            return large()
