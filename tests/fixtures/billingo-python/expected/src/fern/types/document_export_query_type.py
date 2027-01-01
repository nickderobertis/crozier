

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentExportQueryType(enum.StrEnum):
    FULFILLMENT_DATE = "fulfillment_date"
    INVOICE_DATE = "invoice_date"

    def visit(
        self, fulfillment_date: typing.Callable[[], T_Result], invoice_date: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is DocumentExportQueryType.FULFILLMENT_DATE:
            return fulfillment_date()
        if self is DocumentExportQueryType.INVOICE_DATE:
            return invoice_date()
