

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_observation_response import AgentObservationResponse
from .round_observation_response import RoundObservationResponse


class MeasurementResponse(UniversalBaseModel):
    """
    Numeric measurement produced by a single metric for the run detail endpoint.
    """

    metric_name: str
    score: float
    score_unit: str
    summary: str
    per_round: typing.List[RoundObservationResponse]
    per_agent: typing.List[AgentObservationResponse]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
