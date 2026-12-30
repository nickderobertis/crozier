

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_curve_connection_proto_bezier_params_control_point import (
    GeostoreCurveConnectionProtoBezierParamsControlPoint,
)


class GeostoreCurveConnectionProtoBezierParams(UniversalBaseModel):
    control_point: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreCurveConnectionProtoBezierParamsControlPoint]],
        FieldMetadata(alias="controlPoint"),
        pydantic.Field(
            alias="controlPoint",
            description="Internal Bezier handles. One can be used for a quadratic curve, two for cubic Beziers.",
        ),
    ] = None
    """
    Internal Bezier handles. One can be used for a quadratic curve, two for cubic Beziers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
