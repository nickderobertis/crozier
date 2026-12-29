

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DirectDebitStatusEnum(enum.StrEnum):
    """
    Specifies the status of the direct debit.
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is DirectDebitStatusEnum.ACTIVE:
            return active()
        if self is DirectDebitStatusEnum.INACTIVE:
            return inactive()
