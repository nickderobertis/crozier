

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaptureStatusDetailsReason(enum.StrEnum):
    """
    The reason why the captured payment status is `PENDING` or `DENIED`.
    """

    BUYER_COMPLAINT = "BUYER_COMPLAINT"
    CHARGEBACK = "CHARGEBACK"
    ECHECK = "ECHECK"
    INTERNATIONAL_WITHDRAWAL = "INTERNATIONAL_WITHDRAWAL"
    OTHER = "OTHER"
    PENDING_REVIEW = "PENDING_REVIEW"
    RECEIVING_PREFERENCE_MANDATES_MANUAL_ACTION = "RECEIVING_PREFERENCE_MANDATES_MANUAL_ACTION"
    REFUNDED = "REFUNDED"
    TRANSACTION_APPROVED_AWAITING_FUNDING = "TRANSACTION_APPROVED_AWAITING_FUNDING"
    UNILATERAL = "UNILATERAL"
    VERIFICATION_REQUIRED = "VERIFICATION_REQUIRED"

    def visit(
        self,
        buyer_complaint: typing.Callable[[], T_Result],
        chargeback: typing.Callable[[], T_Result],
        echeck: typing.Callable[[], T_Result],
        international_withdrawal: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        pending_review: typing.Callable[[], T_Result],
        receiving_preference_mandates_manual_action: typing.Callable[[], T_Result],
        refunded: typing.Callable[[], T_Result],
        transaction_approved_awaiting_funding: typing.Callable[[], T_Result],
        unilateral: typing.Callable[[], T_Result],
        verification_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CaptureStatusDetailsReason.BUYER_COMPLAINT:
            return buyer_complaint()
        if self is CaptureStatusDetailsReason.CHARGEBACK:
            return chargeback()
        if self is CaptureStatusDetailsReason.ECHECK:
            return echeck()
        if self is CaptureStatusDetailsReason.INTERNATIONAL_WITHDRAWAL:
            return international_withdrawal()
        if self is CaptureStatusDetailsReason.OTHER:
            return other()
        if self is CaptureStatusDetailsReason.PENDING_REVIEW:
            return pending_review()
        if self is CaptureStatusDetailsReason.RECEIVING_PREFERENCE_MANDATES_MANUAL_ACTION:
            return receiving_preference_mandates_manual_action()
        if self is CaptureStatusDetailsReason.REFUNDED:
            return refunded()
        if self is CaptureStatusDetailsReason.TRANSACTION_APPROVED_AWAITING_FUNDING:
            return transaction_approved_awaiting_funding()
        if self is CaptureStatusDetailsReason.UNILATERAL:
            return unilateral()
        if self is CaptureStatusDetailsReason.VERIFICATION_REQUIRED:
            return verification_required()
