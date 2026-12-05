

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geo_json_bounding_box import GeoJsonBoundingBox
from .geo_json_coordinate import GeoJsonCoordinate
from .geo_json_line_string import GeoJsonLineString
from .geo_json_polygon import GeoJsonPolygon


class GeoJsonGeometry_Point(UniversalBaseModel):
    """
    A GeoJSON geometry object. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    type: typing.Literal["Point"] = "Point"
    coordinates: GeoJsonCoordinate
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJsonGeometry_LineString(UniversalBaseModel):
    """
    A GeoJSON geometry object. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    type: typing.Literal["LineString"] = "LineString"
    coordinates: GeoJsonLineString
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJsonGeometry_Polygon(UniversalBaseModel):
    """
    A GeoJSON geometry object. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    type: typing.Literal["Polygon"] = "Polygon"
    coordinates: GeoJsonPolygon
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJsonGeometry_MultiPoint(UniversalBaseModel):
    """
    A GeoJSON geometry object. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    type: typing.Literal["MultiPoint"] = "MultiPoint"
    coordinates: typing.List[GeoJsonCoordinate]
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJsonGeometry_MultiLineString(UniversalBaseModel):
    """
    A GeoJSON geometry object. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    type: typing.Literal["MultiLineString"] = "MultiLineString"
    coordinates: typing.List[GeoJsonLineString]
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJsonGeometry_MultiPolygon(UniversalBaseModel):
    """
    A GeoJSON geometry object. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    type: typing.Literal["MultiPolygon"] = "MultiPolygon"
    coordinates: typing.List[GeoJsonPolygon]
    bbox: typing.Optional[GeoJsonBoundingBox] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GeoJsonGeometry = typing_extensions.Annotated[
    typing.Union[
        GeoJsonGeometry_Point,
        GeoJsonGeometry_LineString,
        GeoJsonGeometry_Polygon,
        GeoJsonGeometry_MultiPoint,
        GeoJsonGeometry_MultiLineString,
        GeoJsonGeometry_MultiPolygon,
    ],
    pydantic.Field(discriminator="type"),
]
