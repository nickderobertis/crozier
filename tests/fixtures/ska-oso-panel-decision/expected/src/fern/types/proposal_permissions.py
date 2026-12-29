

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProposalPermissions(enum.StrEnum):
    """
    Permissions for a user on a proposal.
    """

    SUBMIT = "submit"
    UPDATE = "update"
    VIEW = "view"

    def visit(
        self,
        submit: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        view: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProposalPermissions.SUBMIT:
            return submit()
        if self is ProposalPermissions.UPDATE:
            return update()
        if self is ProposalPermissions.VIEW:
            return view()
