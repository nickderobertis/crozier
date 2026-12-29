

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_curve_connection_proto_bezier_params import GeostoreCurveConnectionProtoBezierParams
from .geostore_curve_connection_proto_circle_params import GeostoreCurveConnectionProtoCircleParams
from .geostore_curve_connection_proto_type import GeostoreCurveConnectionProtoType


class GeostoreCurveConnectionProto(UniversalBaseModel):
    """
    Protocol buffer describing a curve that connects two externally specified endpoints.
    """

    bezier_params: typing_extensions.Annotated[
        typing.Optional[GeostoreCurveConnectionProtoBezierParams],
        FieldMetadata(alias="bezierParams"),
        pydantic.Field(alias="bezierParams"),
    ] = None
    circle_params: typing_extensions.Annotated[
        typing.Optional[GeostoreCurveConnectionProtoCircleParams],
        FieldMetadata(alias="circleParams"),
        pydantic.Field(alias="circleParams"),
    ] = None
    type: typing.Optional[GeostoreCurveConnectionProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
