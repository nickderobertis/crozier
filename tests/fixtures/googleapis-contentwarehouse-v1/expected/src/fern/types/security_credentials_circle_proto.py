

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsCircleProto(UniversalBaseModel):
    """
    Represents a Google+ Circle. Currently (12/2011), a Circle is identical to the ContactGroup with matching parameters, but Circle must only be used for true Circles and not other Focus groups, and should be preferred over ContactGroup where applicable. Soon it may become more efficient to check membership in a Circle than in a ContactGroup (see http://go/superglue). Support for this principal type is currently (12/2011) incomplete -- e.g., Keystore does not support it yet (see b/5703421).
    """

    circle_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="circleId"),
        pydantic.Field(
            alias="circleId",
            description="Circle ID is unique only relative to the owner's Gaia ID. Currently required.",
        ),
    ] = None
    """
    Circle ID is unique only relative to the owner's Gaia ID. Currently required.
    """

    owner_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ownerGaiaId"),
        pydantic.Field(alias="ownerGaiaId", description="The owner of the circle. Currently required."),
    ] = None
    """
    The owner of the circle. Currently required.
    """

    required_consistency_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requiredConsistencyTimestampUsec"),
        pydantic.Field(
            alias="requiredConsistencyTimestampUsec",
            description="If present, then tests for membership in this circle must use data known to be at least as fresh as the given (FBS-assigned) timestamp. See http://go/fbs-consistent-read-after-important-write Before using this, be sure that any service checking authorization against this circle supports checking consistency timestamps. For example, as of 12/2011, Keystore only supports this for the Moonshine configuration, and in others authorization checks will fail if the timestamp is present.",
        ),
    ] = None
    """
    If present, then tests for membership in this circle must use data known to be at least as fresh as the given (FBS-assigned) timestamp. See http://go/fbs-consistent-read-after-important-write Before using this, be sure that any service checking authorization against this circle supports checking consistency timestamps. For example, as of 12/2011, Keystore only supports this for the Moonshine configuration, and in others authorization checks will fail if the timestamp is present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
