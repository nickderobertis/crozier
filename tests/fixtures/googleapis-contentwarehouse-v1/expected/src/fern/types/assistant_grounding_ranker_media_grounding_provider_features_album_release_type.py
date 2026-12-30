

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType(enum.StrEnum):
    """
    Release type for an album container.
    """

    UNKNOWN = "UNKNOWN"
    ALBUM = "ALBUM"
    SINGLE = "SINGLE"
    EXTENDED_PLAY = "EXTENDED_PLAY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        album: typing.Callable[[], T_Result],
        single: typing.Callable[[], T_Result],
        extended_play: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType.UNKNOWN:
            return unknown()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType.ALBUM:
            return album()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType.SINGLE:
            return single()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType.EXTENDED_PLAY:
            return extended_play()
