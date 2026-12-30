

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlpSemanticParsingModelsMediaLatLng(UniversalBaseModel):
    """
    An object representing a latitude/longitude pair. More info in https://cs.corp.google.com/piper///depot/google3/google/type/latlng.proto
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The latitude in degrees. It must be in the range [-90.0, +90.0].
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The longitude in degrees. It must be in the range [-180.0, +180.0].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
