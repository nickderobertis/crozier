

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_city_json_proto_city_object import GeostoreCityJsonProtoCityObject
from .geostore_city_json_proto_transform import GeostoreCityJsonProtoTransform


class GeostoreCityJsonProto(UniversalBaseModel):
    """
    CityJsonProto is a custom proto representation of the portion of the CityJSON spec (https://www.cityjson.org/) relevant to internal projects. See go/cityjsonproto-design for more information about the modeling and design decisions implemented here. LINT.IfChange
    """

    city_objects: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreCityJsonProtoCityObject]],
        FieldMetadata(alias="cityObjects"),
        pydantic.Field(alias="cityObjects", description="City objects associated with this CityJsonProto."),
    ] = None
    """
    City objects associated with this CityJsonProto.
    """

    transform: typing.Optional[GeostoreCityJsonProtoTransform] = pydantic.Field(default=None)
    """
    Spec for converting vertices from a local coordinate system in arbitrary units to ECEF coordinates in meters (https://en.wikipedia.org/wiki/Earth-centered,_Earth-fixed_coordinate_system).
    """

    vertex_xyz: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="vertexXyz"),
        pydantic.Field(
            alias="vertexXyz",
            description="Vertices as local coordinates represented as a flattened list: [x1,y1,z1,x2,y2,z2,x3,y3,z3]. Vertices are relative to a local coordinate system and rounded to their nearest integer value. See `transform` for how vertices can be transformed from a local coordinate system into an Earth-centered, Earth-fixed coordinate system. Vertices are flattened for space efficiency, memory locality, and processing performance. To access the x,y,z coordinates of vertex N, read the values at indices 3N, 3N+1, and 3N+2.",
        ),
    ] = None
    """
    Vertices as local coordinates represented as a flattened list: [x1,y1,z1,x2,y2,z2,x3,y3,z3]. Vertices are relative to a local coordinate system and rounded to their nearest integer value. See `transform` for how vertices can be transformed from a local coordinate system into an Earth-centered, Earth-fixed coordinate system. Vertices are flattened for space efficiency, memory locality, and processing performance. To access the x,y,z coordinates of vertex N, read the values at indices 3N, 3N+1, and 3N+2.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
