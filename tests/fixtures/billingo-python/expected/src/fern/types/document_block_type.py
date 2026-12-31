

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentBlockType(enum.StrEnum):
    CERTIFICATE_OF_COMPLETION = "certificate_of_completion"
    DOSSIER = "dossier"
    INVOICE = "invoice"
    OFFER = "offer"
    ORDER_FORM = "order_form"
    RECEIPT = "receipt"
    WAYBILL = "waybill"

    def visit(
        self,
        certificate_of_completion: typing.Callable[[], T_Result],
        dossier: typing.Callable[[], T_Result],
        invoice: typing.Callable[[], T_Result],
        offer: typing.Callable[[], T_Result],
        order_form: typing.Callable[[], T_Result],
        receipt: typing.Callable[[], T_Result],
        waybill: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentBlockType.CERTIFICATE_OF_COMPLETION:
            return certificate_of_completion()
        if self is DocumentBlockType.DOSSIER:
            return dossier()
        if self is DocumentBlockType.INVOICE:
            return invoice()
        if self is DocumentBlockType.OFFER:
            return offer()
        if self is DocumentBlockType.ORDER_FORM:
            return order_form()
        if self is DocumentBlockType.RECEIPT:
            return receipt()
        if self is DocumentBlockType.WAYBILL:
            return waybill()
