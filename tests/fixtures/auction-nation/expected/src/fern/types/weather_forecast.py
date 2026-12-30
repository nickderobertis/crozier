

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WeatherForecast(UniversalBaseModel):
    date: typing.Optional[dt.datetime] = None
    temperature_c: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="temperatureC"), pydantic.Field(alias="temperatureC")
    ] = None
    summary: typing.Optional[str] = None
    temperature_f: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="temperatureF"), pydantic.Field(alias="temperatureF")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
