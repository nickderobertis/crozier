

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_city_json_proto_city_object_geometry_surface import GeostoreCityJsonProtoCityObjectGeometrySurface


class GeostoreCityJsonProtoCityObjectGeometryMultiSurface(UniversalBaseModel):
    """
    A collection of arbitrary surfaces that have no prescribed topological relationship.
    """

    surfaces: typing.Optional[typing.List[GeostoreCityJsonProtoCityObjectGeometrySurface]] = pydantic.Field(
        default=None
    )
    """
    All surfaces are standalone entities with no relationship to each other.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
