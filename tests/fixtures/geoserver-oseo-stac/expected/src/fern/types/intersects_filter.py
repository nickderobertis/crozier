

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class IntersectsFilter(UniversalBaseModel):
    """
    Only returns items that intersect with the provided polygon.
    """

    intersects: typing.Optional["GeometryGeoJson"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geometry_geo_json import GeometryGeoJson
from .geometrycollection_geo_json import GeometrycollectionGeoJson

update_forward_refs(
    IntersectsFilter, GeometryGeoJson=GeometryGeoJson, GeometrycollectionGeoJson=GeometrycollectionGeoJson
)
