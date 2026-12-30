

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoNamePronunciationAudioMetadataAudioSource(enum.StrEnum):
    """
    Stored. Updated on pronunciation creates and updates.
    """

    SOURCE_UNSPECIFIED = "SOURCE_UNSPECIFIED"
    USER_GENERATED = "USER_GENERATED"

    def visit(
        self, source_unspecified: typing.Callable[[], T_Result], user_generated: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SocialGraphApiProtoNamePronunciationAudioMetadataAudioSource.SOURCE_UNSPECIFIED:
            return source_unspecified()
        if self is SocialGraphApiProtoNamePronunciationAudioMetadataAudioSource.USER_GENERATED:
            return user_generated()
