

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisabledGroupCheckEmailMessage(enum.StrEnum):
    DIRECT_POST_EMAIL_SENDING_HAS_BEEN_REMOVED_EMAILS_ARE_NOW_SENT_BY_THE_SYSTEM_QUEUE_AFTER_APPROVAL = (
        "Direct post email sending has been removed. Emails are now sent by the system queue after approval."
    )

    def visit(
        self,
        direct_post_email_sending_has_been_removed_emails_are_now_sent_by_the_system_queue_after_approval: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is DisabledGroupCheckEmailMessage.DIRECT_POST_EMAIL_SENDING_HAS_BEEN_REMOVED_EMAILS_ARE_NOW_SENT_BY_THE_SYSTEM_QUEUE_AFTER_APPROVAL
        ):
            return direct_post_email_sending_has_been_removed_emails_are_now_sent_by_the_system_queue_after_approval()
