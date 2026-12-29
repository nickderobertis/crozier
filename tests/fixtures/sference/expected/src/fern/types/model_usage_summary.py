

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelUsageSummary(UniversalBaseModel):
    model: str
    service_tier: typing.Optional[str] = None
    total_prompt_tokens: int
    total_completion_tokens: int
    total_tokens: int
    total_cached_prompt_tokens: typing.Optional[int] = None
    total_requests: int
    total_cost_micros: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
