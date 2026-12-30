

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsVideoFilterWhitelistedProvidersItem(enum.StrEnum):
    UNKNOWN_VIDEO_PROVIDER = "UNKNOWN_VIDEO_PROVIDER"
    YOUTUBE = "YOUTUBE"
    YOUTUBE_TV = "YOUTUBE_TV"
    YOUTUBE_KIDS = "YOUTUBE_KIDS"

    def visit(
        self,
        unknown_video_provider: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        youtube_tv: typing.Callable[[], T_Result],
        youtube_kids: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsVideoFilterWhitelistedProvidersItem.UNKNOWN_VIDEO_PROVIDER:
            return unknown_video_provider()
        if self is AssistantApiSettingsVideoFilterWhitelistedProvidersItem.YOUTUBE:
            return youtube()
        if self is AssistantApiSettingsVideoFilterWhitelistedProvidersItem.YOUTUBE_TV:
            return youtube_tv()
        if self is AssistantApiSettingsVideoFilterWhitelistedProvidersItem.YOUTUBE_KIDS:
            return youtube_kids()
