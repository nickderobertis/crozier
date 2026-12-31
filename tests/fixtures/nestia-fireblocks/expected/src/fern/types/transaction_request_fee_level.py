

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionRequestFeeLevel(enum.StrEnum):
    """
    For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.
    """

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    def visit(
        self,
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionRequestFeeLevel.LOW:
            return low()
        if self is TransactionRequestFeeLevel.MEDIUM:
            return medium()
        if self is TransactionRequestFeeLevel.HIGH:
            return high()
