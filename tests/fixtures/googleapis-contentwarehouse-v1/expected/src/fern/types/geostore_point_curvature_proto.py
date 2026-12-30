

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_point_curvature_proto_curvature_status import GeostorePointCurvatureProtoCurvatureStatus


class GeostorePointCurvatureProto(UniversalBaseModel):
    curvature_status: typing_extensions.Annotated[
        typing.Optional[GeostorePointCurvatureProtoCurvatureStatus],
        FieldMetadata(alias="curvatureStatus"),
        pydantic.Field(alias="curvatureStatus"),
    ] = None
    radians_per_meter: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="radiansPerMeter"),
        pydantic.Field(
            alias="radiansPerMeter",
            description="Curvature in radians per meter. Negative is a curve to the left and positive is a curve to the right.",
        ),
    ] = None
    """
    Curvature in radians per meter. Negative is a curve to the left and positive is a curve to the right.
    """

    start_point_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="startPointFraction"),
        pydantic.Field(
            alias="startPointFraction",
            description="How far along the line this curvature value starts to apply, in the format of decimal between 0 and 1.",
        ),
    ] = None
    """
    How far along the line this curvature value starts to apply, in the format of decimal between 0 and 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
