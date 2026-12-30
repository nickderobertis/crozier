

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .safe_url_proto import SafeUrlProto


class MapTile(UniversalBaseModel):
    """
    Information used to render a map tile image in the proper location on a map.
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[SafeUrlProto],
        FieldMetadata(alias="imageUrl"),
        pydantic.Field(
            alias="imageUrl",
            description="URL to an image file containing an office layout of the user's location for their organization, if one is available. For google.com, this image is from Corp Campus Maps.",
        ),
    ] = None
    """
    URL to an image file containing an office layout of the user's location for their organization, if one is available. For google.com, this image is from Corp Campus Maps.
    """

    tile_x: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="tileX"),
        pydantic.Field(alias="tileX", description="Map tile x coordinate"),
    ] = None
    """
    Map tile x coordinate
    """

    tile_y: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="tileY"),
        pydantic.Field(alias="tileY", description="Map tile y coordinate"),
    ] = None
    """
    Map tile y coordinate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
