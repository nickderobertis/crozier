

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BrainTakeResolveRequestResolvedQuality(enum.StrEnum):
    CORRECT = "correct"
    INCORRECT = "incorrect"
    PARTIAL = "partial"
    UNRESOLVABLE = "unresolvable"

    def visit(
        self,
        correct: typing.Callable[[], T_Result],
        incorrect: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        unresolvable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BrainTakeResolveRequestResolvedQuality.CORRECT:
            return correct()
        if self is BrainTakeResolveRequestResolvedQuality.INCORRECT:
            return incorrect()
        if self is BrainTakeResolveRequestResolvedQuality.PARTIAL:
            return partial()
        if self is BrainTakeResolveRequestResolvedQuality.UNRESOLVABLE:
            return unresolvable()
