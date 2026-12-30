

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_city_json_proto_city_object_geometry_multi_point import GeostoreCityJsonProtoCityObjectGeometryMultiPoint
from .geostore_city_json_proto_city_object_geometry_multi_surface import (
    GeostoreCityJsonProtoCityObjectGeometryMultiSurface,
)
from .geostore_city_json_proto_city_object_geometry_solid import GeostoreCityJsonProtoCityObjectGeometrySolid


class GeostoreCityJsonProtoCityObjectGeometry(UniversalBaseModel):
    """
    Representation of geometry including geometric primitives which are used as building blocks to construct geometries of varying complexity. Geometries vary both in type and in level-of-detail, enabling representation of any shape at any level of granularity. All geometries are ultimately composed of `MultiPoint`s, which reference the actual vertices. Only linear and planar shapes are allowed, no curves or parametric surfaces.
    """

    lod: typing.Optional[str] = pydantic.Field(default=None)
    """
    Level-of-detail (LoD) indicates how intricate the geometric representation is. May be a single digit per CityGML standards or X.Y per TU Delft (visual depiction at https://3d.bk.tudelft.nl/lod/). `CityObject`s may have multiple geometries with the same LoD.
    """

    multipoint: typing.Optional[GeostoreCityJsonProtoCityObjectGeometryMultiPoint] = pydantic.Field(default=None)
    """
    For geometries consisting of a single point, line, or loop.
    """

    multisurface: typing.Optional[GeostoreCityJsonProtoCityObjectGeometryMultiSurface] = pydantic.Field(default=None)
    """
    For geometries consisting of a collection of surfaces.
    """

    solid: typing.Optional[GeostoreCityJsonProtoCityObjectGeometrySolid] = pydantic.Field(default=None)
    """
    For geometries consisting of a watertight 3D shape.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
