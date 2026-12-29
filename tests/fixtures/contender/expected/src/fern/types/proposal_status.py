

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProposalStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    DECLINED = "declined"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProposalStatus.PENDING:
            return pending()
        if self is ProposalStatus.ACCEPTED:
            return accepted()
        if self is ProposalStatus.DECLINED:
            return declined()
