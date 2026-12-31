

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money
from .net_amount_breakdown_item import NetAmountBreakdownItem
from .platform_fee import PlatformFee


class MerchantPayableBreakdown(UniversalBaseModel):
    """
    The breakdown of the refund.
    """

    gross_amount: typing.Optional[Money] = None
    paypal_fee: typing.Optional[Money] = None
    paypal_fee_in_receivable_currency: typing.Optional[Money] = None
    net_amount: typing.Optional[Money] = None
    net_amount_in_receivable_currency: typing.Optional[Money] = None
    platform_fees: typing.Optional[typing.List[PlatformFee]] = pydantic.Field(default=None)
    """
    An array of platform or partner fees, commissions, or brokerage fees for the refund.
    """

    net_amount_breakdown: typing.Optional[typing.List[NetAmountBreakdownItem]] = pydantic.Field(default=None)
    """
    An array of breakdown values for the net amount. Returned when the currency of the refund is different from the currency of the PayPal account where the payee holds their funds.
    """

    total_refunded_amount: typing.Optional[Money] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
