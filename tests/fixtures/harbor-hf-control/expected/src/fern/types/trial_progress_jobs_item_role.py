

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrialProgressJobsItemRole(enum.StrEnum):
    PARENT = "parent"
    TRIAL = "trial"

    def visit(self, parent: typing.Callable[[], T_Result], trial: typing.Callable[[], T_Result]) -> T_Result:
        if self is TrialProgressJobsItemRole.PARENT:
            return parent()
        if self is TrialProgressJobsItemRole.TRIAL:
            return trial()
