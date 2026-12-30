

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier(enum.StrEnum):
    """
    Temporary ambiguity classifier signals.
    """

    UNKNOWN = "UNKNOWN"
    SONG_ALBUM_AMBIGUOUS = "SONG_ALBUM_AMBIGUOUS"
    NOT_AMBIGUOUS = "NOT_AMBIGUOUS"
    SINGLE_MEDIA_ITEM = "SINGLE_MEDIA_ITEM"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        song_album_ambiguous: typing.Callable[[], T_Result],
        not_ambiguous: typing.Callable[[], T_Result],
        single_media_item: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier.UNKNOWN:
            return unknown()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier.SONG_ALBUM_AMBIGUOUS:
            return song_album_ambiguous()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier.NOT_AMBIGUOUS:
            return not_ambiguous()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier.SINGLE_MEDIA_ITEM:
            return single_media_item()
