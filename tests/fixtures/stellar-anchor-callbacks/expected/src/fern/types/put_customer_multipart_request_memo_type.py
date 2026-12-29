

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PutCustomerMultipartRequestMemoType(enum.StrEnum):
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
        if self is PutCustomerMultipartRequestMemoType.ID:
            return id()
        if self is PutCustomerMultipartRequestMemoType.HASH:
            return hash()
        if self is PutCustomerMultipartRequestMemoType.TEXT:
            return text()
