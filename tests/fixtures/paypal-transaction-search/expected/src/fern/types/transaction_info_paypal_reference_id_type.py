

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionInfoPaypalReferenceIdType(enum.StrEnum):
    """
    The PayPal reference ID type.
    """

    ODR = "ODR"
    TXN = "TXN"
    SUB = "SUB"
    PAP = "PAP"

    def visit(
        self,
        odr: typing.Callable[[], T_Result],
        txn: typing.Callable[[], T_Result],
        sub: typing.Callable[[], T_Result],
        pap: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionInfoPaypalReferenceIdType.ODR:
            return odr()
        if self is TransactionInfoPaypalReferenceIdType.TXN:
            return txn()
        if self is TransactionInfoPaypalReferenceIdType.SUB:
            return sub()
        if self is TransactionInfoPaypalReferenceIdType.PAP:
            return pap()
