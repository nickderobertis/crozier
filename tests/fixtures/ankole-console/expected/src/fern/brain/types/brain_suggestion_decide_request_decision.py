

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BrainSuggestionDecideRequestDecision(enum.StrEnum):
    APPROVE = "approve"
    REJECT = "reject"

    def visit(self, approve: typing.Callable[[], T_Result], reject: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainSuggestionDecideRequestDecision.APPROVE:
            return approve()
        if self is BrainSuggestionDecideRequestDecision.REJECT:
            return reject()
