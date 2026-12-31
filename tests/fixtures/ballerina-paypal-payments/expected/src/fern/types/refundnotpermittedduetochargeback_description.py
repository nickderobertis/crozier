

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundnotpermittedduetochargebackDescription(enum.StrEnum):
    REFUNDS_ARE_NOT_ALLOWED_ON_THIS_CAPTURE_DUE_TO_A_CHARGEBACK_ON_THE_CARD_OR_BANK_PLEASE_CONTACT_THE_PAYEE_TO_RESOLVE_THE_CHARGEBACK = "Refunds are not allowed on this capture due to a chargeback on the card or bank. Please contact the payee to resolve the chargeback."

    def visit(
        self,
        refunds_are_not_allowed_on_this_capture_due_to_a_chargeback_on_the_card_or_bank_please_contact_the_payee_to_resolve_the_chargeback: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is RefundnotpermittedduetochargebackDescription.REFUNDS_ARE_NOT_ALLOWED_ON_THIS_CAPTURE_DUE_TO_A_CHARGEBACK_ON_THE_CARD_OR_BANK_PLEASE_CONTACT_THE_PAYEE_TO_RESOLVE_THE_CHARGEBACK
        ):
            return refunds_are_not_allowed_on_this_capture_due_to_a_chargeback_on_the_card_or_bank_please_contact_the_payee_to_resolve_the_chargeback()
