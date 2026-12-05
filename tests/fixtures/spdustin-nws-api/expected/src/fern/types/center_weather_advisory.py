

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nws_center_weather_service_unit_id import NwsCenterWeatherServiceUnitId


class CenterWeatherAdvisory(UniversalBaseModel):
    id: typing.Optional[str] = None
    issue_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="issueTime"), pydantic.Field(alias="issueTime")
    ] = None
    cwsu: typing.Optional[NwsCenterWeatherServiceUnitId] = None
    sequence: typing.Optional[int] = None
    start: typing.Optional[dt.datetime] = None
    end: typing.Optional[dt.datetime] = None
    observed_property: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="observedProperty"), pydantic.Field(alias="observedProperty")
    ] = None
    text: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
