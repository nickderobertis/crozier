

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_grain import AnalysisGrain
from .dimension_filter import DimensionFilter
from .measure_spec import MeasureSpec
from .result_sort import ResultSort


class AnalysisQuerySpec(UniversalBaseModel):
    """
    A question about a set of runs, without saying which runs.

    ``sort_measure_index`` says which measure a measure sort orders by. It is required
    rather than optional because a spec that sorts by a measure without naming it is
    not answerable, and a default would hide that.
    """

    grain: AnalysisGrain
    filters: typing.List[DimensionFilter]
    group_by: typing.List[str]
    measures: typing.List[MeasureSpec]
    sort: ResultSort
    sort_measure_index: int
    limit: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
