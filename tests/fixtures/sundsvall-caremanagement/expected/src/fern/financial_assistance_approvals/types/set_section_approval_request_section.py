

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SetSectionApprovalRequestSection(enum.StrEnum):
    CALCULATION = "CALCULATION"
    PAYMENT = "PAYMENT"
    DECISION = "DECISION"

    def visit(
        self,
        calculation: typing.Callable[[], T_Result],
        payment: typing.Callable[[], T_Result],
        decision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SetSectionApprovalRequestSection.CALCULATION:
            return calculation()
        if self is SetSectionApprovalRequestSection.PAYMENT:
            return payment()
        if self is SetSectionApprovalRequestSection.DECISION:
            return decision()
