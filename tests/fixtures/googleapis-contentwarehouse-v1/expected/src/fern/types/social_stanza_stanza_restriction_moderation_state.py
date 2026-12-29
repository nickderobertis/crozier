

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialStanzaStanzaRestrictionModerationState(enum.StrEnum):
    """
    The moderation state.
    """

    UNKNOWN_MODERATION_STATE = "UNKNOWN_MODERATION_STATE"
    NEW = "NEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    HOLD = "HOLD"

    def visit(
        self,
        unknown_moderation_state: typing.Callable[[], T_Result],
        new: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        hold: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialStanzaStanzaRestrictionModerationState.UNKNOWN_MODERATION_STATE:
            return unknown_moderation_state()
        if self is SocialStanzaStanzaRestrictionModerationState.NEW:
            return new()
        if self is SocialStanzaStanzaRestrictionModerationState.APPROVED:
            return approved()
        if self is SocialStanzaStanzaRestrictionModerationState.REJECTED:
            return rejected()
        if self is SocialStanzaStanzaRestrictionModerationState.HOLD:
            return hold()
