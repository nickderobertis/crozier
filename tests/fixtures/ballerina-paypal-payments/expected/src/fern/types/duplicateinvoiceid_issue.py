

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DuplicateinvoiceidIssue(enum.StrEnum):
    DUPLICATE_INVOICE_ID = "DUPLICATE_INVOICE_ID"

    def visit(self, duplicate_invoice_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is DuplicateinvoiceidIssue.DUPLICATE_INVOICE_ID:
            return duplicate_invoice_id()
