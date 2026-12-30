

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BusinessAddressType(enum.StrEnum):
    """
    Address type under which the provided address is tagged
    """

    WORK = "WORK"

    def visit(self, work: typing.Callable[[], T_Result]) -> T_Result:
        if self is BusinessAddressType.WORK:
            return work()
