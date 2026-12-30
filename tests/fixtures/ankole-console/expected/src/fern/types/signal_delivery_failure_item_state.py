

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalDeliveryFailureItemState(enum.StrEnum):
    BLOCKED = "blocked"
    PERMANENT = "permanent"
    EXHAUSTED = "exhausted"

    def visit(
        self,
        blocked: typing.Callable[[], T_Result],
        permanent: typing.Callable[[], T_Result],
        exhausted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignalDeliveryFailureItemState.BLOCKED:
            return blocked()
        if self is SignalDeliveryFailureItemState.PERMANENT:
            return permanent()
        if self is SignalDeliveryFailureItemState.EXHAUSTED:
            return exhausted()
