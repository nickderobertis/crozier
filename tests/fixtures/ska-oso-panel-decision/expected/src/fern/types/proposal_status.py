

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProposalStatus(enum.StrEnum):
    ACCEPTED = "accepted"
    DRAFT = "draft"
    REJECTED = "rejected"
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under review"
    WITHDRAWN = "withdrawn"

    def visit(
        self,
        accepted: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        under_review: typing.Callable[[], T_Result],
        withdrawn: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProposalStatus.ACCEPTED:
            return accepted()
        if self is ProposalStatus.DRAFT:
            return draft()
        if self is ProposalStatus.REJECTED:
            return rejected()
        if self is ProposalStatus.SUBMITTED:
            return submitted()
        if self is ProposalStatus.UNDER_REVIEW:
            return under_review()
        if self is ProposalStatus.WITHDRAWN:
            return withdrawn()
