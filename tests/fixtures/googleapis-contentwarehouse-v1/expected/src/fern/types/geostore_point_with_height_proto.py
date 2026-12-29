

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_point_proto import GeostorePointProto


class GeostorePointWithHeightProto(UniversalBaseModel):
    """
    PointWithHeightProto encodes lat/lng through PointProto and contains altitude information.
    """

    altitude_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="altitudeMeters"),
        pydantic.Field(
            alias="altitudeMeters", description="Altitude of this point is assumed to be relative to the ground level."
        ),
    ] = None
    """
    Altitude of this point is assumed to be relative to the ground level.
    """

    point: typing.Optional[GeostorePointProto] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
