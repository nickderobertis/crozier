

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreSlopeProto(UniversalBaseModel):
    slope_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="slopeValue"),
        pydantic.Field(
            alias="slopeValue",
            description="Slope value as elevation change divided by horizontal distance, in the format of decimal, e.g., ‘0.1234’ means a 12.34% slope. If a slope_value is unset, it indicates we don’t have enough information to compute slope at this location.",
        ),
    ] = None
    """
    Slope value as elevation change divided by horizontal distance, in the format of decimal, e.g., ‘0.1234’ means a 12.34% slope. If a slope_value is unset, it indicates we don’t have enough information to compute slope at this location.
    """

    start_point_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="startPointFraction"),
        pydantic.Field(
            alias="startPointFraction",
            description="Indicates how far along the segment this slope value starts to apply, in the format of decimal between 0 and 1.",
        ),
    ] = None
    """
    Indicates how far along the segment this slope value starts to apply, in the format of decimal between 0 and 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
