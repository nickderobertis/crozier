

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeCommentsApiCommentModeratedRestrictionStatus(enum.StrEnum):
    """
    Required. For moderated restriction on comment and live chat but not issued by Automod, the field should be always set to ACTIVE. For Automod moderation on live chat, the restriction is active as long as one of the HOLD decisions is enforced. Can only be changed by upcoming QPS threshold configuration changes and backfills.
    """

    STATUS_UNSPECIFIED = "STATUS_UNSPECIFIED"
    ACTIVE = "ACTIVE"
    DORMANT = "DORMANT"

    def visit(
        self,
        status_unspecified: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        dormant: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeCommentsApiCommentModeratedRestrictionStatus.STATUS_UNSPECIFIED:
            return status_unspecified()
        if self is YoutubeCommentsApiCommentModeratedRestrictionStatus.ACTIVE:
            return active()
        if self is YoutubeCommentsApiCommentModeratedRestrictionStatus.DORMANT:
            return dormant()
