

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_dimension import AnalysisDimension
from .analysis_grain import AnalysisGrain
from .analysis_measure_field import AnalysisMeasureField


class AnalysisFieldCatalog(UniversalBaseModel):
    """
    Everything a client needs to build a query over one selection.

    Computed from the same table the query reads, so a dimension offered here is
    one a group-by can actually key on, and a measure offered is one that has
    numbers in it.
    """

    grain: AnalysisGrain
    run_count: int
    observation_count: int
    runs_without_report: typing.List[str]
    missing_run_ids: typing.List[str]
    dimensions: typing.List[AnalysisDimension]
    measures: typing.List[AnalysisMeasureField]
    max_dimension_values: int
    max_group_by_keys: int
    max_result_rows: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
