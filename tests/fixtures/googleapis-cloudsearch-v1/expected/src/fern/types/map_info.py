

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .map_tile import MapTile
from .safe_url_proto import SafeUrlProto


class MapInfo(UniversalBaseModel):
    """
    Geo information used for rendering a map that shows the user's work location.
    """

    lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latitude in degrees
    """

    location_url: typing_extensions.Annotated[
        typing.Optional[SafeUrlProto],
        FieldMetadata(alias="locationUrl"),
        pydantic.Field(
            alias="locationUrl",
            description="URL to a view of a map centered on the user's work location in Campus Maps (for google.com) or Google Maps (external).",
        ),
    ] = None
    """
    URL to a view of a map centered on the user's work location in Campus Maps (for google.com) or Google Maps (external).
    """

    long_: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="long"),
        pydantic.Field(alias="long", description="Longitude in degrees"),
    ] = None
    """
    Longitude in degrees
    """

    map_tile: typing_extensions.Annotated[
        typing.Optional[typing.List[MapTile]],
        FieldMetadata(alias="mapTile"),
        pydantic.Field(alias="mapTile", description="MapTiles for the area around a user's work location"),
    ] = None
    """
    MapTiles for the area around a user's work location
    """

    zoom: typing.Optional[int] = pydantic.Field(default=None)
    """
    The zoom level of the map. A constant zoom value of 18 is used for now to match the zoom of the map shown on a Moma Teams Profile page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
