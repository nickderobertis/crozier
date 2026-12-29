

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evaluation_token_usage import EvaluationTokenUsage


class EvaluationCost(UniversalBaseModel):
    """
    Token usage and estimated dollar cost for an evaluation run.
    """

    usage: EvaluationTokenUsage
    estimated_cost_usd: float
    model: str
    provider_name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
