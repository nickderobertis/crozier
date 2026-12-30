

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .shared_estimate_group import SharedEstimateGroup


class LeaderboardRow(UniversalBaseModel):
    benchmark: str
    preset: str
    agent: str
    agent_version: str
    model: str
    provider: str
    reasoning_effort: str
    n_attempts: float
    n_trials: float
    pass_rate: float
    cost_usd: typing.Optional[float] = None
    shared_estimate: typing.Optional[SharedEstimateGroup] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
