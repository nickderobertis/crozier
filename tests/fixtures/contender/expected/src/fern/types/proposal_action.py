

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProposalAction(enum.StrEnum):
    ACCEPT = "accept"
    DECLINE = "decline"
    EDIT = "edit"

    def visit(
        self,
        accept: typing.Callable[[], T_Result],
        decline: typing.Callable[[], T_Result],
        edit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProposalAction.ACCEPT:
            return accept()
        if self is ProposalAction.DECLINE:
            return decline()
        if self is ProposalAction.EDIT:
            return edit()
