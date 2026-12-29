

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_dynamite_shared_organization_info import AppsDynamiteSharedOrganizationInfo
from .apps_dynamite_shared_segmented_membership_counts import AppsDynamiteSharedSegmentedMembershipCounts
from .social_graph_wire_proto_peopleapi_extension_dynamite_extended_data_dnd_state import (
    SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataDndState,
)
from .social_graph_wire_proto_peopleapi_extension_dynamite_extended_data_entity_type import (
    SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType,
)
from .social_graph_wire_proto_peopleapi_extension_dynamite_extended_data_presence import (
    SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence,
)


class SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedData(UniversalBaseModel):
    """
    Dynamite-related extension data.
    """

    avatar_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avatarUrl"),
        pydantic.Field(
            alias="avatarUrl", description="Avatar image URL for a Google Group, based on the member count."
        ),
    ] = None
    """
    Avatar image URL for a Google Group, based on the member count.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short description of this bot. Only set if EntityType == BOT.
    """

    developer_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="developerName"),
        pydantic.Field(
            alias="developerName", description="Display name of bot developer. Only set if EntityType == BOT."
        ),
    ] = None
    """
    Display name of bot developer. Only set if EntityType == BOT.
    """

    dnd_state: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataDndState],
        FieldMetadata(alias="dndState"),
        pydantic.Field(alias="dndState"),
    ] = None
    entity_type: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType],
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType"),
    ] = None
    is_membership_visible_to_caller: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMembershipVisibleToCaller"),
        pydantic.Field(
            alias="isMembershipVisibleToCaller",
            description="Whether caller has visibility into the direct members of the roster. NEXT TAG: 11",
        ),
    ] = None
    """
    Whether caller has visibility into the direct members of the roster. NEXT TAG: 11
    """

    member_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="memberCount"),
        pydantic.Field(
            alias="memberCount",
            description="DEPRECATED: use segmented_membership_counts instead. Number of members (direct or indirect) in a Google Group. Only an estimate for large groups (currently > 1K direct / indirect members).",
        ),
    ] = None
    """
    DEPRECATED: use segmented_membership_counts instead. Number of members (direct or indirect) in a Google Group. Only an estimate for large groups (currently > 1K direct / indirect members).
    """

    organization_info: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteSharedOrganizationInfo],
        FieldMetadata(alias="organizationInfo"),
        pydantic.Field(alias="organizationInfo"),
    ] = None
    presence: typing.Optional[SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence] = None
    segmented_membership_counts: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteSharedSegmentedMembershipCounts],
        FieldMetadata(alias="segmentedMembershipCounts"),
        pydantic.Field(
            alias="segmentedMembershipCounts",
            description="Represents the direct membership counts of a Google Group. May contain counts based on member type and membership state.",
        ),
    ] = None
    """
    Represents the direct membership counts of a Google Group. May contain counts based on member type and membership state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
