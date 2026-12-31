

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Project(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    team_id: typing.Optional[int] = None
    start_date: typing.Optional[dt.date] = None
    end_date: typing.Optional[dt.date] = None
    days: typing.Optional[int] = None
    workday_start: typing.Optional[str] = None
    workday_end: typing.Optional[str] = None
    timezone: typing.Optional[str] = None
    include_weekends: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
