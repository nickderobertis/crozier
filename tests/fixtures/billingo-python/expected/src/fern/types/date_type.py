

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DateType(enum.StrEnum):
    DUE_DATE = "due_date"
    FULFILLMENT_DATE = "fulfillment_date"
    INVOICE_DATE = "invoice_date"

    def visit(
        self,
        due_date: typing.Callable[[], T_Result],
        fulfillment_date: typing.Callable[[], T_Result],
        invoice_date: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DateType.DUE_DATE:
            return due_date()
        if self is DateType.FULFILLMENT_DATE:
            return fulfillment_date()
        if self is DateType.INVOICE_DATE:
            return invoice_date()
