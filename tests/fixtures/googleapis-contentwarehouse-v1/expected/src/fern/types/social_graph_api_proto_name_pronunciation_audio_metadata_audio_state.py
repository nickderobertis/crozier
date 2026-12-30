

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoNamePronunciationAudioMetadataAudioState(enum.StrEnum):
    """
    Stored.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    ENABLED = "ENABLED"
    DISABLED_FOR_NAME_CHANGE = "DISABLED_FOR_NAME_CHANGE"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        enabled: typing.Callable[[], T_Result],
        disabled_for_name_change: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoNamePronunciationAudioMetadataAudioState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is SocialGraphApiProtoNamePronunciationAudioMetadataAudioState.ENABLED:
            return enabled()
        if self is SocialGraphApiProtoNamePronunciationAudioMetadataAudioState.DISABLED_FOR_NAME_CHANGE:
            return disabled_for_name_change()
