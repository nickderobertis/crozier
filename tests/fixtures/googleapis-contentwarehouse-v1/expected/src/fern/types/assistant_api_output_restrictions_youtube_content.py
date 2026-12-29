

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiOutputRestrictionsYoutubeContent(enum.StrEnum):
    """
    The type of YouTube content which the device can output.
    """

    ALL_YOUTUBE_CONTENT = "ALL_YOUTUBE_CONTENT"
    NO_RESTRICTED_CONTENT = "NO_RESTRICTED_CONTENT"

    def visit(
        self, all_youtube_content: typing.Callable[[], T_Result], no_restricted_content: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantApiOutputRestrictionsYoutubeContent.ALL_YOUTUBE_CONTENT:
            return all_youtube_content()
        if self is AssistantApiOutputRestrictionsYoutubeContent.NO_RESTRICTED_CONTENT:
            return no_restricted_content()
