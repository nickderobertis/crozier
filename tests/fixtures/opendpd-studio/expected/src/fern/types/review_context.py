

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evaluation_result import EvaluationResult
from .metric_profile import MetricProfile
from .review_band import ReviewBand
from .review_context_version import ReviewContextVersion
from .review_fact import ReviewFact
from .signal_spec import SignalSpec


class ReviewContext(UniversalBaseModel):
    band_note: str
    bands: typing.Optional[typing.List[ReviewBand]] = None
    facts: typing.List[ReviewFact]
    profile: MetricProfile
    provenance: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    result: EvaluationResult
    signal: typing.Optional[SignalSpec] = None
    signal_source: str
    version: typing.Optional[ReviewContextVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
