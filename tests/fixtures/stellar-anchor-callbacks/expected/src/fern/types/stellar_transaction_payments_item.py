

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .amount import Amount
from .stellar_transaction_payments_item_payment_type import StellarTransactionPaymentsItemPaymentType


class StellarTransactionPaymentsItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The ID of the payment in the Stellar Network.
    """

    payment_type: StellarTransactionPaymentsItemPaymentType = pydantic.Field()
    """
    The type of payment in the Stellar Network.
    """

    source_account: str = pydantic.Field()
    """
    The account being debited in the Stellar Network.
    """

    destination_account: str = pydantic.Field()
    """
    The account being credited in the Stellar Network.
    """

    amount: Amount

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
