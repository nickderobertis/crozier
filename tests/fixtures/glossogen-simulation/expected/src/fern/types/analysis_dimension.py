

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_dimension_value import AnalysisDimensionValue


class AnalysisDimension(UniversalBaseModel):
    """
    One dimension a selection can be grouped or filtered by.

    ``values`` is capped, and ``distinct_count`` says how many there really are, so
    a picker can offer the common ones and say what it left out.
    """

    key: str
    label: str
    group: str
    rows_with_value: int
    distinct_count: int
    values: typing.List[AnalysisDimensionValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
