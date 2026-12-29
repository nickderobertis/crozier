

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VcsDiffRequestMode(enum.StrEnum):
    GIT = "git"
    BRANCH = "branch"

    def visit(self, git: typing.Callable[[], T_Result], branch: typing.Callable[[], T_Result]) -> T_Result:
        if self is VcsDiffRequestMode.GIT:
            return git()
        if self is VcsDiffRequestMode.BRANCH:
            return branch()
