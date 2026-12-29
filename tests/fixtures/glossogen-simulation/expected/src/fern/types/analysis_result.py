

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_grain import AnalysisGrain
from .analysis_result_measure import AnalysisResultMeasure
from .analysis_result_row import AnalysisResultRow


class AnalysisResult(UniversalBaseModel):
    """
    The answer to one query.

    ``truncated`` says the row ceiling clipped the answer, so a client can say the
    chart is partial rather than showing a confident subset.

    ``missing_run_ids`` names runs the selection asked for that no longer resolve.
    A saved dashboard outlives the runs it was built on, so a deleted run has to be
    reported rather than silently dropped from the numbers.
    """

    grain: AnalysisGrain
    group_by: typing.List[str]
    measures: typing.List[AnalysisResultMeasure]
    rows: typing.List[AnalysisResultRow]
    run_count: int
    observation_count: int
    truncated: bool
    missing_run_ids: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
