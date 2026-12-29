

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chart_spec import ChartSpec
from .dashboard_content_selection import DashboardContentSelection
from .dimension_filter import DimensionFilter


class DashboardContent(UniversalBaseModel):
    """
    Everything a dashboard is, before it has an identity or a history.
    """

    name: str
    description: str
    selection: DashboardContentSelection
    filters: typing.List[DimensionFilter]
    charts: typing.List[ChartSpec]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
