

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TxidRecordRecordType(enum.StrEnum):
    TX_ID = "txID"

    def visit(self, tx_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is TxidRecordRecordType.TX_ID:
            return tx_id()
