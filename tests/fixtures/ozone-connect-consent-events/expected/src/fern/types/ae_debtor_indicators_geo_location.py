

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsGeoLocation(UniversalBaseModel):
    """
    GPS to identify and track the whereabouts of the connected electronic device.
    """

    latitude: typing_extensions.Annotated[
        str, FieldMetadata(alias="Latitude"), pydantic.Field(alias="Latitude", description="latitude")
    ]
    """
    latitude
    """

    longitude: typing_extensions.Annotated[
        str, FieldMetadata(alias="Longitude"), pydantic.Field(alias="Longitude", description="longitude")
    ]
    """
    longitude
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
