

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metar_phenomenon_intensity import MetarPhenomenonIntensity
from .metar_phenomenon_modifier import MetarPhenomenonModifier
from .metar_phenomenon_weather import MetarPhenomenonWeather


class MetarPhenomenon(UniversalBaseModel):
    """
    An object representing a decoded METAR phenomenon string.
    """

    intensity: typing.Optional[MetarPhenomenonIntensity] = None
    modifier: typing.Optional[MetarPhenomenonModifier] = None
    weather: MetarPhenomenonWeather
    raw_string: typing_extensions.Annotated[str, FieldMetadata(alias="rawString"), pydantic.Field(alias="rawString")]
    in_vicinity: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inVicinity"), pydantic.Field(alias="inVicinity")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
