

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BillingSummary(UniversalBaseModel):
    days: int
    total_prompt_tokens: int
    total_completion_tokens: int
    total_tokens: int
    total_cached_prompt_tokens: typing.Optional[int] = None
    total_requests: int
    estimated_cost_micros: int
    credit_balance_micros: int
    billing_mode: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
