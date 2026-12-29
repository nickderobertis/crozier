

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TranscriptAvailability(enum.StrEnum):
    """
    Why a run's conversation is, or is not, readable from its checkpoint.

    A run's transcript lives only in the checkpoint, so an unread checkpoint
    yields an empty message list that is indistinguishable from a run that
    genuinely said nothing. This classification is what tells the two apart, and
    it exists so no reader has to infer loss from an empty list.

    ``NOT_YET_RECORDED`` is the only non-fault absence: the run has not been
    dispatched, so there is nothing to have lost. ``MISSING`` and ``UNREADABLE``
    are both faults and differ in whether the checkpoint is gone or merely
    unreachable right now.

    A run whose transcript was deliberately released under a retention policy
    would be a fourth, non-fault member. It is deliberately absent: no
    production seam prunes a checkpoint today, so every absence really is a
    fault, and a member with no producer would let a genuine loss be dismissed
    as intended.
    """

    AVAILABLE = "available"
    NOT_YET_RECORDED = "not_yet_recorded"
    MISSING = "missing"
    UNREADABLE = "unreadable"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        not_yet_recorded: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
        unreadable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TranscriptAvailability.AVAILABLE:
            return available()
        if self is TranscriptAvailability.NOT_YET_RECORDED:
            return not_yet_recorded()
        if self is TranscriptAvailability.MISSING:
            return missing()
        if self is TranscriptAvailability.UNREADABLE:
            return unreadable()
