

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCustomerRequestMemoType(enum.StrEnum):
    ID = "id"
    HASH = "hash"
    TEXT = "text"

    def visit(
        self,
        id: typing.Callable[[], T_Result],
        hash: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetCustomerRequestMemoType.ID:
            return id()
        if self is GetCustomerRequestMemoType.HASH:
            return hash()
        if self is GetCustomerRequestMemoType.TEXT:
            return text()
