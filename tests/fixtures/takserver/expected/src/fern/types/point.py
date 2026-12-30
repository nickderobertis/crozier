

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .coordinate_sequence import CoordinateSequence
from .envelope import Envelope
from .geometry_factory import GeometryFactory
from .precision_model import PrecisionModel


class Point(UniversalBaseModel):
    envelope: typing.Optional["Geometry"] = None
    factory: typing.Optional[GeometryFactory] = None
    user_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="userData"), pydantic.Field(alias="userData")
    ] = None
    coordinates: typing.Optional[typing.List["Coordinate"]] = None
    dimension: typing.Optional[int] = None
    empty: typing.Optional[bool] = None
    x: typing.Optional[float] = None
    y: typing.Optional[float] = None
    geometry_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="geometryType"), pydantic.Field(alias="geometryType")
    ] = None
    coordinate: typing.Optional["Coordinate"] = None
    num_points: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numPoints"), pydantic.Field(alias="numPoints")
    ] = None
    simple: typing.Optional[bool] = None
    boundary: typing.Optional["Geometry"] = None
    boundary_dimension: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="boundaryDimension"), pydantic.Field(alias="boundaryDimension")
    ] = None
    coordinate_sequence: typing_extensions.Annotated[
        typing.Optional[CoordinateSequence],
        FieldMetadata(alias="coordinateSequence"),
        pydantic.Field(alias="coordinateSequence"),
    ] = None
    length: typing.Optional[float] = None
    valid: typing.Optional[bool] = None
    srid: typing.Optional[int] = None
    num_geometries: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numGeometries"), pydantic.Field(alias="numGeometries")
    ] = None
    precision_model: typing_extensions.Annotated[
        typing.Optional[PrecisionModel], FieldMetadata(alias="precisionModel"), pydantic.Field(alias="precisionModel")
    ] = None
    rectangle: typing.Optional[bool] = None
    area: typing.Optional[float] = None
    centroid: typing.Optional["Point"] = None
    interior_point: typing_extensions.Annotated[
        typing.Optional["Point"], FieldMetadata(alias="interiorPoint"), pydantic.Field(alias="interiorPoint")
    ] = None
    envelope_internal: typing_extensions.Annotated[
        typing.Optional[Envelope], FieldMetadata(alias="envelopeInternal"), pydantic.Field(alias="envelopeInternal")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geometry import Geometry
from .coordinate import Coordinate

update_forward_refs(Point, Coordinate=Coordinate, Geometry=Geometry)
