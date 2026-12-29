

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChainType(enum.StrEnum):
    TRANSACTION = "transaction"
    ANCHOR = "anchor"
    INDEX = "index"

    def visit(
        self,
        transaction: typing.Callable[[], T_Result],
        anchor: typing.Callable[[], T_Result],
        index: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChainType.TRANSACTION:
            return transaction()
        if self is ChainType.ANCHOR:
            return anchor()
        if self is ChainType.INDEX:
            return index()
