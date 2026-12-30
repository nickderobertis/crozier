

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerMediaGroundingProviderFeaturesType(enum.StrEnum):
    """
    Type of the media item.
    """

    UNKNOWN = "UNKNOWN"
    TRACK = "TRACK"
    ALBUM = "ALBUM"
    ARTIST = "ARTIST"
    PLAYLIST = "PLAYLIST"
    EPISODE = "EPISODE"
    MOVIE = "MOVIE"
    PHOTO = "PHOTO"
    TV_SHOW_EPISODE = "TV_SHOW_EPISODE"
    MUSIC_GENRE = "MUSIC_GENRE"
    MUSIC_STATION = "MUSIC_STATION"
    AUDIO_BOOK = "AUDIO_BOOK"
    CHAPTER = "CHAPTER"
    RADIO_STATION = "RADIO_STATION"
    MUSIC_MIX = "MUSIC_MIX"
    SPORTS_EVENT = "SPORTS_EVENT"
    TV_CHANNEL = "TV_CHANNEL"
    VIDEO = "VIDEO"
    VIDEO_RECOMMENDED_PLAYLIST = "VIDEO_RECOMMENDED_PLAYLIST"
    YOUTUBE_CHANNEL = "YOUTUBE_CHANNEL"
    YOUTUBE_VIDEO_PLAYLIST = "YOUTUBE_VIDEO_PLAYLIST"
    TV_SHOW = "TV_SHOW"
    NEWS = "NEWS"
    NARRATED_WEB = "NARRATED_WEB"
    NEWS_CALL_TO_ACTION = "NEWS_CALL_TO_ACTION"
    NEWS_OVERVIEW = "NEWS_OVERVIEW"
    AUDIO_STORY = "AUDIO_STORY"
    PODCAST_SERIES = "PODCAST_SERIES"
    PODCAST_EPISODE = "PODCAST_EPISODE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        track: typing.Callable[[], T_Result],
        album: typing.Callable[[], T_Result],
        artist: typing.Callable[[], T_Result],
        playlist: typing.Callable[[], T_Result],
        episode: typing.Callable[[], T_Result],
        movie: typing.Callable[[], T_Result],
        photo: typing.Callable[[], T_Result],
        tv_show_episode: typing.Callable[[], T_Result],
        music_genre: typing.Callable[[], T_Result],
        music_station: typing.Callable[[], T_Result],
        audio_book: typing.Callable[[], T_Result],
        chapter: typing.Callable[[], T_Result],
        radio_station: typing.Callable[[], T_Result],
        music_mix: typing.Callable[[], T_Result],
        sports_event: typing.Callable[[], T_Result],
        tv_channel: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        video_recommended_playlist: typing.Callable[[], T_Result],
        youtube_channel: typing.Callable[[], T_Result],
        youtube_video_playlist: typing.Callable[[], T_Result],
        tv_show: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        narrated_web: typing.Callable[[], T_Result],
        news_call_to_action: typing.Callable[[], T_Result],
        news_overview: typing.Callable[[], T_Result],
        audio_story: typing.Callable[[], T_Result],
        podcast_series: typing.Callable[[], T_Result],
        podcast_episode: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.UNKNOWN:
            return unknown()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.TRACK:
            return track()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.ALBUM:
            return album()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.ARTIST:
            return artist()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.PLAYLIST:
            return playlist()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.EPISODE:
            return episode()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.MOVIE:
            return movie()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.PHOTO:
            return photo()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.TV_SHOW_EPISODE:
            return tv_show_episode()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.MUSIC_GENRE:
            return music_genre()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.MUSIC_STATION:
            return music_station()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.AUDIO_BOOK:
            return audio_book()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.CHAPTER:
            return chapter()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.RADIO_STATION:
            return radio_station()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.MUSIC_MIX:
            return music_mix()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.SPORTS_EVENT:
            return sports_event()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.TV_CHANNEL:
            return tv_channel()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.VIDEO:
            return video()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.VIDEO_RECOMMENDED_PLAYLIST:
            return video_recommended_playlist()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.YOUTUBE_CHANNEL:
            return youtube_channel()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.YOUTUBE_VIDEO_PLAYLIST:
            return youtube_video_playlist()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.TV_SHOW:
            return tv_show()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.NEWS:
            return news()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.NARRATED_WEB:
            return narrated_web()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.NEWS_CALL_TO_ACTION:
            return news_call_to_action()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.NEWS_OVERVIEW:
            return news_overview()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.AUDIO_STORY:
            return audio_story()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.PODCAST_SERIES:
            return podcast_series()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesType.PODCAST_EPISODE:
            return podcast_episode()
