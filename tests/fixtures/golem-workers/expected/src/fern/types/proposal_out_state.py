

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProposalOutState(enum.StrEnum):
    INITIAL = "Initial"
    DRAFT = "Draft"
    REJECTED = "Rejected"
    ACCEPTED = "Accepted"
    EXPIRED = "Expired"

    def visit(
        self,
        initial: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProposalOutState.INITIAL:
            return initial()
        if self is ProposalOutState.DRAFT:
            return draft()
        if self is ProposalOutState.REJECTED:
            return rejected()
        if self is ProposalOutState.ACCEPTED:
            return accepted()
        if self is ProposalOutState.EXPIRED:
            return expired()
