

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiOutputRestrictionsYoutubeAutoplayRestriction(enum.StrEnum):
    """
    Whether YouTube autoplay is allowed for queries from the user to this device. See go/assistant-youtube-settings for details.
    """

    AUTOPLAY_RESTRICTION_UNSPECIFIED = "AUTOPLAY_RESTRICTION_UNSPECIFIED"
    AUTOPLAY_ALLOWED = "AUTOPLAY_ALLOWED"
    AUTOPLAY_DISABLED = "AUTOPLAY_DISABLED"

    def visit(
        self,
        autoplay_restriction_unspecified: typing.Callable[[], T_Result],
        autoplay_allowed: typing.Callable[[], T_Result],
        autoplay_disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiOutputRestrictionsYoutubeAutoplayRestriction.AUTOPLAY_RESTRICTION_UNSPECIFIED:
            return autoplay_restriction_unspecified()
        if self is AssistantApiOutputRestrictionsYoutubeAutoplayRestriction.AUTOPLAY_ALLOWED:
            return autoplay_allowed()
        if self is AssistantApiOutputRestrictionsYoutubeAutoplayRestriction.AUTOPLAY_DISABLED:
            return autoplay_disabled()
