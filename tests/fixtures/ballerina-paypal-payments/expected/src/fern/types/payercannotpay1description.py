

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Payercannotpay1Description(enum.StrEnum):
    PAYER_CANNOT_PAY_FOR_THIS_TRANSACTION_PLEASE_CONTACT_THE_PAYER_TO_FIND_OTHER_WAYS_TO_PAY_FOR_THIS_TRANSACTION = "Payer cannot pay for this transaction. Please contact the payer to find other ways to pay for this transaction."

    def visit(
        self,
        payer_cannot_pay_for_this_transaction_please_contact_the_payer_to_find_other_ways_to_pay_for_this_transaction: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is Payercannotpay1Description.PAYER_CANNOT_PAY_FOR_THIS_TRANSACTION_PLEASE_CONTACT_THE_PAYER_TO_FIND_OTHER_WAYS_TO_PAY_FOR_THIS_TRANSACTION
        ):
            return payer_cannot_pay_for_this_transaction_please_contact_the_payer_to_find_other_ways_to_pay_for_this_transaction()
