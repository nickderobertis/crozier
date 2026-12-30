

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payment_by_other_means_payment_method import PaymentByOtherMeansPaymentMethod


class PaymentByOtherMeans(UniversalBaseModel):
    """
    The payment by other means details.
    """

    charge_different_from_original: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, indicates that a charge was made that is different from the original charge.
    """

    received_duplicate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, indicates that a duplicate transaction was received.
    """

    payment_method: typing.Optional[PaymentByOtherMeansPaymentMethod] = pydantic.Field(default=None)
    """
    The payment method.
    """

    payment_instrument_suffix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last 2-4 characters of the payment instrument. For payment_method CHECK, payment_instrument_suffix entered must be of minimum length 2-4 characters. For payment_method CREDIT_CARD, DEBIT_CARD, GIFT_CARD, BANK_TRANSFER, payment_instrument_suffix entered must be of length 4.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
