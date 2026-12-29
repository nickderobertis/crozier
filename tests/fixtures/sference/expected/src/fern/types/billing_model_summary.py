

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pricing_info import PricingInfo


class BillingModelSummary(UniversalBaseModel):
    model: str
    service_tier: typing.Optional[str] = None
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    cached_prompt_tokens: typing.Optional[int] = None
    total_requests: int
    cost_micros: int
    pricing: typing.Optional[PricingInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
