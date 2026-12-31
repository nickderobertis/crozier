

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CorrectionType(enum.StrEnum):
    ADVANCE = "advance"
    CANCELED = "canceled"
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
    MODIFIED = "modified"
    OFFER = "offer"
    ORDER_FORM = "order_form"
    PROFORMA = "proforma"
    RECEIPT = "receipt"
    RECEIPT_CANCELLATION = "receipt_cancellation"
    WAYBILL = "waybill"

    def visit(
        self,
        advance: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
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
        modified: typing.Callable[[], T_Result],
        offer: typing.Callable[[], T_Result],
        order_form: typing.Callable[[], T_Result],
        proforma: typing.Callable[[], T_Result],
        receipt: typing.Callable[[], T_Result],
        receipt_cancellation: typing.Callable[[], T_Result],
        waybill: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CorrectionType.ADVANCE:
            return advance()
        if self is CorrectionType.CANCELED:
            return canceled()
        if self is CorrectionType.CANCELLATION:
            return cancellation()
        if self is CorrectionType.CERT_OF_COMPLETION:
            return cert_of_completion()
        if self is CorrectionType.D_CERT_OF_COMPLETION:
            return d_cert_of_completion()
        if self is CorrectionType.DOSSIER:
            return dossier()
        if self is CorrectionType.DRAFT:
            return draft()
        if self is CorrectionType.DRAFT_OFFER:
            return draft_offer()
        if self is CorrectionType.DRAFT_ORDER_FORM:
            return draft_order_form()
        if self is CorrectionType.DRAFT_WAYBILL:
            return draft_waybill()
        if self is CorrectionType.INVOICE:
            return invoice()
        if self is CorrectionType.MODIFICATION:
            return modification()
        if self is CorrectionType.MODIFIED:
            return modified()
        if self is CorrectionType.OFFER:
            return offer()
        if self is CorrectionType.ORDER_FORM:
            return order_form()
        if self is CorrectionType.PROFORMA:
            return proforma()
        if self is CorrectionType.RECEIPT:
            return receipt()
        if self is CorrectionType.RECEIPT_CANCELLATION:
            return receipt_cancellation()
        if self is CorrectionType.WAYBILL:
            return waybill()
