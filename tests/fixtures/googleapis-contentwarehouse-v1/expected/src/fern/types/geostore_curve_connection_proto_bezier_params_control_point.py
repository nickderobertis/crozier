

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreCurveConnectionProtoBezierParamsControlPoint(UniversalBaseModel):
    angle_degrees: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="angleDegrees"),
        pydantic.Field(
            alias="angleDegrees",
            description="We use this parameterization to make curves change predictable when endpoints move. Each point P is defined in terms of the straight edge [S, E] between the start point of the curve S and its end point E. *P / / / S *------------* E Counter-clockwise angle between vector SE and vector SP.",
        ),
    ] = None
    """
    We use this parameterization to make curves change predictable when endpoints move. Each point P is defined in terms of the straight edge [S, E] between the start point of the curve S and its end point E. *P / / / S *------------* E Counter-clockwise angle between vector SE and vector SP.
    """

    distance_multiplier: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="distanceMultiplier"),
        pydantic.Field(alias="distanceMultiplier", description="Distance(S, P) in units of Distance(S, E)."),
    ] = None
    """
    Distance(S, P) in units of Distance(S, E).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
