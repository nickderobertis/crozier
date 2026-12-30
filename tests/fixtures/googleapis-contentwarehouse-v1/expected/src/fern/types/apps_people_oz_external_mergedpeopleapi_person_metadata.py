

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_affinity import AppsPeopleOzExternalMergedpeopleapiAffinity
from .apps_people_oz_external_mergedpeopleapi_best_display_name import (
    AppsPeopleOzExternalMergedpeopleapiBestDisplayName,
)
from .apps_people_oz_external_mergedpeopleapi_device_contact_info import (
    AppsPeopleOzExternalMergedpeopleapiDeviceContactInfo,
)
from .apps_people_oz_external_mergedpeopleapi_identity_info import AppsPeopleOzExternalMergedpeopleapiIdentityInfo
from .apps_people_oz_external_mergedpeopleapi_person_metadata_block_type_item import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataBlockTypeItem,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_custom_response_masking_type import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataCustomResponseMaskingType,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_incoming_block_type_item import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataIncomingBlockTypeItem,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_model import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataModel,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_object_type import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataObjectType,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_owner_user_type_item import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataOwnerUserTypeItem,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_plus_page_type import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata_scoring_info import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataScoringInfo,
)
from .apps_people_oz_external_mergedpeopleapi_profile_owner_stats import (
    AppsPeopleOzExternalMergedpeopleapiProfileOwnerStats,
)
from .apps_people_oz_external_mergedpeopleapi_user_visible_stats import (
    AppsPeopleOzExternalMergedpeopleapiUserVisibleStats,
)


class AppsPeopleOzExternalMergedpeopleapiPersonMetadata(UniversalBaseModel):
    """
    Metadata for the entire Person resource.
    """

    affinity: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiAffinity]] = pydantic.Field(default=None)
    """
    Affinities associated with the person, with respect to the requester.
    """

    attribution: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Populated when the data for the MergedPerson comes from a 3rd party provider or data source. Clients must display these attributions to the user if they are present. NOTE: This field is only relevant when requesting the following containers: - PLACE (data read from Maps)
    """

    best_display_name: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiBestDisplayName],
        FieldMetadata(alias="bestDisplayName"),
        pydantic.Field(
            alias="bestDisplayName",
            description="The best name to use for this person for user-facing display. See go/people-api-howto:names for details about how this field is computed. In many cases this will simply be Person.name[0]. However, Person.name returns only explicit Name fields, but other fields maybe usable as a name (for example: nicknames, file_as, ...). `best_display_name` will be calculated from all fields in storage which are usable as a name, even fields which are not explicitly requested in the MergedPerson result. See go/javagoog/apps/tacotown/socialgraph/entity/PersonNameFormatter.java",
        ),
    ] = None
    """
    The best name to use for this person for user-facing display. See go/people-api-howto:names for details about how this field is computed. In many cases this will simply be Person.name[0]. However, Person.name returns only explicit Name fields, but other fields maybe usable as a name (for example: nicknames, file_as, ...). `best_display_name` will be calculated from all fields in storage which are usable as a name, even fields which are not explicitly requested in the MergedPerson result. See go/javagoog/apps/tacotown/socialgraph/entity/PersonNameFormatter.java
    """

    block_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPersonMetadataBlockTypeItem]],
        FieldMetadata(alias="blockType"),
        pydantic.Field(
            alias="blockType",
            description="DEPRECATED. Indicates whether the profile owner has blocked this person. Please use `person.read_only_profile_info.block_type` instead.",
        ),
    ] = None
    """
    DEPRECATED. Indicates whether the profile owner has blocked this person. Please use `person.read_only_profile_info.block_type` instead.
    """

    circle_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="circleId"),
        pydantic.Field(alias="circleId", description="DEPRECATED. The circles the person belongs to."),
    ] = None
    """
    DEPRECATED. The circles the person belongs to.
    """

    contact_group_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="contactGroupId"),
        pydantic.Field(
            alias="contactGroupId",
            description="DEPRECATED. Please use `person.contact_group_memberships` instead. The contact groups the person belongs to.",
        ),
    ] = None
    """
    DEPRECATED. Please use `person.contact_group_memberships` instead. The contact groups the person belongs to.
    """

    contact_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="contactId"),
        pydantic.Field(alias="contactId", description="The IDs of all contacts contributing to this person."),
    ] = None
    """
    The IDs of all contacts contributing to this person.
    """

    custom_response_masking_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonMetadataCustomResponseMaskingType],
        FieldMetadata(alias="customResponseMaskingType"),
        pydantic.Field(
            alias="customResponseMaskingType",
            description="DEPRECATED. Customized masking of the response similar to the legacy People2RequestMask People2Params request message. NOTE: This param is inherently client-specific, limited to specific legacy clients, and not open to new usage. NOTE: Effects may be applied to a subset of people in the response.",
        ),
    ] = None
    """
    DEPRECATED. Customized masking of the response similar to the legacy People2RequestMask People2Params request message. NOTE: This param is inherently client-specific, limited to specific legacy clients, and not open to new usage. NOTE: Effects may be applied to a subset of people in the response.
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    For sync requests (i.e., changed since the provided sync_token), indicates the resource is a tombstone for a Person resource that has been entirely deleted.
    """

    deprecated_blocked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="deprecatedBlocked"),
        pydantic.Field(
            alias="deprecatedBlocked",
            description="DEPRECATED. Please use `person.read_only_profile_info.block_type` instead.",
        ),
    ] = None
    """
    DEPRECATED. Please use `person.read_only_profile_info.block_type` instead.
    """

    deprecated_membership_circle_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedMembershipCircleId"),
        pydantic.Field(
            alias="deprecatedMembershipCircleId", description="DEPRECATED. This field is no longer populated or read."
        ),
    ] = None
    """
    DEPRECATED. This field is no longer populated or read.
    """

    deprecated_membership_contact_group_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedMembershipContactGroupId"),
        pydantic.Field(
            alias="deprecatedMembershipContactGroupId",
            description="DEPRECATED. This field is no longer populated or read.",
        ),
    ] = None
    """
    DEPRECATED. This field is no longer populated or read.
    """

    device_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiDeviceContactInfo]],
        FieldMetadata(alias="deviceContactInfo"),
        pydantic.Field(
            alias="deviceContactInfo",
            description="Info about the aggregated device contacts. When the person contains RAW_DEVICE_CONTACT containers, each DeviceContactInfo represents a single aggregate device contact made up of one or more raw device contacts.",
        ),
    ] = None
    """
    Info about the aggregated device contacts. When the person contains RAW_DEVICE_CONTACT containers, each DeviceContactInfo represents a single aggregate device contact made up of one or more raw device contacts.
    """

    identity_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiIdentityInfo],
        FieldMetadata(alias="identityInfo"),
        pydantic.Field(
            alias="identityInfo",
            description="Detailed metadata about the lookup IDs and data sources included in a MergedPerson result.",
        ),
    ] = None
    """
    Detailed metadata about the lookup IDs and data sources included in a MergedPerson result.
    """

    in_viewer_domain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inViewerDomain"),
        pydantic.Field(
            alias="inViewerDomain",
            description="DEPRECATED. Indicates whether this person is in the same domain as the viewer. For proxying trust between two users based on organization membership, see: - go/flex-orgs-platform - go/flex-orgs-compliance-handbook (especially http://shortn/_ChwfAY36Ys)",
        ),
    ] = None
    """
    DEPRECATED. Indicates whether this person is in the same domain as the viewer. For proxying trust between two users based on organization membership, see: - go/flex-orgs-platform - go/flex-orgs-compliance-handbook (especially http://shortn/_ChwfAY36Ys)
    """

    incoming_block_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPersonMetadataIncomingBlockTypeItem]],
        FieldMetadata(alias="incomingBlockType"),
        pydantic.Field(
            alias="incomingBlockType",
            description="DEPRECATED. Indicates whether this person is blocking the profile owner. Please use `person.read_only_profile_info.incoming_block_type` instead.",
        ),
    ] = None
    """
    DEPRECATED. Indicates whether this person is blocking the profile owner. Please use `person.read_only_profile_info.incoming_block_type` instead.
    """

    last_update_time_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdateTimeMicros"),
        pydantic.Field(
            alias="lastUpdateTimeMicros",
            description="DEPRECATED. The last update timestamps for the constituent components of this person are available in `identity_info.source_ids`. The time of the most recent change to this person, in !!!NANOS!!! (due to a bug). May be a change to any of the underlying parts of the person (profile, contact, etc.). Not guaranteed to be the timestamp of the most recent change, due to limitations in the backend. This field is not fully deprecated for backend container-specific storage services like ProfileService which lack identity_info. The use is still discouraged in such systems and they should prefer to use the `last_update_time` field of this message instead.",
        ),
    ] = None
    """
    DEPRECATED. The last update timestamps for the constituent components of this person are available in `identity_info.source_ids`. The time of the most recent change to this person, in !!!NANOS!!! (due to a bug). May be a change to any of the underlying parts of the person (profile, contact, etc.). Not guaranteed to be the timestamp of the most recent change, due to limitations in the backend. This field is not fully deprecated for backend container-specific storage services like ProfileService which lack identity_info. The use is still discouraged in such systems and they should prefer to use the `last_update_time` field of this message instead.
    """

    model: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonMetadataModel] = pydantic.Field(default=None)
    """
    The person model that is used to construct this person.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonMetadataObjectType],
        FieldMetadata(alias="objectType"),
        pydantic.Field(alias="objectType", description="DEPRECATED."),
    ] = None
    """
    DEPRECATED.
    """

    owner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ownerId"),
        pydantic.Field(
            alias="ownerId", description="DEPRECATED. Please use `person.read_only_profile_info.owner_id` instead."
        ),
    ] = None
    """
    DEPRECATED. Please use `person.read_only_profile_info.owner_id` instead.
    """

    owner_user_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPersonMetadataOwnerUserTypeItem]],
        FieldMetadata(alias="ownerUserType"),
        pydantic.Field(
            alias="ownerUserType",
            description="DEPRECATED. See `person.read_only_profile_info.owner_user_type` instead.",
        ),
    ] = None
    """
    DEPRECATED. See `person.read_only_profile_info.owner_user_type` instead.
    """

    plus_page_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType],
        FieldMetadata(alias="plusPageType"),
        pydantic.Field(alias="plusPageType", description="DEPRECATED. Please use `Person.plus_page_info` instead."),
    ] = None
    """
    DEPRECATED. Please use `Person.plus_page_info` instead.
    """

    previous_person_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="previousPersonId"),
        pydantic.Field(alias="previousPersonId", description="DEPRECATED. This field is no longer populated or read."),
    ] = None
    """
    DEPRECATED. This field is no longer populated or read.
    """

    profile_owner_stats: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiProfileOwnerStats],
        FieldMetadata(alias="profileOwnerStats"),
        pydantic.Field(
            alias="profileOwnerStats",
            description="DEPRECATED. Stats/counters pertaining to followers and incoming edges. Please use `person.read_only_profile_info.profile_owner_stats` instead.",
        ),
    ] = None
    """
    DEPRECATED. Stats/counters pertaining to followers and incoming edges. Please use `person.read_only_profile_info.profile_owner_stats` instead.
    """

    scoring_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonMetadataScoringInfo],
        FieldMetadata(alias="scoringInfo"),
        pydantic.Field(
            alias="scoringInfo", description="Contact people-directory-dev-team@ if you want to use this field."
        ),
    ] = None
    """
    Contact people-directory-dev-team@ if you want to use this field.
    """

    user_visible_stats: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiUserVisibleStats],
        FieldMetadata(alias="userVisibleStats"),
        pydantic.Field(alias="userVisibleStats", description="DEPRECATED. This field is no longer populated or read."),
    ] = None
    """
    DEPRECATED. This field is no longer populated or read.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
