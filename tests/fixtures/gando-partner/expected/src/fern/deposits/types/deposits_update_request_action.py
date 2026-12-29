

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsUpdateRequestAction(enum.StrEnum):
    """
    Void the in-flight deposit payment and set status to `cancelled` (not the same as POST …/cancel which closes an active deposit)
    """

    CANCEL = "cancel"

    def visit(self, cancel: typing.Callable[[], T_Result]) -> T_Result:
        if self is DepositsUpdateRequestAction.CANCEL:
            return cancel()
