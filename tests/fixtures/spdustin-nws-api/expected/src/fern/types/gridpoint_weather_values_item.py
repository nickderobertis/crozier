

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .gridpoint_weather_values_item_value_item import GridpointWeatherValuesItemValueItem
from .iso8601interval_two import Iso8601IntervalTwo


class GridpointWeatherValuesItem(UniversalBaseModel):
    valid_time: typing_extensions.Annotated[
        Iso8601IntervalTwo, FieldMetadata(alias="validTime"), pydantic.Field(alias="validTime")
    ]
    value: typing.List[GridpointWeatherValuesItemValueItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
