

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionState(enum.StrEnum):
    """
    Transaction status.
    """

    NORMAL = "NORMAL"
    CANCELED = "CANCELED"
    REVERSAL = "REVERSAL"

    def visit(
        self,
        normal: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        reversal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionState.NORMAL:
            return normal()
        if self is ActionState.CANCELED:
            return canceled()
        if self is ActionState.REVERSAL:
            return reversal()
