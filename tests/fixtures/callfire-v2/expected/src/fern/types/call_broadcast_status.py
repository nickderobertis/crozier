

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallBroadcastStatus(enum.StrEnum):
    """
    A status of a broadcast (read only). SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived
    """

    TEST = "TEST"
    SETUP = "SETUP"
    START_PENDING = "START_PENDING"
    RUNNING = "RUNNING"
    SCHEDULED = "SCHEDULED"
    STOPPED = "STOPPED"
    SUSPENDED = "SUSPENDED"
    FINISHED = "FINISHED"
    ARCHIVED = "ARCHIVED"
    VALIDATING_START = "VALIDATING_START"
    VALIDATING_EMAIL = "VALIDATING_EMAIL"
    BLOCKED_SUSPICIOUS = "BLOCKED_SUSPICIOUS"
    DECLINED = "DECLINED"
    APPROVED = "APPROVED"

    def visit(
        self,
        test: typing.Callable[[], T_Result],
        setup: typing.Callable[[], T_Result],
        start_pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        finished: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        validating_start: typing.Callable[[], T_Result],
        validating_email: typing.Callable[[], T_Result],
        blocked_suspicious: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CallBroadcastStatus.TEST:
            return test()
        if self is CallBroadcastStatus.SETUP:
            return setup()
        if self is CallBroadcastStatus.START_PENDING:
            return start_pending()
        if self is CallBroadcastStatus.RUNNING:
            return running()
        if self is CallBroadcastStatus.SCHEDULED:
            return scheduled()
        if self is CallBroadcastStatus.STOPPED:
            return stopped()
        if self is CallBroadcastStatus.SUSPENDED:
            return suspended()
        if self is CallBroadcastStatus.FINISHED:
            return finished()
        if self is CallBroadcastStatus.ARCHIVED:
            return archived()
        if self is CallBroadcastStatus.VALIDATING_START:
            return validating_start()
        if self is CallBroadcastStatus.VALIDATING_EMAIL:
            return validating_email()
        if self is CallBroadcastStatus.BLOCKED_SUSPICIOUS:
            return blocked_suspicious()
        if self is CallBroadcastStatus.DECLINED:
            return declined()
        if self is CallBroadcastStatus.APPROVED:
            return approved()
