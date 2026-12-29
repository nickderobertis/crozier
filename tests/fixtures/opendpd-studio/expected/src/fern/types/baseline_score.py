

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .baseline_score_kind import BaselineScoreKind
from .metric_value import MetricValue


class BaselineScore(UniversalBaseModel):
    """
    Scores of a comparison signal under the *same* reference, profile and
    valid range as ``EvaluationResult.metrics``; never normalised separately.
    A measured baseline is a second capture: it carries its own alignment (delay
    and least-squares gain, both recorded in the measurement) and the level
    difference between the captures is reported, never scaled away.
    """

    description: str
    kind: BaselineScoreKind
    metrics: typing.List[MetricValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
