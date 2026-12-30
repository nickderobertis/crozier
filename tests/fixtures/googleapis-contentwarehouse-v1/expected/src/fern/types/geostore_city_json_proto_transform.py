

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_city_json_proto_transform_translate import GeostoreCityJsonProtoTransformTranslate


class GeostoreCityJsonProtoTransform(UniversalBaseModel):
    """
    Information for transforming a point from an "old" to "new" coordinate frame. Applied as follows: vertex_new = scale * vertex_old + translate
    """

    scale: typing.Optional[float] = pydantic.Field(default=None)
    """
    Relative scale of the vertices in the new coordinate system relative to the old coordinate system. Applies to all three x,y,z coordinates.
    """

    translate: typing.Optional[GeostoreCityJsonProtoTransformTranslate] = pydantic.Field(default=None)
    """
    Offset of each vertex in the new coordinate system relative to the old coordinate system.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
