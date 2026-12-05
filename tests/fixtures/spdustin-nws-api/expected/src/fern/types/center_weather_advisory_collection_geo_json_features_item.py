

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .center_weather_advisory import CenterWeatherAdvisory


class CenterWeatherAdvisoryCollectionGeoJsonFeaturesItem(UniversalBaseModel):
    properties: typing.Optional[CenterWeatherAdvisory] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
