

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialStanzaStanzaRestrictionAppealState(enum.StrEnum):
    """
    The appeal state.
    """

    UNKNOWN_APPEAL_STATE = "UNKNOWN_APPEAL_STATE"
    APPEALED = "APPEALED"
    APPEAL_REJECTED = "APPEAL_REJECTED"
    APPEAL_APPROVED = "APPEAL_APPROVED"

    def visit(
        self,
        unknown_appeal_state: typing.Callable[[], T_Result],
        appealed: typing.Callable[[], T_Result],
        appeal_rejected: typing.Callable[[], T_Result],
        appeal_approved: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialStanzaStanzaRestrictionAppealState.UNKNOWN_APPEAL_STATE:
            return unknown_appeal_state()
        if self is SocialStanzaStanzaRestrictionAppealState.APPEALED:
            return appealed()
        if self is SocialStanzaStanzaRestrictionAppealState.APPEAL_REJECTED:
            return appeal_rejected()
        if self is SocialStanzaStanzaRestrictionAppealState.APPEAL_APPROVED:
            return appeal_approved()
