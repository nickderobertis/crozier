

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .card_brand import CardBrand


class NetworkTransactionReference(UniversalBaseModel):
    """
    Reference values used by the card network to identify a transaction.
    """

    id: str = pydantic.Field()
    """
    Transaction reference id returned by the scheme. For Visa and Amex, this is the "Tran id" field in response. For MasterCard, this is the "BankNet reference id" field in response. For Discover, this is the "NRID" field in response. The pattern we expect for this field from Visa/Amex/CB/Discover is numeric, Mastercard/BNPP is alphanumeric and Paysecure is alphanumeric with special character -.
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The date that the transaction was authorized by the scheme. This field may not be returned for all networks. MasterCard refers to this field as "BankNet reference date.
    """

    network: typing.Optional[CardBrand] = None
    acquirer_reference_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reference ID issued for the card transaction. This ID can be used to track the transaction across processors, card brands and issuing banks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
