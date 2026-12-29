

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aggregate_cell import AggregateCell


class AnalysisResultRow(UniversalBaseModel):
    """
    One group: its values for the group-by keys, then one cell per measure.
    """

    group_values: typing.List[str]
    run_count: int
    cells: typing.List[AggregateCell]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
