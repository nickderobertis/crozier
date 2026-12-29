

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReviewerStatus(enum.StrEnum):
    ACCEPTED = "Accepted"
    DECLINED = "Declined"
    PENDING = "Pending"

    def visit(
        self,
        accepted: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReviewerStatus.ACCEPTED:
            return accepted()
        if self is ReviewerStatus.DECLINED:
            return declined()
        if self is ReviewerStatus.PENDING:
            return pending()
