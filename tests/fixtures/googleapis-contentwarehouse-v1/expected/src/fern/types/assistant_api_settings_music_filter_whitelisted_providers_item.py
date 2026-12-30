

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsMusicFilterWhitelistedProvidersItem(enum.StrEnum):
    UNKNOWN_MUSIC_PROVIDER = "UNKNOWN_MUSIC_PROVIDER"
    YOUTUBE_MUSIC = "YOUTUBE_MUSIC"
    GOOGLE_PLAY_MUSIC = "GOOGLE_PLAY_MUSIC"
    SPOTIFY = "SPOTIFY"
    APPLE_MUSIC = "APPLE_MUSIC"
    PANDORA = "PANDORA"

    def visit(
        self,
        unknown_music_provider: typing.Callable[[], T_Result],
        youtube_music: typing.Callable[[], T_Result],
        google_play_music: typing.Callable[[], T_Result],
        spotify: typing.Callable[[], T_Result],
        apple_music: typing.Callable[[], T_Result],
        pandora: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsMusicFilterWhitelistedProvidersItem.UNKNOWN_MUSIC_PROVIDER:
            return unknown_music_provider()
        if self is AssistantApiSettingsMusicFilterWhitelistedProvidersItem.YOUTUBE_MUSIC:
            return youtube_music()
        if self is AssistantApiSettingsMusicFilterWhitelistedProvidersItem.GOOGLE_PLAY_MUSIC:
            return google_play_music()
        if self is AssistantApiSettingsMusicFilterWhitelistedProvidersItem.SPOTIFY:
            return spotify()
        if self is AssistantApiSettingsMusicFilterWhitelistedProvidersItem.APPLE_MUSIC:
            return apple_music()
        if self is AssistantApiSettingsMusicFilterWhitelistedProvidersItem.PANDORA:
            return pandora()
