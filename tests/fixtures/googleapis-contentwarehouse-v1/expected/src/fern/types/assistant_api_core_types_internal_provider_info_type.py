

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesInternalProviderInfoType(enum.StrEnum):
    """
    Specifying which type of internal provider.
    """

    UNKNOWN_INTERNAL_PROVIDER_TYPE = "UNKNOWN_INTERNAL_PROVIDER_TYPE"
    AUDIO_PLAYER = "AUDIO_PLAYER"
    AUDIO_PLAYER_V2 = "AUDIO_PLAYER_V2"
    MEDIA_PLAYER = "MEDIA_PLAYER"
    MEDIA_PLAYER_IOS = "MEDIA_PLAYER_IOS"
    AUDIO_ONLY_PLAYER = "AUDIO_ONLY_PLAYER"
    NARRATED_WEB_MEDIA_PLAYER = "NARRATED_WEB_MEDIA_PLAYER"
    LIBASSISTANT_MEDIA_PLAYER = "LIBASSISTANT_MEDIA_PLAYER"
    LENS_PLAYER = "LENS_PLAYER"
    NEWS_PLAYER = "NEWS_PLAYER"

    def visit(
        self,
        unknown_internal_provider_type: typing.Callable[[], T_Result],
        audio_player: typing.Callable[[], T_Result],
        audio_player_v2: typing.Callable[[], T_Result],
        media_player: typing.Callable[[], T_Result],
        media_player_ios: typing.Callable[[], T_Result],
        audio_only_player: typing.Callable[[], T_Result],
        narrated_web_media_player: typing.Callable[[], T_Result],
        libassistant_media_player: typing.Callable[[], T_Result],
        lens_player: typing.Callable[[], T_Result],
        news_player: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesInternalProviderInfoType.UNKNOWN_INTERNAL_PROVIDER_TYPE:
            return unknown_internal_provider_type()
        if self is AssistantApiCoreTypesInternalProviderInfoType.AUDIO_PLAYER:
            return audio_player()
        if self is AssistantApiCoreTypesInternalProviderInfoType.AUDIO_PLAYER_V2:
            return audio_player_v2()
        if self is AssistantApiCoreTypesInternalProviderInfoType.MEDIA_PLAYER:
            return media_player()
        if self is AssistantApiCoreTypesInternalProviderInfoType.MEDIA_PLAYER_IOS:
            return media_player_ios()
        if self is AssistantApiCoreTypesInternalProviderInfoType.AUDIO_ONLY_PLAYER:
            return audio_only_player()
        if self is AssistantApiCoreTypesInternalProviderInfoType.NARRATED_WEB_MEDIA_PLAYER:
            return narrated_web_media_player()
        if self is AssistantApiCoreTypesInternalProviderInfoType.LIBASSISTANT_MEDIA_PLAYER:
            return libassistant_media_player()
        if self is AssistantApiCoreTypesInternalProviderInfoType.LENS_PLAYER:
            return lens_player()
        if self is AssistantApiCoreTypesInternalProviderInfoType.NEWS_PLAYER:
            return news_player()
