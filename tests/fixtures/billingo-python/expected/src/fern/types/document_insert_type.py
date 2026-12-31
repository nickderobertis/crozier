

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentInsertType(enum.StrEnum):
    ADVANCE = "advance"
    DRAFT = "draft"
    INVOICE = "invoice"
    PROFORMA = "proforma"

    def visit(
        self,
        advance: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        invoice: typing.Callable[[], T_Result],
        proforma: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentInsertType.ADVANCE:
            return advance()
        if self is DocumentInsertType.DRAFT:
            return draft()
        if self is DocumentInsertType.INVOICE:
            return invoice()
        if self is DocumentInsertType.PROFORMA:
            return proforma()
