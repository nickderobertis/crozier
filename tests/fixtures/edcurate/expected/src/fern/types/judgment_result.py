

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adaptation_suggestion import AdaptationSuggestion
from .judgment_result_confidence import JudgmentResultConfidence
from .judgment_result_verdict import JudgmentResultVerdict
from .metric_result import MetricResult
from .resource_flag import ResourceFlag


class JudgmentResult(UniversalBaseModel):
    """
    Final judgment combining triage + risk scan, presented to the teacher.
    """

    resource_url: str
    verdict: JudgmentResultVerdict
    confidence: JudgmentResultConfidence
    curriculum_fit: MetricResult
    accessibility: MetricResult
    trustworthiness: MetricResult
    reasoning_chain: str
    flags: typing.Optional[typing.List[ResourceFlag]] = None
    adaptations: typing.Optional[typing.List[AdaptationSuggestion]] = None
    override_notes: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
