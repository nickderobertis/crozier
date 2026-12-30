

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaMediaAnnotationContentType(enum.StrEnum):
    """
    Type of the media content. This field is not always populated, but only when this annotation is used to represent an individual media item, e.g., when it is the value of an intent argument storing a media object to play.
    """

    MEDIA_CONTENT_TYPE_UNSPECIFIED = "MEDIA_CONTENT_TYPE_UNSPECIFIED"
    MUSIC_TRACK = "MUSIC_TRACK"
    MUSIC_ARTIST = "MUSIC_ARTIST"
    MUSIC_ALBUM = "MUSIC_ALBUM"
    PUBLIC_PLAYLIST = "PUBLIC_PLAYLIST"
    PERSONAL_PLAYLIST = "PERSONAL_PLAYLIST"
    MUSIC_PERSONALIZED_MIX = "MUSIC_PERSONALIZED_MIX"
    MUSIC_GENRE_MIX = "MUSIC_GENRE_MIX"
    MUSIC_SEED_RADIO = "MUSIC_SEED_RADIO"
    MUSIC_STATION = "MUSIC_STATION"
    RADIO_STATION = "RADIO_STATION"
    RADIO_NETWORK = "RADIO_NETWORK"
    PODCAST_SERIES = "PODCAST_SERIES"
    PODCAST_GENERIC = "PODCAST_GENERIC"
    PODCAST_GENRE = "PODCAST_GENRE"
    PODCAST_TOPIC = "PODCAST_TOPIC"
    PODCAST_RESUME = "PODCAST_RESUME"
    PODCAST_EPISODE = "PODCAST_EPISODE"
    VIDEO = "VIDEO"
    MUSIC_VIDEO = "MUSIC_VIDEO"
    VIDEO_RECOMMENDED_PLAYLIST = "VIDEO_RECOMMENDED_PLAYLIST"
    MUSIC_VIDEO_PERSONALIZED_PLAYLIST = "MUSIC_VIDEO_PERSONALIZED_PLAYLIST"
    TV_SHOW = "TV_SHOW"
    TV_SHOW_SEASON = "TV_SHOW_SEASON"
    TV_SHOW_EPISODE = "TV_SHOW_EPISODE"
    MOVIE = "MOVIE"
    YOUTUBE_CHANNEL = "YOUTUBE_CHANNEL"
    TV_CHANNEL = "TV_CHANNEL"
    SPORTS_TEAM_GAME = "SPORTS_TEAM_GAME"
    AUDIO_BOOK = "AUDIO_BOOK"
    AUDIO_STORY = "AUDIO_STORY"
    YOUTUBE_VIDEO_PLAYLIST = "YOUTUBE_VIDEO_PLAYLIST"
    TV_ARTIST = "TV_ARTIST"
    NEWS = "NEWS"
    VIDEO_GAME = "VIDEO_GAME"
    DIRECTOR = "DIRECTOR"
    ACTOR = "ACTOR"
    MOVIE_SERIES = "MOVIE_SERIES"
    APP = "APP"

    def visit(
        self,
        media_content_type_unspecified: typing.Callable[[], T_Result],
        music_track: typing.Callable[[], T_Result],
        music_artist: typing.Callable[[], T_Result],
        music_album: typing.Callable[[], T_Result],
        public_playlist: typing.Callable[[], T_Result],
        personal_playlist: typing.Callable[[], T_Result],
        music_personalized_mix: typing.Callable[[], T_Result],
        music_genre_mix: typing.Callable[[], T_Result],
        music_seed_radio: typing.Callable[[], T_Result],
        music_station: typing.Callable[[], T_Result],
        radio_station: typing.Callable[[], T_Result],
        radio_network: typing.Callable[[], T_Result],
        podcast_series: typing.Callable[[], T_Result],
        podcast_generic: typing.Callable[[], T_Result],
        podcast_genre: typing.Callable[[], T_Result],
        podcast_topic: typing.Callable[[], T_Result],
        podcast_resume: typing.Callable[[], T_Result],
        podcast_episode: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        music_video: typing.Callable[[], T_Result],
        video_recommended_playlist: typing.Callable[[], T_Result],
        music_video_personalized_playlist: typing.Callable[[], T_Result],
        tv_show: typing.Callable[[], T_Result],
        tv_show_season: typing.Callable[[], T_Result],
        tv_show_episode: typing.Callable[[], T_Result],
        movie: typing.Callable[[], T_Result],
        youtube_channel: typing.Callable[[], T_Result],
        tv_channel: typing.Callable[[], T_Result],
        sports_team_game: typing.Callable[[], T_Result],
        audio_book: typing.Callable[[], T_Result],
        audio_story: typing.Callable[[], T_Result],
        youtube_video_playlist: typing.Callable[[], T_Result],
        tv_artist: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        video_game: typing.Callable[[], T_Result],
        director: typing.Callable[[], T_Result],
        actor: typing.Callable[[], T_Result],
        movie_series: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MEDIA_CONTENT_TYPE_UNSPECIFIED:
            return media_content_type_unspecified()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_TRACK:
            return music_track()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_ARTIST:
            return music_artist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_ALBUM:
            return music_album()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PUBLIC_PLAYLIST:
            return public_playlist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PERSONAL_PLAYLIST:
            return personal_playlist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_PERSONALIZED_MIX:
            return music_personalized_mix()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_GENRE_MIX:
            return music_genre_mix()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_SEED_RADIO:
            return music_seed_radio()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_STATION:
            return music_station()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.RADIO_STATION:
            return radio_station()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.RADIO_NETWORK:
            return radio_network()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PODCAST_SERIES:
            return podcast_series()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PODCAST_GENERIC:
            return podcast_generic()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PODCAST_GENRE:
            return podcast_genre()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PODCAST_TOPIC:
            return podcast_topic()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PODCAST_RESUME:
            return podcast_resume()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.PODCAST_EPISODE:
            return podcast_episode()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.VIDEO:
            return video()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_VIDEO:
            return music_video()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.VIDEO_RECOMMENDED_PLAYLIST:
            return video_recommended_playlist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MUSIC_VIDEO_PERSONALIZED_PLAYLIST:
            return music_video_personalized_playlist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.TV_SHOW:
            return tv_show()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.TV_SHOW_SEASON:
            return tv_show_season()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.TV_SHOW_EPISODE:
            return tv_show_episode()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MOVIE:
            return movie()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.YOUTUBE_CHANNEL:
            return youtube_channel()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.TV_CHANNEL:
            return tv_channel()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.SPORTS_TEAM_GAME:
            return sports_team_game()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.AUDIO_BOOK:
            return audio_book()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.AUDIO_STORY:
            return audio_story()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.YOUTUBE_VIDEO_PLAYLIST:
            return youtube_video_playlist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.TV_ARTIST:
            return tv_artist()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.NEWS:
            return news()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.VIDEO_GAME:
            return video_game()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.DIRECTOR:
            return director()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.ACTOR:
            return actor()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.MOVIE_SERIES:
            return movie_series()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationContentType.APP:
            return app()
