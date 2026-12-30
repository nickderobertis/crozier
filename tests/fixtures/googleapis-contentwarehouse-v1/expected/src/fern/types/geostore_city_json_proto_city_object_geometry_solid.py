

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_city_json_proto_city_object_geometry_multi_surface import (
    GeostoreCityJsonProtoCityObjectGeometryMultiSurface,
)


class GeostoreCityJsonProtoCityObjectGeometrySolid(UniversalBaseModel):
    """
    A 3D shape, composed of a watertight exterior shell with optional interior watertight shells.
    """

    shells: typing.Optional[typing.List[GeostoreCityJsonProtoCityObjectGeometryMultiSurface]] = pydantic.Field(
        default=None
    )
    """
    The first shell is exterior; any additional are interior.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
