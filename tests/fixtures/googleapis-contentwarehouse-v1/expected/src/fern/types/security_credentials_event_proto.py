

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsEventProto(UniversalBaseModel):
    """
    Represents the invitees or other users associated with a Google+ Event (see http://goto/events-backend-design).
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eventId"),
        pydantic.Field(
            alias="eventId", description="Event IDs consist of alphanumeric characters and colons. Currently required."
        ),
    ] = None
    """
    Event IDs consist of alphanumeric characters and colons. Currently required.
    """

    member_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="memberType"),
        pydantic.Field(
            alias="memberType",
            description='The type of Event members to consider, e.g. "all members" vs. "owners" vs. "admins". These are defined by legacy_relation_id values in social.graph.storage.EdgeTypeEnum.EdgeType enum options in social/graph/storage/proto/id.proto. See event.pb (defined in production/config/cdd/socialgraph/mixer_config/prod/node_type_config) for all valid edge types associated with event. Currently required.',
        ),
    ] = None
    """
    The type of Event members to consider, e.g. "all members" vs. "owners" vs. "admins". These are defined by legacy_relation_id values in social.graph.storage.EdgeTypeEnum.EdgeType enum options in social/graph/storage/proto/id.proto. See event.pb (defined in production/config/cdd/socialgraph/mixer_config/prod/node_type_config) for all valid edge types associated with event. Currently required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
