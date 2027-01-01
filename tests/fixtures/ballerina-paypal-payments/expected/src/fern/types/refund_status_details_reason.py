

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundStatusDetailsReason(enum.StrEnum):
    """
    The reason why the refund has the `PENDING` or `FAILED` status.
    """

    ECHECK = "ECHECK"

    def visit(self, echeck: typing.Callable[[], T_Result]) -> T_Result:
        if self is RefundStatusDetailsReason.ECHECK:
            return echeck()
