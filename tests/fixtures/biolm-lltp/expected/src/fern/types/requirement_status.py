

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequirementStatus(enum.StrEnum):
    """
    Individual requirement status
    """

    AWAITING = "AWAITING"
    FULFILLED = "FULFILLED"
    SKIPPED = "SKIPPED"
    REJECTED = "REJECTED"

    def visit(
        self,
        awaiting: typing.Callable[[], T_Result],
        fulfilled: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RequirementStatus.AWAITING:
            return awaiting()
        if self is RequirementStatus.FULFILLED:
            return fulfilled()
        if self is RequirementStatus.SKIPPED:
            return skipped()
        if self is RequirementStatus.REJECTED:
            return rejected()
