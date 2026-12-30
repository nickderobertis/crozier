

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .comparison_pair import ComparisonPair
from .evaluation_result import EvaluationResult


class ComparisonReport(UniversalBaseModel):
    """
    Results shown side by side. ``comparable`` is True only when every pair was produced under the same
    protocol (``opendpd.core.metrics.incompatibilities``); otherwise the reasons are listed and nothing is ranked.
    """

    comparable: bool
    generated_at: typing.Optional[dt.datetime] = None
    note: str
    pairs: typing.Optional[typing.List[ComparisonPair]] = None
    results: typing.List[EvaluationResult]
    schema_version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
