

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_pricing_currency import LaunchPricingCurrency


class LaunchPricing(UniversalBaseModel):
    currency: LaunchPricingCurrency
    input_usd_per_million: float
    output_usd_per_million: float
    cached_usd_per_million: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
