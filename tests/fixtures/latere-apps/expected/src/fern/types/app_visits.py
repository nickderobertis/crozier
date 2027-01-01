

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_visits_days_item import AppVisitsDaysItem
from .app_visits_time_zone import AppVisitsTimeZone
from .app_visits_totals import AppVisitsTotals


class AppVisits(UniversalBaseModel):
    counted_since: dt.date = pydantic.Field()
    """
    The first day the app's visits were counted: the later of the day the app was made and the day the platform began counting visits. A day before it shows no visit because none was counted.
    """

    days: typing.List[AppVisitsDaysItem]
    id: str
    slug: str
    time_zone: AppVisitsTimeZone
    today: dt.date
    totals: AppVisitsTotals

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
