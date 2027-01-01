

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geo_coordinates_altitude import GeoCoordinatesAltitude
from .geo_coordinates_latitude import GeoCoordinatesLatitude
from .geo_coordinates_longitude import GeoCoordinatesLongitude


class GeoCoordinates(UniversalBaseModel):
    altitude: typing.Optional[GeoCoordinatesAltitude] = pydantic.Field(default=None)
    """
    Optional. The altitude (height), in feet,  above sea level for the item. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    latitude: typing.Optional[GeoCoordinatesLatitude] = pydantic.Field(default=None)
    """
    Optional. The latitude, in decimal, for the item. Read-only
    """

    longitude: typing.Optional[GeoCoordinatesLongitude] = pydantic.Field(default=None)
    """
    Optional. The longitude, in decimal, for the item. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
