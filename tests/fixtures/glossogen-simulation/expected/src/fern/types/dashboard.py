

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chart_spec import ChartSpec
from .dashboard_selection import DashboardSelection
from .dimension_filter import DimensionFilter


class Dashboard(UniversalBaseModel):
    """
    A stored dashboard, with who made it and when it last changed.
    """

    dashboard_id: str
    name: str
    description: str
    selection: DashboardSelection
    filters: typing.List[DimensionFilter]
    charts: typing.List[ChartSpec]
    created_by: str
    created_at: dt.datetime
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
