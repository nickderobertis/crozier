

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .location import Location
from .step_page_layout import StepPageLayout
from .weather import Weather


class StepRead(UniversalBaseModel):
    cover: typing.Optional[str] = None
    pages: typing.List[StepPageLayout]
    unused: typing.List[str]
    name: str
    description: str
    uid: int
    aid: str
    id: int
    timestamp: float
    timezone_id: str
    location: Location
    elevation: int
    weather: Weather
    datetime: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
