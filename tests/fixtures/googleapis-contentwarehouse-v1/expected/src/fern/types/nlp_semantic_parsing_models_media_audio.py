

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_album_title import NlpSemanticParsingModelsMediaAlbumTitle
from .nlp_semantic_parsing_models_media_audio_score_type import NlpSemanticParsingModelsMediaAudioScoreType
from .nlp_semantic_parsing_models_media_audio_tag_item import NlpSemanticParsingModelsMediaAudioTagItem
from .nlp_semantic_parsing_models_media_book import NlpSemanticParsingModelsMediaBook
from .nlp_semantic_parsing_models_media_episode_constraint import NlpSemanticParsingModelsMediaEpisodeConstraint
from .nlp_semantic_parsing_models_media_game import NlpSemanticParsingModelsMediaGame
from .nlp_semantic_parsing_models_media_generic_music import NlpSemanticParsingModelsMediaGenericMusic
from .nlp_semantic_parsing_models_media_movie import NlpSemanticParsingModelsMediaMovie
from .nlp_semantic_parsing_models_media_music_artist import NlpSemanticParsingModelsMediaMusicArtist
from .nlp_semantic_parsing_models_media_music_genre import NlpSemanticParsingModelsMediaMusicGenre
from .nlp_semantic_parsing_models_media_music_playlist import NlpSemanticParsingModelsMediaMusicPlaylist
from .nlp_semantic_parsing_models_media_news_topic import NlpSemanticParsingModelsMediaNewsTopic
from .nlp_semantic_parsing_models_media_podcast import NlpSemanticParsingModelsMediaPodcast
from .nlp_semantic_parsing_models_media_radio import NlpSemanticParsingModelsMediaRadio
from .nlp_semantic_parsing_models_media_radio_network import NlpSemanticParsingModelsMediaRadioNetwork
from .nlp_semantic_parsing_models_media_season_constraint import NlpSemanticParsingModelsMediaSeasonConstraint
from .nlp_semantic_parsing_models_media_song import NlpSemanticParsingModelsMediaSong
from .nlp_semantic_parsing_models_media_tv_show import NlpSemanticParsingModelsMediaTvShow


class NlpSemanticParsingModelsMediaAudio(UniversalBaseModel):
    """
    Represents a music recording (usually a song). Each populated field can be thought of as additional constraint about the song's identity. For instance, if no fields are set, then this represents "some song." If only the music_artist is set, then it represents "some song by the specified music_artist." Inspired (but not strictly adhered to) http://schema.org/MusicRecording Next ID: 22
    """

    album: typing.Optional[NlpSemanticParsingModelsMediaAlbumTitle] = None
    artist: typing.Optional[NlpSemanticParsingModelsMediaMusicArtist] = None
    book: typing.Optional[NlpSemanticParsingModelsMediaBook] = pydantic.Field(default=None)
    """
    Like an audio book. "Listen to (moby dick) audiobook"
    """

    date_time: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeDateTime"],
        FieldMetadata(alias="dateTime"),
        pydantic.Field(
            alias="dateTime", description='A date time constraint for audio entity, for example, "jazz station 1980".'
        ),
    ] = None
    """
    A date time constraint for audio entity, for example, "jazz station 1980".
    """

    episode_constraint: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsMediaEpisodeConstraint]],
        FieldMetadata(alias="episodeConstraint"),
        pydantic.Field(
            alias="episodeConstraint",
            description='Constraining the query to some detail about the episode. Example: "listen to episode (13) of this american life with (mike birbiglia)" would have the 2 constraints in parens.',
        ),
    ] = None
    """
    Constraining the query to some detail about the episode. Example: "listen to episode (13) of this american life with (mike birbiglia)" would have the 2 constraints in parens.
    """

    game: typing.Optional[NlpSemanticParsingModelsMediaGame] = pydantic.Field(default=None)
    """
    Soundtrack or theme song (see score_type param that indicates whether the user refers to a soundtrack or a theme song) of the game. "Play soundtrack from (Deus Ex Human Revolution)".
    """

    generic_music: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaGenericMusic],
        FieldMetadata(alias="genericMusic"),
        pydantic.Field(alias="genericMusic"),
    ] = None
    genre: typing.Optional[NlpSemanticParsingModelsMediaMusicGenre] = None
    movie: typing.Optional[NlpSemanticParsingModelsMediaMovie] = pydantic.Field(default=None)
    """
    Soundtrack or theme song (see score_type param that indicates whether the user refers to a soundtrack or a theme song) of the movie. E.g. "Play (Let It Go) from (Disney's Frozen)"
    """

    news_topic: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaNewsTopic],
        FieldMetadata(alias="newsTopic"),
        pydantic.Field(alias="newsTopic", description='News topic. "Listen to news about (Ukraine)"'),
    ] = None
    """
    News topic. "Listen to news about (Ukraine)"
    """

    no_explicit_audio: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="noExplicitAudio"),
        pydantic.Field(
            alias="noExplicitAudio",
            description='True when the query does not contains an explict audio name. E.g. When user says "play" or "listen to".',
        ),
    ] = None
    """
    True when the query does not contains an explict audio name. E.g. When user says "play" or "listen to".
    """

    playlist: typing.Optional[NlpSemanticParsingModelsMediaMusicPlaylist] = None
    podcast: typing.Optional[NlpSemanticParsingModelsMediaPodcast] = pydantic.Field(default=None)
    """
    Podcast feeds. "Listen to (This American Life)"
    """

    radio: typing.Optional[NlpSemanticParsingModelsMediaRadio] = None
    radio_network: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaRadioNetwork],
        FieldMetadata(alias="radioNetwork"),
        pydantic.Field(alias="radioNetwork", description='E.g. "play NPR radio", "Play BBC radio".'),
    ] = None
    """
    E.g. "play NPR radio", "Play BBC radio".
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(
            alias="rawText",
            description='The query for backends to use in search. e.g. for an user query of "play kids song video on tv" from assistant, this field would be "kids song". Note: there is no guarantee this field is populated; when it is not, backends should fall back to "raw_text" fields in song, artist, album etc.',
        ),
    ] = None
    """
    The query for backends to use in search. e.g. for an user query of "play kids song video on tv" from assistant, this field would be "kids song". Note: there is no guarantee this field is populated; when it is not, backends should fall back to "raw_text" fields in song, artist, album etc.
    """

    score_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaAudioScoreType],
        FieldMetadata(alias="scoreType"),
        pydantic.Field(
            alias="scoreType",
            description="If any of movie, game or tv show fields is populated this field indicates specific score type requested in the query. E.g. for [play soundtrack from frozen] this field is SOUNDTRACK, for [play frozen song] this field is THEME_SONG.",
        ),
    ] = None
    """
    If any of movie, game or tv show fields is populated this field indicates specific score type requested in the query. E.g. for [play soundtrack from frozen] this field is SOUNDTRACK, for [play frozen song] this field is THEME_SONG.
    """

    season_constraint: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaSeasonConstraint],
        FieldMetadata(alias="seasonConstraint"),
        pydantic.Field(
            alias="seasonConstraint",
            description='Constraining the query to some detail about the season. Example: "listen to season 2 of serial"',
        ),
    ] = None
    """
    Constraining the query to some detail about the season. Example: "listen to season 2 of serial"
    """

    song: typing.Optional[NlpSemanticParsingModelsMediaSong] = None
    tag: typing.Optional[typing.List[NlpSemanticParsingModelsMediaAudioTagItem]] = pydantic.Field(default=None)
    """
    Optional tags associated with how the media entity should be played. For example, this can be set to SEED_RADIO to signify that the user wants to play a radio station seeded by the entity.
    """

    tv_show: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaTvShow],
        FieldMetadata(alias="tvShow"),
        pydantic.Field(
            alias="tvShow",
            description='Soundtrack or theme song (see score_type param that indicates whether the user refers to a soundtrack or a theme song) of the tv show. E.g. "Play soundtrack from (Friends)".',
        ),
    ] = None
    """
    Soundtrack or theme song (see score_type param that indicates whether the user refers to a soundtrack or a theme song) of the tv show. E.g. "Play soundtrack from (Friends)".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_datetime_absolute_date_time import NlpSemanticParsingDatetimeAbsoluteDateTime
from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime

update_forward_refs(
    NlpSemanticParsingModelsMediaAudio,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
