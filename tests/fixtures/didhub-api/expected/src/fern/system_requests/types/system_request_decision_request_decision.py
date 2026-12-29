

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SystemRequestDecisionRequestDecision(enum.StrEnum):
    APPROVE = "approve"
    REJECT = "reject"

    def visit(self, approve: typing.Callable[[], T_Result], reject: typing.Callable[[], T_Result]) -> T_Result:
        if self is SystemRequestDecisionRequestDecision.APPROVE:
            return approve()
        if self is SystemRequestDecisionRequestDecision.REJECT:
            return reject()
