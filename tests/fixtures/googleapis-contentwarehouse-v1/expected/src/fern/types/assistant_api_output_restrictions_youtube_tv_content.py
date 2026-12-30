

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiOutputRestrictionsYoutubeTvContent(enum.StrEnum):
    """
    The type of YouTube TV content which the device can output.
    """

    ALL_YOUTUBE_TV_CONTENT = "ALL_YOUTUBE_TV_CONTENT"
    NO_RESTRICTED_YOUTUBE_TV_CONTENT = "NO_RESTRICTED_YOUTUBE_TV_CONTENT"

    def visit(
        self,
        all_youtube_tv_content: typing.Callable[[], T_Result],
        no_restricted_youtube_tv_content: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiOutputRestrictionsYoutubeTvContent.ALL_YOUTUBE_TV_CONTENT:
            return all_youtube_tv_content()
        if self is AssistantApiOutputRestrictionsYoutubeTvContent.NO_RESTRICTED_YOUTUBE_TV_CONTENT:
            return no_restricted_youtube_tv_content()
