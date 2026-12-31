

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentExportSortBy(enum.StrEnum):
    FULFILLMENT_DATE = "fulfillment_date"
    INVOICE_DATE = "invoice_date"
    INVOICE_RAW_NUMBER = "invoice_raw_number"

    def visit(
        self,
        fulfillment_date: typing.Callable[[], T_Result],
        invoice_date: typing.Callable[[], T_Result],
        invoice_raw_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentExportSortBy.FULFILLMENT_DATE:
            return fulfillment_date()
        if self is DocumentExportSortBy.INVOICE_DATE:
            return invoice_date()
        if self is DocumentExportSortBy.INVOICE_RAW_NUMBER:
            return invoice_raw_number()
