

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeTransactionStatus(enum.StrEnum):
    """
    Status of a transaction entry on the books of the account servicer.
    """

    BOOKED = "Booked"
    PENDING = "Pending"
    REJECTED = "Rejected"

    def visit(
        self,
        booked: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeTransactionStatus.BOOKED:
            return booked()
        if self is CbuaeTransactionStatus.PENDING:
            return pending()
        if self is CbuaeTransactionStatus.REJECTED:
            return rejected()
