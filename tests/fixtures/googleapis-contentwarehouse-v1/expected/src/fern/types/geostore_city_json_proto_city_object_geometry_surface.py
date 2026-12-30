

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_city_json_proto_city_object_geometry_multi_point import GeostoreCityJsonProtoCityObjectGeometryMultiPoint


class GeostoreCityJsonProtoCityObjectGeometrySurface(UniversalBaseModel):
    """
    A polygonal surface, composed of a closed exterior loop with optional closed interior loops.
    """

    loops: typing.Optional[typing.List[GeostoreCityJsonProtoCityObjectGeometryMultiPoint]] = pydantic.Field(
        default=None
    )
    """
    The first loop is exterior; any additional are interior.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
