

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .buyer import Buyer
from .cryptocurrency import Cryptocurrency
from .date_time import DateTime
from .item_info_list import ItemInfoList
from .money import Money
from .payment_processor import PaymentProcessor
from .seller import Seller
from .transaction_info_transaction_status import TransactionInfoTransactionStatus


class TransactionInfo(UniversalBaseModel):
    """
    The information about the disputed transaction.
    """

    buyer_transaction_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID, as seen by the customer, for this transaction.
    """

    seller_transaction_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID, as seen by the merchant, for this transaction.
    """

    reference_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID, as seen by the partner, for this transaction.
    """

    create_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the transaction was created, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    transaction_status: typing.Optional[TransactionInfoTransactionStatus] = pydantic.Field(default=None)
    """
    The transaction status.
    """

    gross_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The gross amount of the transaction.
    """

    gross_asset: typing.Optional[Cryptocurrency] = pydantic.Field(default=None)
    """
    The gross asset of the transaction.
    """

    invoice_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the invoice for the payment.
    """

    custom: typing.Optional[str] = pydantic.Field(default=None)
    """
    A free-text field that is entered by the merchant during checkout.
    """

    buyer: typing.Optional[Buyer] = None
    seller: typing.Optional[Seller] = None
    items: typing.Optional[ItemInfoList] = None
    payment_processor: typing.Optional[PaymentProcessor] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
