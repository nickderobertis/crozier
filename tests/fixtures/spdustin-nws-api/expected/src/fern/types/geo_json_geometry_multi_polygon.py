

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geo_json_bounding_box import GeoJsonBoundingBox
from .geo_json_polygon import GeoJsonPolygon


class GeoJsonGeometryMultiPolygon(UniversalBaseModel):
    coordinates: typing.List[GeoJsonPolygon]
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
