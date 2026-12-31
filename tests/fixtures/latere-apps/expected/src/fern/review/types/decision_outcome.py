

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DecisionOutcome(enum.StrEnum):
    APPROVE = "approve"
    DECLINE = "decline"
    REMOVE = "remove"

    def visit(
        self,
        approve: typing.Callable[[], T_Result],
        decline: typing.Callable[[], T_Result],
        remove: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DecisionOutcome.APPROVE:
            return approve()
        if self is DecisionOutcome.DECLINE:
            return decline()
        if self is DecisionOutcome.REMOVE:
            return remove()
