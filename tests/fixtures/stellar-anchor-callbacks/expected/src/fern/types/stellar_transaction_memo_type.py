

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StellarTransactionMemoType(enum.StrEnum):
    """
    The memo type of the transaction in the Stellar network. Should be present if memo is not null.
    """

    TEXT = "text"
    HASH = "hash"
    ID = "id"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        hash: typing.Callable[[], T_Result],
        id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StellarTransactionMemoType.TEXT:
            return text()
        if self is StellarTransactionMemoType.HASH:
            return hash()
        if self is StellarTransactionMemoType.ID:
            return id()
