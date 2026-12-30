

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auction_info import AuctionInfo
from .cart_info import CartInfo
from .incentive_info import IncentiveInfo
from .payer_info import PayerInfo
from .shipping_info import ShippingInfo
from .store_info import StoreInfo
from .transaction_info import TransactionInfo


class TransactionDetail(UniversalBaseModel):
    """
    The transaction details.
    """

    transaction_info: typing.Optional[TransactionInfo] = pydantic.Field(default=None)
    """
    The transaction information.
    """

    payer_info: typing.Optional[PayerInfo] = pydantic.Field(default=None)
    """
    The payer information.
    """

    shipping_info: typing.Optional[ShippingInfo] = pydantic.Field(default=None)
    """
    The shipping information.
    """

    cart_info: typing.Optional[CartInfo] = pydantic.Field(default=None)
    """
    The cart information.
    """

    store_info: typing.Optional[StoreInfo] = pydantic.Field(default=None)
    """
    The store information.
    """

    auction_info: typing.Optional[AuctionInfo] = pydantic.Field(default=None)
    """
    The auction information.
    """

    incentive_info: typing.Optional[IncentiveInfo] = pydantic.Field(default=None)
    """
    The incentive information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
