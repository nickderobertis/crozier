

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PendingcaptureDescription(enum.StrEnum):
    CANNOT_INITIATE_A_REFUND_AS_THE_CAPTURE_IS_PENDING_CAPTURE_IS_TYPICALLY_PENDING_WHEN_THE_PAYER_HAS_FUNDED_THE_TRANSACTION_USING_E_CHECK_BANK_FUNDED = "Cannot initiate a refund as the capture is pending. Capture is typically pending when the payer has funded the transaction using e-check/bank funded."

    def visit(
        self,
        cannot_initiate_a_refund_as_the_capture_is_pending_capture_is_typically_pending_when_the_payer_has_funded_the_transaction_using_e_check_bank_funded: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is PendingcaptureDescription.CANNOT_INITIATE_A_REFUND_AS_THE_CAPTURE_IS_PENDING_CAPTURE_IS_TYPICALLY_PENDING_WHEN_THE_PAYER_HAS_FUNDED_THE_TRANSACTION_USING_E_CHECK_BANK_FUNDED
        ):
            return cannot_initiate_a_refund_as_the_capture_is_pending_capture_is_typically_pending_when_the_payer_has_funded_the_transaction_using_e_check_bank_funded()
