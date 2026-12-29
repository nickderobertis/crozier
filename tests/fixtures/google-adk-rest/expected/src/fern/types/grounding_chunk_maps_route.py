

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroundingChunkMapsRoute(UniversalBaseModel):
    """
    Route information from Google Maps.

    This data type is not supported in Gemini API.
    """

    distance_meters: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="distanceMeters"),
        pydantic.Field(alias="distanceMeters", description="The total distance of the route, in meters."),
    ] = None
    """
    The total distance of the route, in meters.
    """

    duration: typing.Optional[str] = pydantic.Field(default=None)
    """
    The total duration of the route.
    """

    encoded_polyline: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedPolyline"),
        pydantic.Field(
            alias="encodedPolyline",
            description="An encoded polyline of the route. See https://developers.google.com/maps/documentation/utilities/polylinealgorithm",
        ),
    ] = None
    """
    An encoded polyline of the route. See https://developers.google.com/maps/documentation/utilities/polylinealgorithm
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
