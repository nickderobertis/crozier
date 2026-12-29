

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_city_json_proto_city_object_geometry import GeostoreCityJsonProtoCityObjectGeometry
from .geostore_city_json_proto_city_object_type import GeostoreCityJsonProtoCityObjectType


class GeostoreCityJsonProtoCityObject(UniversalBaseModel):
    """
    Representation of an object with geometry.
    """

    geometries: typing.Optional[typing.List[GeostoreCityJsonProtoCityObjectGeometry]] = pydantic.Field(default=None)
    """
    Geometries associated with this object.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of this CityObject, which must be unique within this CityJsonProto. The ID does not have a meaning outside this CityJsonProto.
    """

    type: typing.Optional[GeostoreCityJsonProtoCityObjectType] = pydantic.Field(default=None)
    """
    Type of object represented, e.g. building.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
