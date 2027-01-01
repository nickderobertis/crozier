

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .disbursement_mode import DisbursementMode
from .platform_fee import PlatformFee


class PaymentInstruction(UniversalBaseModel):
    """
    Any additional payment instructions to be consider during payment processing. This processing instruction is applicable for Capturing an order or Authorizing an Order.
    """

    platform_fees: typing.Optional[typing.List[PlatformFee]] = pydantic.Field(default=None)
    """
    An array of various fees, commissions, tips, or donations. This field is only applicable to merchants that been enabled for PayPal Commerce Platform for Marketplaces and Platforms capability.
    """

    disbursement_mode: typing.Optional[DisbursementMode] = None
    payee_pricing_tier_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field is only enabled for selected merchants/partners to use and provides the ability to trigger a specific pricing rate/plan for a payment transaction. The list of eligible 'payee_pricing_tier_id' would be provided to you by your Account Manager. Specifying values other than the one provided to you by your account manager would result in an error.
    """

    payee_receivable_fx_rate_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    FX identifier generated returned by PayPal to be used for payment processing in order to honor FX rate (for eligible integrations) to be used when amount is settled/received into the payee account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
