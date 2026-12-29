

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventVcsBranchUpdatedType(enum.StrEnum):
    VCS_BRANCH_UPDATED = "vcs.branch.updated"

    def visit(self, vcs_branch_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventVcsBranchUpdatedType.VCS_BRANCH_UPDATED:
            return vcs_branch_updated()
