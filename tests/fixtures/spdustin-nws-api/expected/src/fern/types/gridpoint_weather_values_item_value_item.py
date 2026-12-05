

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gridpoint_weather_values_item_value_item_attributes_item import GridpointWeatherValuesItemValueItemAttributesItem
from .gridpoint_weather_values_item_value_item_coverage import GridpointWeatherValuesItemValueItemCoverage
from .gridpoint_weather_values_item_value_item_intensity import GridpointWeatherValuesItemValueItemIntensity
from .gridpoint_weather_values_item_value_item_weather import GridpointWeatherValuesItemValueItemWeather
from .quantitative_value import QuantitativeValue


class GridpointWeatherValuesItemValueItem(UniversalBaseModel):
    """
    A value object representing expected weather phenomena.
    """

    coverage: typing.Optional[GridpointWeatherValuesItemValueItemCoverage] = None
    weather: typing.Optional[GridpointWeatherValuesItemValueItemWeather] = None
    intensity: typing.Optional[GridpointWeatherValuesItemValueItemIntensity] = None
    visibility: QuantitativeValue
    attributes: typing.List[GridpointWeatherValuesItemValueItemAttributesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
