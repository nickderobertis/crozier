

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_observation import AgentObservation
from .round_observation import RoundObservation


class Measurement(UniversalBaseModel):
    """
    Numeric measurement result for a single metric applied to a run.

    ``score`` is the metric's overall scalar (mean, fraction, count, ...).
    ``score_unit`` is a free-form human-readable label describing what
    ``score`` represents. ``summary`` is a one-line rollup.
    ``per_round`` and ``per_agent`` carry structured breakdowns that
    downstream tools can plot or filter without re-parsing strings.
    """

    metric_name: str
    score: float
    score_unit: str
    summary: str
    per_round: typing.List[RoundObservation]
    per_agent: typing.List[AgentObservation]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
