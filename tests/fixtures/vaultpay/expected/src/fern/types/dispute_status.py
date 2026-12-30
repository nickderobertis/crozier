

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeStatus(enum.StrEnum):
    NEEDS_RESPONSE = "needs_response"
    UNDER_REVIEW = "under_review"
    WON = "won"
    LOST = "lost"
    ACCEPTED = "accepted"

    def visit(
        self,
        needs_response: typing.Callable[[], T_Result],
        under_review: typing.Callable[[], T_Result],
        won: typing.Callable[[], T_Result],
        lost: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeStatus.NEEDS_RESPONSE:
            return needs_response()
        if self is DisputeStatus.UNDER_REVIEW:
            return under_review()
        if self is DisputeStatus.WON:
            return won()
        if self is DisputeStatus.LOST:
            return lost()
        if self is DisputeStatus.ACCEPTED:
            return accepted()
