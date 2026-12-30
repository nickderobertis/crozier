

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsContactGroupProto(UniversalBaseModel):
    """
    A group of contacts for a given user, as described in http://cs/p#google3/focus/backend/proto/backend.proto Historically (and in still-existing ACLs), this was used to represent Google+ circles as well as contact groups, but this use is now deprecated. New code should use the CIRCLE principal type to represent Google+ circles.
    """

    group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupId"),
        pydantic.Field(alias="groupId", description="Group ID is unique only relative to the owner's Gaia ID."),
    ] = None
    """
    Group ID is unique only relative to the owner's Gaia ID.
    """

    owner_gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ownerGaiaId"), pydantic.Field(alias="ownerGaiaId")
    ] = None
    required_consistency_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requiredConsistencyTimestampUsec"),
        pydantic.Field(
            alias="requiredConsistencyTimestampUsec",
            description="If present, then tests for membership in this ContactGroup must use data known to be at least as fresh as the given (FBS-assigned) timestamp. See http://go/fbs-consistent-read-after-important-write Before using this, be sure that any service checking authorization against this group supports checking consistency timestamps. For example, as of 12/2011, Keystore only supports this for the Moonshine configuration, and in others authorization checks will fail if the timestamp is present.",
        ),
    ] = None
    """
    If present, then tests for membership in this ContactGroup must use data known to be at least as fresh as the given (FBS-assigned) timestamp. See http://go/fbs-consistent-read-after-important-write Before using this, be sure that any service checking authorization against this group supports checking consistency timestamps. For example, as of 12/2011, Keystore only supports this for the Moonshine configuration, and in others authorization checks will fail if the timestamp is present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
