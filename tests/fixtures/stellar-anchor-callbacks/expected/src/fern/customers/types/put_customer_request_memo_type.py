

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutCustomerRequestMemoType(enum.StrEnum):
    """
    The type of memo used to identify a customer with a shared account.
    """

    ID = "id"
    HASH = "hash"
    TEXT = "text"

    def visit(
        self,
        id: typing.Callable[[], T_Result],
        hash: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutCustomerRequestMemoType.ID:
            return id()
        if self is PutCustomerRequestMemoType.HASH:
            return hash()
        if self is PutCustomerRequestMemoType.TEXT:
            return text()
