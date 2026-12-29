

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionSep31Kind(enum.StrEnum):
    RECEIVE = "receive"

    def visit(self, receive: typing.Callable[[], T_Result]) -> T_Result:
        if self is TransactionSep31Kind.RECEIVE:
            return receive()
