

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PartMediaResolutionLevel(enum.StrEnum):
    """
    The tokenization quality used for given media.
    """

    MEDIA_RESOLUTION_UNSPECIFIED = "MEDIA_RESOLUTION_UNSPECIFIED"
    MEDIA_RESOLUTION_LOW = "MEDIA_RESOLUTION_LOW"
    MEDIA_RESOLUTION_MEDIUM = "MEDIA_RESOLUTION_MEDIUM"
    MEDIA_RESOLUTION_HIGH = "MEDIA_RESOLUTION_HIGH"
    MEDIA_RESOLUTION_ULTRA_HIGH = "MEDIA_RESOLUTION_ULTRA_HIGH"

    def visit(
        self,
        media_resolution_unspecified: typing.Callable[[], T_Result],
        media_resolution_low: typing.Callable[[], T_Result],
        media_resolution_medium: typing.Callable[[], T_Result],
        media_resolution_high: typing.Callable[[], T_Result],
        media_resolution_ultra_high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PartMediaResolutionLevel.MEDIA_RESOLUTION_UNSPECIFIED:
            return media_resolution_unspecified()
        if self is PartMediaResolutionLevel.MEDIA_RESOLUTION_LOW:
            return media_resolution_low()
        if self is PartMediaResolutionLevel.MEDIA_RESOLUTION_MEDIUM:
            return media_resolution_medium()
        if self is PartMediaResolutionLevel.MEDIA_RESOLUTION_HIGH:
            return media_resolution_high()
        if self is PartMediaResolutionLevel.MEDIA_RESOLUTION_ULTRA_HIGH:
            return media_resolution_ultra_high()
