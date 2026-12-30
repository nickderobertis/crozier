

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosVisionObjectrecGeoLocation(UniversalBaseModel):
    """
    The geo-location of a single point, or of the "center" of a group of points.
    """

    altitude_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="altitudeMeters"),
        pydantic.Field(
            alias="altitudeMeters", description="Altitude of the point above the earth's surface, in meters."
        ),
    ] = None
    """
    Altitude of the point above the earth's surface, in meters.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(alias="countryCode", description="Country code string."),
    ] = None
    """
    Country code string.
    """

    from_gps: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fromGps"),
        pydantic.Field(
            alias="fromGps", description="Indicates if the lat/lon above is assumed to come from a GPS device."
        ),
    ] = None
    """
    Indicates if the lat/lon above is assumed to come from a GPS device.
    """

    lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latitude in degrees north. Values south of the equator are negative.
    """

    lat_error_bound: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latErrorBound"),
        pydantic.Field(
            alias="latErrorBound",
            description="When applied to a single point, represents the estimated error bounds of manual geotagging. The estimate is based on size of the bounding box of the map used for manual geotagging. When applied to a group of points, the error bounds represent the dispersion around the group center (lat/lon above). The dispersion in this case is computed as half the interquartile range. Reference: http://en.wikipedia.org/wiki/Interquartile_range (lat +/- lat_error_bound, lng +/- lng_error_bound).",
        ),
    ] = None
    """
    When applied to a single point, represents the estimated error bounds of manual geotagging. The estimate is based on size of the bounding box of the map used for manual geotagging. When applied to a group of points, the error bounds represent the dispersion around the group center (lat/lon above). The dispersion in this case is computed as half the interquartile range. Reference: http://en.wikipedia.org/wiki/Interquartile_range (lat +/- lat_error_bound, lng +/- lng_error_bound).
    """

    lon: typing.Optional[float] = pydantic.Field(default=None)
    """
    Longitude in degrees east. Values west of 0 deg are negative.
    """

    lon_error_bound: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="lonErrorBound"), pydantic.Field(alias="lonErrorBound")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
