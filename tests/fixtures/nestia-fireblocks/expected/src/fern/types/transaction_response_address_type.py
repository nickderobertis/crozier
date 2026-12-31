

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionResponseAddressType(enum.StrEnum):
    WHITELISTED = "WHITELISTED"
    ONE_TIME = "ONE_TIME"

    def visit(self, whitelisted: typing.Callable[[], T_Result], one_time: typing.Callable[[], T_Result]) -> T_Result:
        if self is TransactionResponseAddressType.WHITELISTED:
            return whitelisted()
        if self is TransactionResponseAddressType.ONE_TIME:
            return one_time()
