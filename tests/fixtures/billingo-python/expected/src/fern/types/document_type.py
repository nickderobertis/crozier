

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentType(enum.StrEnum):
    ADVANCE = "advance"
    CANCELLATION = "cancellation"
    CERT_OF_COMPLETION = "cert_of_completion"
    D_CERT_OF_COMPLETION = "d_cert_of_completion"
    DOSSIER = "dossier"
    DRAFT = "draft"
    DRAFT_OFFER = "draft_offer"
    DRAFT_ORDER_FORM = "draft_order_form"
    DRAFT_WAYBILL = "draft_waybill"
    INVOICE = "invoice"
    MODIFICATION = "modification"
    OFFER = "offer"
    ORDER_FORM = "order_form"
    PROFORMA = "proforma"
    RECEIPT = "receipt"
    RECEIPT_CANCELLATION = "receipt_cancellation"
    WAYBILL = "waybill"

    def visit(
        self,
        advance: typing.Callable[[], T_Result],
        cancellation: typing.Callable[[], T_Result],
        cert_of_completion: typing.Callable[[], T_Result],
        d_cert_of_completion: typing.Callable[[], T_Result],
        dossier: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        draft_offer: typing.Callable[[], T_Result],
        draft_order_form: typing.Callable[[], T_Result],
        draft_waybill: typing.Callable[[], T_Result],
        invoice: typing.Callable[[], T_Result],
        modification: typing.Callable[[], T_Result],
        offer: typing.Callable[[], T_Result],
        order_form: typing.Callable[[], T_Result],
        proforma: typing.Callable[[], T_Result],
        receipt: typing.Callable[[], T_Result],
        receipt_cancellation: typing.Callable[[], T_Result],
        waybill: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentType.ADVANCE:
            return advance()
        if self is DocumentType.CANCELLATION:
            return cancellation()
        if self is DocumentType.CERT_OF_COMPLETION:
            return cert_of_completion()
        if self is DocumentType.D_CERT_OF_COMPLETION:
            return d_cert_of_completion()
        if self is DocumentType.DOSSIER:
            return dossier()
        if self is DocumentType.DRAFT:
            return draft()
        if self is DocumentType.DRAFT_OFFER:
            return draft_offer()
        if self is DocumentType.DRAFT_ORDER_FORM:
            return draft_order_form()
        if self is DocumentType.DRAFT_WAYBILL:
            return draft_waybill()
        if self is DocumentType.INVOICE:
            return invoice()
        if self is DocumentType.MODIFICATION:
            return modification()
        if self is DocumentType.OFFER:
            return offer()
        if self is DocumentType.ORDER_FORM:
            return order_form()
        if self is DocumentType.PROFORMA:
            return proforma()
        if self is DocumentType.RECEIPT:
            return receipt()
        if self is DocumentType.RECEIPT_CANCELLATION:
            return receipt_cancellation()
        if self is DocumentType.WAYBILL:
            return waybill()
