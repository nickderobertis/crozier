

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvoiceType(enum.StrEnum):
    INVOICE = "invoice"
    CREDIT_NODE = "credit_node"

    def visit(self, invoice: typing.Callable[[], T_Result], credit_node: typing.Callable[[], T_Result]) -> T_Result:
        if self is InvoiceType.INVOICE:
            return invoice()
        if self is InvoiceType.CREDIT_NODE:
            return credit_node()
