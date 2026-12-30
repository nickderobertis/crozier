

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BrainMergeSuggestionDecideRequestDecision(enum.StrEnum):
    APPROVE = "approve"
    REJECT = "reject"

    def visit(self, approve: typing.Callable[[], T_Result], reject: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainMergeSuggestionDecideRequestDecision.APPROVE:
            return approve()
        if self is BrainMergeSuggestionDecideRequestDecision.REJECT:
            return reject()
