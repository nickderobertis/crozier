

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SectionApprovalSection(enum.StrEnum):
    """
    The section this approval concerns
    """

    CALCULATION = "CALCULATION"
    PAYMENT = "PAYMENT"
    DECISION = "DECISION"

    def visit(
        self,
        calculation: typing.Callable[[], T_Result],
        payment: typing.Callable[[], T_Result],
        decision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SectionApprovalSection.CALCULATION:
            return calculation()
        if self is SectionApprovalSection.PAYMENT:
            return payment()
        if self is SectionApprovalSection.DECISION:
            return decision()
