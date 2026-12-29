

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaGenericMusicType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    MUSIC = "MUSIC"
    LIBRARY = "LIBRARY"
    PROVIDER_SPECIFIC = "PROVIDER_SPECIFIC"
    PLAY_PROVIDER = "PLAY_PROVIDER"
    RESUME_PROVIDER = "RESUME_PROVIDER"
    NEW_MUSIC = "NEW_MUSIC"
    STREAM = "STREAM"
    HISTORY = "HISTORY"
    POSTS = "POSTS"
    LIKES = "LIKES"
    TRACKS = "TRACKS"
    ALBUMS = "ALBUMS"
    ARTISTS = "ARTISTS"
    THUMBPRINT_RADIO = "THUMBPRINT_RADIO"
    SOMETHING_ELSE = "SOMETHING_ELSE"
    FLOW = "FLOW"
    SHUFFLE_RADIO = "SHUFFLE_RADIO"
    PLAYLISTS = "PLAYLISTS"
    RECENTLY_PLAYED = "RECENTLY_PLAYED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        music: typing.Callable[[], T_Result],
        library: typing.Callable[[], T_Result],
        provider_specific: typing.Callable[[], T_Result],
        play_provider: typing.Callable[[], T_Result],
        resume_provider: typing.Callable[[], T_Result],
        new_music: typing.Callable[[], T_Result],
        stream: typing.Callable[[], T_Result],
        history: typing.Callable[[], T_Result],
        posts: typing.Callable[[], T_Result],
        likes: typing.Callable[[], T_Result],
        tracks: typing.Callable[[], T_Result],
        albums: typing.Callable[[], T_Result],
        artists: typing.Callable[[], T_Result],
        thumbprint_radio: typing.Callable[[], T_Result],
        something_else: typing.Callable[[], T_Result],
        flow: typing.Callable[[], T_Result],
        shuffle_radio: typing.Callable[[], T_Result],
        playlists: typing.Callable[[], T_Result],
        recently_played: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaGenericMusicType.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.MUSIC:
            return music()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.LIBRARY:
            return library()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.PROVIDER_SPECIFIC:
            return provider_specific()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.PLAY_PROVIDER:
            return play_provider()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.RESUME_PROVIDER:
            return resume_provider()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.NEW_MUSIC:
            return new_music()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.STREAM:
            return stream()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.HISTORY:
            return history()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.POSTS:
            return posts()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.LIKES:
            return likes()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.TRACKS:
            return tracks()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.ALBUMS:
            return albums()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.ARTISTS:
            return artists()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.THUMBPRINT_RADIO:
            return thumbprint_radio()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.SOMETHING_ELSE:
            return something_else()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.FLOW:
            return flow()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.SHUFFLE_RADIO:
            return shuffle_radio()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.PLAYLISTS:
            return playlists()
        if self is NlpSemanticParsingModelsMediaGenericMusicType.RECENTLY_PLAYED:
            return recently_played()
