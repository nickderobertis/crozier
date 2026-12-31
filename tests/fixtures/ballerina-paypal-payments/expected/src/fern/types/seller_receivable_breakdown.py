

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .exchange_rate import ExchangeRate
from .money import Money
from .platform_fee import PlatformFee


class SellerReceivableBreakdown(UniversalBaseModel):
    """
    The detailed breakdown of the capture activity. This is not available for transactions that are in pending state.
    """

    gross_amount: Money
    paypal_fee: typing.Optional[Money] = None
    paypal_fee_in_receivable_currency: typing.Optional[Money] = None
    net_amount: typing.Optional[Money] = None
    receivable_amount: typing.Optional[Money] = None
    exchange_rate: typing.Optional[ExchangeRate] = None
    platform_fees: typing.Optional[typing.List[PlatformFee]] = pydantic.Field(default=None)
    """
    An array of platform or partner fees, commissions, or brokerage fees that associated with the captured payment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
