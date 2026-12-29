

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .canceled_recurring_billing import CanceledRecurringBilling
from .credit_not_processed import CreditNotProcessed
from .duplicate_transaction import DuplicateTransaction
from .incorrect_transaction_amount import IncorrectTransactionAmount
from .payment_by_other_means import PaymentByOtherMeans


class ExtensionsBillingDisputeProperties(UniversalBaseModel):
    """
    The billing issue details.
    """

    duplicate_transaction: typing.Optional[DuplicateTransaction] = None
    incorrect_transaction_amount: typing.Optional[IncorrectTransactionAmount] = None
    payment_by_other_means: typing.Optional[PaymentByOtherMeans] = None
    credit_not_processed: typing.Optional[CreditNotProcessed] = None
    canceled_recurring_billing: typing.Optional[CanceledRecurringBilling] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
