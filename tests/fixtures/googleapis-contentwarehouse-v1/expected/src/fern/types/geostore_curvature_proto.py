

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_point_curvature_proto import GeostorePointCurvatureProto


class GeostoreCurvatureProto(UniversalBaseModel):
    point_curvature: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePointCurvatureProto]],
        FieldMetadata(alias="pointCurvature"),
        pydantic.Field(
            alias="pointCurvature",
            description="Curvature values at points along the flowline. A linear interpolation between two successive points will yield the curvature value at intermediate points.",
        ),
    ] = None
    """
    Curvature values at points along the flowline. A linear interpolation between two successive points will yield the curvature value at intermediate points.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
