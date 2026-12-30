

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MailV1MailState(enum.StrEnum):
    """
    MailState is the per-player state, derived at read from the mail document and
     the caller's claim row.
    """

    MAIL_STATE_UNSPECIFIED = "MAIL_STATE_UNSPECIFIED"
    MAIL_STATE_UNREAD = "MAIL_STATE_UNREAD"
    MAIL_STATE_READ = "MAIL_STATE_READ"
    MAIL_STATE_CLAIMED = "MAIL_STATE_CLAIMED"
    MAIL_STATE_EXPIRED = "MAIL_STATE_EXPIRED"
    MAIL_STATE_REVOKED = "MAIL_STATE_REVOKED"

    def visit(
        self,
        mail_state_unspecified: typing.Callable[[], T_Result],
        mail_state_unread: typing.Callable[[], T_Result],
        mail_state_read: typing.Callable[[], T_Result],
        mail_state_claimed: typing.Callable[[], T_Result],
        mail_state_expired: typing.Callable[[], T_Result],
        mail_state_revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MailV1MailState.MAIL_STATE_UNSPECIFIED:
            return mail_state_unspecified()
        if self is MailV1MailState.MAIL_STATE_UNREAD:
            return mail_state_unread()
        if self is MailV1MailState.MAIL_STATE_READ:
            return mail_state_read()
        if self is MailV1MailState.MAIL_STATE_CLAIMED:
            return mail_state_claimed()
        if self is MailV1MailState.MAIL_STATE_EXPIRED:
            return mail_state_expired()
        if self is MailV1MailState.MAIL_STATE_REVOKED:
            return mail_state_revoked()
