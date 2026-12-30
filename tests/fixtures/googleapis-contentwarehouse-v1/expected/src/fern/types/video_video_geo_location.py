

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoVideoGeoLocation(UniversalBaseModel):
    """
    Generic geo-location information. This is error-prone due to the fact that is uses signed integer fields, which are not supported by proto1 API and are cast to unsigned integers. Consider using the metadata_util function directly, which fills out a version 2 API proto.
    """

    altitude_e2: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="altitudeE2"),
        pydantic.Field(
            alias="altitudeE2",
            description="Altitude is in meters and multiplied by 100 (i.e., in centimeters). Up till 10 km this fits in 3 bytes.",
        ),
    ] = None
    """
    Altitude is in meters and multiplied by 100 (i.e., in centimeters). Up till 10 km this fits in 3 bytes.
    """

    latitude_e7: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="latitudeE7"),
        pydantic.Field(
            alias="latitudeE7",
            description="Latitude and longitude are in degrees and multiplied by 10^7. This gives the worst precision of about 1 cm at the equator.",
        ),
    ] = None
    """
    Latitude and longitude are in degrees and multiplied by 10^7. This gives the worst precision of about 1 cm at the equator.
    """

    longitude_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="longitudeE7"), pydantic.Field(alias="longitudeE7")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
