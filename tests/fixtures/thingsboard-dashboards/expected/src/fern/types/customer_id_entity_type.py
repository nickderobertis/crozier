

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomerIdEntityType(enum.StrEnum):
    """
    string
    """

    CUSTOMER = "CUSTOMER"

    def visit(self, customer: typing.Callable[[], T_Result]) -> T_Result:
        if self is CustomerIdEntityType.CUSTOMER:
            return customer()
