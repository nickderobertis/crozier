

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_applied_speed_limit_proto_trust_level import GeostoreAppliedSpeedLimitProtoTrustLevel
from .geostore_speed_limit_proto import GeostoreSpeedLimitProto


class GeostoreAppliedSpeedLimitProto(UniversalBaseModel):
    """
    A container for speed limits that allows tagging with a correctness trust level.
    """

    speed_limit: typing_extensions.Annotated[
        typing.Optional[GeostoreSpeedLimitProto],
        FieldMetadata(alias="speedLimit"),
        pydantic.Field(alias="speedLimit", description="The actual speed limit value."),
    ] = None
    """
    The actual speed limit value.
    """

    trust_level: typing_extensions.Annotated[
        typing.Optional[GeostoreAppliedSpeedLimitProtoTrustLevel],
        FieldMetadata(alias="trustLevel"),
        pydantic.Field(alias="trustLevel", description="The level of trust we have in this speed limit value."),
    ] = None
    """
    The level of trust we have in this speed limit value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
