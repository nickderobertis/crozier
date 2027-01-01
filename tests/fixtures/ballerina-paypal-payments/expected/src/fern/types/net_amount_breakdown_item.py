

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .exchange_rate import ExchangeRate
from .money import Money


class NetAmountBreakdownItem(UniversalBaseModel):
    """
    The net amount. Returned when the currency of the refund is different from the currency of the PayPal account where the merchant holds their funds.
    """

    payable_amount: typing.Optional[Money] = None
    converted_amount: typing.Optional[Money] = None
    exchange_rate: typing.Optional[ExchangeRate] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
