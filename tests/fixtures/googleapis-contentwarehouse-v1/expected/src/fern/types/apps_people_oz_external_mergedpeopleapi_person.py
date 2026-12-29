

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about import AppsPeopleOzExternalMergedpeopleapiAbout
from .apps_people_oz_external_mergedpeopleapi_address import AppsPeopleOzExternalMergedpeopleapiAddress
from .apps_people_oz_external_mergedpeopleapi_age_range_type import AppsPeopleOzExternalMergedpeopleapiAgeRangeType
from .apps_people_oz_external_mergedpeopleapi_birthday import AppsPeopleOzExternalMergedpeopleapiBirthday
from .apps_people_oz_external_mergedpeopleapi_bragging_rights import AppsPeopleOzExternalMergedpeopleapiBraggingRights
from .apps_people_oz_external_mergedpeopleapi_calendar import AppsPeopleOzExternalMergedpeopleapiCalendar
from .apps_people_oz_external_mergedpeopleapi_certified_born_before import (
    AppsPeopleOzExternalMergedpeopleapiCertifiedBornBefore,
)
from .apps_people_oz_external_mergedpeopleapi_circle_membership import (
    AppsPeopleOzExternalMergedpeopleapiCircleMembership,
)
from .apps_people_oz_external_mergedpeopleapi_client_data import AppsPeopleOzExternalMergedpeopleapiClientData
from .apps_people_oz_external_mergedpeopleapi_communication_email import (
    AppsPeopleOzExternalMergedpeopleapiCommunicationEmail,
)
from .apps_people_oz_external_mergedpeopleapi_connection_reminder import (
    AppsPeopleOzExternalMergedpeopleapiConnectionReminder,
)
from .apps_people_oz_external_mergedpeopleapi_contact_create_context_info import (
    AppsPeopleOzExternalMergedpeopleapiContactCreateContextInfo,
)
from .apps_people_oz_external_mergedpeopleapi_contact_edit_context_info import (
    AppsPeopleOzExternalMergedpeopleapiContactEditContextInfo,
)
from .apps_people_oz_external_mergedpeopleapi_contact_group_membership import (
    AppsPeopleOzExternalMergedpeopleapiContactGroupMembership,
)
from .apps_people_oz_external_mergedpeopleapi_contact_prompt_settings_info import (
    AppsPeopleOzExternalMergedpeopleapiContactPromptSettingsInfo,
)
from .apps_people_oz_external_mergedpeopleapi_contact_state_info import (
    AppsPeopleOzExternalMergedpeopleapiContactStateInfo,
)
from .apps_people_oz_external_mergedpeopleapi_cover_photo import AppsPeopleOzExternalMergedpeopleapiCoverPhoto
from .apps_people_oz_external_mergedpeopleapi_custom_schema_field import (
    AppsPeopleOzExternalMergedpeopleapiCustomSchemaField,
)
from .apps_people_oz_external_mergedpeopleapi_email import AppsPeopleOzExternalMergedpeopleapiEmail
from .apps_people_oz_external_mergedpeopleapi_emergency_info import AppsPeopleOzExternalMergedpeopleapiEmergencyInfo
from .apps_people_oz_external_mergedpeopleapi_event import AppsPeopleOzExternalMergedpeopleapiEvent
from .apps_people_oz_external_mergedpeopleapi_external_id import AppsPeopleOzExternalMergedpeopleapiExternalId
from .apps_people_oz_external_mergedpeopleapi_file_as import AppsPeopleOzExternalMergedpeopleapiFileAs
from .apps_people_oz_external_mergedpeopleapi_gender import AppsPeopleOzExternalMergedpeopleapiGender
from .apps_people_oz_external_mergedpeopleapi_im import AppsPeopleOzExternalMergedpeopleapiIm
from .apps_people_oz_external_mergedpeopleapi_in_app_notification_target import (
    AppsPeopleOzExternalMergedpeopleapiInAppNotificationTarget,
)
from .apps_people_oz_external_mergedpeopleapi_in_app_reachability import (
    AppsPeopleOzExternalMergedpeopleapiInAppReachability,
)
from .apps_people_oz_external_mergedpeopleapi_interaction_settings import (
    AppsPeopleOzExternalMergedpeopleapiInteractionSettings,
)
from .apps_people_oz_external_mergedpeopleapi_interest import AppsPeopleOzExternalMergedpeopleapiInterest
from .apps_people_oz_external_mergedpeopleapi_language import AppsPeopleOzExternalMergedpeopleapiLanguage
from .apps_people_oz_external_mergedpeopleapi_legacy_fields import AppsPeopleOzExternalMergedpeopleapiLegacyFields
from .apps_people_oz_external_mergedpeopleapi_limited_profile_settings_field import (
    AppsPeopleOzExternalMergedpeopleapiLimitedProfileSettingsField,
)
from .apps_people_oz_external_mergedpeopleapi_location import AppsPeopleOzExternalMergedpeopleapiLocation
from .apps_people_oz_external_mergedpeopleapi_management_upchain import (
    AppsPeopleOzExternalMergedpeopleapiManagementUpchain,
)
from .apps_people_oz_external_mergedpeopleapi_maps_profile import AppsPeopleOzExternalMergedpeopleapiMapsProfile
from .apps_people_oz_external_mergedpeopleapi_membership import AppsPeopleOzExternalMergedpeopleapiMembership
from .apps_people_oz_external_mergedpeopleapi_mission import AppsPeopleOzExternalMergedpeopleapiMission
from .apps_people_oz_external_mergedpeopleapi_name import AppsPeopleOzExternalMergedpeopleapiName
from .apps_people_oz_external_mergedpeopleapi_name_pronunciation_audio_metadata_info import (
    AppsPeopleOzExternalMergedpeopleapiNamePronunciationAudioMetadataInfo,
)
from .apps_people_oz_external_mergedpeopleapi_nickname import AppsPeopleOzExternalMergedpeopleapiNickname
from .apps_people_oz_external_mergedpeopleapi_occupation import AppsPeopleOzExternalMergedpeopleapiOccupation
from .apps_people_oz_external_mergedpeopleapi_organization import AppsPeopleOzExternalMergedpeopleapiOrganization
from .apps_people_oz_external_mergedpeopleapi_other_keyword import AppsPeopleOzExternalMergedpeopleapiOtherKeyword
from .apps_people_oz_external_mergedpeopleapi_person_age_range import AppsPeopleOzExternalMergedpeopleapiPersonAgeRange
from .apps_people_oz_external_mergedpeopleapi_person_attribute import AppsPeopleOzExternalMergedpeopleapiPersonAttribute
from .apps_people_oz_external_mergedpeopleapi_person_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiPersonExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_person_metadata import AppsPeopleOzExternalMergedpeopleapiPersonMetadata
from .apps_people_oz_external_mergedpeopleapi_phone import AppsPeopleOzExternalMergedpeopleapiPhone
from .apps_people_oz_external_mergedpeopleapi_photo import AppsPeopleOzExternalMergedpeopleapiPhoto
from .apps_people_oz_external_mergedpeopleapi_place_details import AppsPeopleOzExternalMergedpeopleapiPlaceDetails
from .apps_people_oz_external_mergedpeopleapi_plus_page_info import AppsPeopleOzExternalMergedpeopleapiPlusPageInfo
from .apps_people_oz_external_mergedpeopleapi_posix_account import AppsPeopleOzExternalMergedpeopleapiPosixAccount
from .apps_people_oz_external_mergedpeopleapi_profile_url import AppsPeopleOzExternalMergedpeopleapiProfileUrl
from .apps_people_oz_external_mergedpeopleapi_pronoun import AppsPeopleOzExternalMergedpeopleapiPronoun
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfo,
)
from .apps_people_oz_external_mergedpeopleapi_relation import AppsPeopleOzExternalMergedpeopleapiRelation
from .apps_people_oz_external_mergedpeopleapi_relationship_interest import (
    AppsPeopleOzExternalMergedpeopleapiRelationshipInterest,
)
from .apps_people_oz_external_mergedpeopleapi_relationship_status import (
    AppsPeopleOzExternalMergedpeopleapiRelationshipStatus,
)
from .apps_people_oz_external_mergedpeopleapi_right_of_publicity_state import (
    AppsPeopleOzExternalMergedpeopleapiRightOfPublicityState,
)
from .apps_people_oz_external_mergedpeopleapi_roster_details import AppsPeopleOzExternalMergedpeopleapiRosterDetails
from .apps_people_oz_external_mergedpeopleapi_search_profile import AppsPeopleOzExternalMergedpeopleapiSearchProfile
from .apps_people_oz_external_mergedpeopleapi_sip_address import AppsPeopleOzExternalMergedpeopleapiSipAddress
from .apps_people_oz_external_mergedpeopleapi_skills import AppsPeopleOzExternalMergedpeopleapiSkills
from .apps_people_oz_external_mergedpeopleapi_social_connection import (
    AppsPeopleOzExternalMergedpeopleapiSocialConnection,
)
from .apps_people_oz_external_mergedpeopleapi_sort_keys import AppsPeopleOzExternalMergedpeopleapiSortKeys
from .apps_people_oz_external_mergedpeopleapi_ssh_public_key import AppsPeopleOzExternalMergedpeopleapiSshPublicKey
from .apps_people_oz_external_mergedpeopleapi_tagline import AppsPeopleOzExternalMergedpeopleapiTagline
from .apps_people_oz_external_mergedpeopleapi_user_defined import AppsPeopleOzExternalMergedpeopleapiUserDefined
from .apps_people_oz_external_mergedpeopleapi_visible_to_guests import (
    AppsPeopleOzExternalMergedpeopleapiVisibleToGuests,
)
from .apps_people_oz_external_mergedpeopleapi_website import AppsPeopleOzExternalMergedpeopleapiWebsite


class AppsPeopleOzExternalMergedpeopleapiPerson(UniversalBaseModel):
    """
    Merged-person combines multiple sources of data like contacts and profiles. See go/people-api and go/understanding-merged-person NOTE: Why are all the fields repeated? See go/people-api-concepts#repeated
    """

    about: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiAbout]] = None
    address: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiAddress]] = None
    age_range: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonAgeRange],
        FieldMetadata(alias="ageRange"),
        pydantic.Field(
            alias="ageRange",
            description="Deprecated. If age is needed use `person.age_range_repeated` instead. Please see go/people-api-howto:age on how to correctly get age data.",
        ),
    ] = None
    """
    Deprecated. If age is needed use `person.age_range_repeated` instead. Please see go/people-api-howto:age on how to correctly get age data.
    """

    age_range_repeated: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiAgeRangeType]],
        FieldMetadata(alias="ageRangeRepeated"),
        pydantic.Field(
            alias="ageRangeRepeated",
            description="Data on the person's age range, adult status, and age of consent. NOTE: Please read go/people-api-howto:age on how to correctly get age data.",
        ),
    ] = None
    """
    Data on the person's age range, adult status, and age of consent. NOTE: Please read go/people-api-howto:age on how to correctly get age data.
    """

    birthday: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiBirthday]] = None
    bragging_rights: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiBraggingRights]],
        FieldMetadata(alias="braggingRights"),
        pydantic.Field(
            alias="braggingRights", description="Used only by contacts, no data will be returned for profiles."
        ),
    ] = None
    """
    Used only by contacts, no data will be returned for profiles.
    """

    calendar: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiCalendar]] = pydantic.Field(default=None)
    """
    b/145671020: Deprecated for Profiles, but not for Contacts.
    """

    certified_born_before: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiCertifiedBornBefore]],
        FieldMetadata(alias="certifiedBornBefore"),
        pydantic.Field(alias="certifiedBornBefore"),
    ] = None
    circle_membership: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiCircleMembership]],
        FieldMetadata(alias="circleMembership"),
        pydantic.Field(alias="circleMembership", description="Circles that this person is a member of."),
    ] = None
    """
    Circles that this person is a member of.
    """

    client_data: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiClientData]],
        FieldMetadata(alias="clientData"),
        pydantic.Field(alias="clientData"),
    ] = None
    communication_email: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiCommunicationEmail]],
        FieldMetadata(alias="communicationEmail"),
        pydantic.Field(alias="communicationEmail"),
    ] = None
    connection_reminder: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiConnectionReminder]],
        FieldMetadata(alias="connectionReminder"),
        pydantic.Field(
            alias="connectionReminder",
            description="Reminder to connect with a Contact (part of go/people-prompts). Also contains contact-level prompts settings. Each Contact can have a single `connection_reminder` (but can have multiple Prompts inside of it). Field is repeated per PeopleAPI data model go/people-api-concepts#repeated. Only supported for CONTACT container.",
        ),
    ] = None
    """
    Reminder to connect with a Contact (part of go/people-prompts). Also contains contact-level prompts settings. Each Contact can have a single `connection_reminder` (but can have multiple Prompts inside of it). Field is repeated per PeopleAPI data model go/people-api-concepts#repeated. Only supported for CONTACT container.
    """

    contact_create_context_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiContactCreateContextInfo]],
        FieldMetadata(alias="contactCreateContextInfo"),
        pydantic.Field(
            alias="contactCreateContextInfo",
            description="ContactCreateContextInfo has a timestamp timestamp and additional metadata (e.g. the source of the creation) for when the contact was created. See also `ContactEditContextInfo`.",
        ),
    ] = None
    """
    ContactCreateContextInfo has a timestamp timestamp and additional metadata (e.g. the source of the creation) for when the contact was created. See also `ContactEditContextInfo`.
    """

    contact_edit_context_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiContactEditContextInfo]],
        FieldMetadata(alias="contactEditContextInfo"),
        pydantic.Field(
            alias="contactEditContextInfo",
            description="ContactEditContextInfo is a timestamp and additional metadata (e.g. the source of the edit) for the last 'human initiated edit'. See also `ContactCreateContextInfo`.",
        ),
    ] = None
    """
    ContactEditContextInfo is a timestamp and additional metadata (e.g. the source of the edit) for the last 'human initiated edit'. See also `ContactCreateContextInfo`.
    """

    contact_group_membership: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiContactGroupMembership]],
        FieldMetadata(alias="contactGroupMembership"),
        pydantic.Field(alias="contactGroupMembership", description="Contact groups that this person is a member of."),
    ] = None
    """
    Contact groups that this person is a member of.
    """

    contact_prompt_settings_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiContactPromptSettingsInfo]],
        FieldMetadata(alias="contactPromptSettingsInfo"),
        pydantic.Field(alias="contactPromptSettingsInfo"),
    ] = None
    contact_state_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiContactStateInfo]],
        FieldMetadata(alias="contactStateInfo"),
        pydantic.Field(
            alias="contactStateInfo",
            description="Contact state and related metadata. See go/fbs-contacts-trash. If this field was requested but is not set on the Person then the contact is in the DEFAULT contact state. This field is read-only, and should not be set on a mutate (e.g. UpdatePerson) call. Clients must call the explicit APIs (e.g. UntrashPerson) to change contact state.",
        ),
    ] = None
    """
    Contact state and related metadata. See go/fbs-contacts-trash. If this field was requested but is not set on the Person then the contact is in the DEFAULT contact state. This field is read-only, and should not be set on a mutate (e.g. UpdatePerson) call. Clients must call the explicit APIs (e.g. UntrashPerson) to change contact state.
    """

    cover_photo: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiCoverPhoto]],
        FieldMetadata(alias="coverPhoto"),
        pydantic.Field(
            alias="coverPhoto",
            description="DEPRECATED. Now always returns a default cover photo. See go/sunset-cover-photo.",
        ),
    ] = None
    """
    DEPRECATED. Now always returns a default cover photo. See go/sunset-cover-photo.
    """

    custom_schema_field: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiCustomSchemaField]],
        FieldMetadata(alias="customSchemaField"),
        pydantic.Field(alias="customSchemaField"),
    ] = None
    email: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEmail]] = None
    emergency_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEmergencyInfo]],
        FieldMetadata(alias="emergencyInfo"),
        pydantic.Field(
            alias="emergencyInfo", description="Emergency information. See go/emergency-trusted-contacts-papi."
        ),
    ] = None
    """
    Emergency information. See go/emergency-trusted-contacts-papi.
    """

    event: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEvent]] = pydantic.Field(default=None)
    """
    Event is currently in use by contacts.
    """

    extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonExtendedData],
        FieldMetadata(alias="extendedData"),
        pydantic.Field(
            alias="extendedData", description="Data added by extensions that are not specific to a particular field."
        ),
    ] = None
    """
    Data added by extensions that are not specific to a particular field.
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiExternalId]],
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId"),
    ] = None
    file_as: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiFileAs]],
        FieldMetadata(alias="fileAs"),
        pydantic.Field(alias="fileAs"),
    ] = None
    fingerprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    A fingerprint that can be used to reliably determine if a resource has changed. Externally it is used as part of the etag.
    """

    gender: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiGender]] = None
    im: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiIm]] = None
    in_app_notification_target: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiInAppNotificationTarget]],
        FieldMetadata(alias="inAppNotificationTarget"),
        pydantic.Field(
            alias="inAppNotificationTarget",
            description="Ways to send in-app notifications to this person. See go/reachability. This field is read-only and ignored for mutates.",
        ),
    ] = None
    """
    Ways to send in-app notifications to this person. See go/reachability. This field is read-only and ignored for mutates.
    """

    in_app_reachability: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiInAppReachability]],
        FieldMetadata(alias="inAppReachability"),
        pydantic.Field(
            alias="inAppReachability",
            description="Used only by profile service, deprecated for PeopleAPI and Sharpen. If you aren't sure, contact people-api-users@ and profile-service-eng@.",
        ),
    ] = None
    """
    Used only by profile service, deprecated for PeopleAPI and Sharpen. If you aren't sure, contact people-api-users@ and profile-service-eng@.
    """

    interaction_settings: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiInteractionSettings]],
        FieldMetadata(alias="interactionSettings"),
        pydantic.Field(
            alias="interactionSettings", description="DEPRECATED. This field isn't populated in people.list."
        ),
    ] = None
    """
    DEPRECATED. This field isn't populated in people.list.
    """

    interest: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiInterest]] = None
    language: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiLanguage]] = None
    legacy_fields: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiLegacyFields],
        FieldMetadata(alias="legacyFields"),
        pydantic.Field(
            alias="legacyFields",
            description="DEPRECATED. This field was only for backwards compatibility with legacy GData callers, and should not be used by new clients. Legacy fields used for mobile clients.",
        ),
    ] = None
    """
    DEPRECATED. This field was only for backwards compatibility with legacy GData callers, and should not be used by new clients. Legacy fields used for mobile clients.
    """

    limited_profile_settings: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiLimitedProfileSettingsField]],
        FieldMetadata(alias="limitedProfileSettings"),
        pydantic.Field(
            alias="limitedProfileSettings", description="Settings for the limited profile. See go/limited-profiles-api."
        ),
    ] = None
    """
    Settings for the limited profile. See go/limited-profiles-api.
    """

    linked_person: typing_extensions.Annotated[
        typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]],
        FieldMetadata(alias="linkedPerson"),
        pydantic.Field(
            alias="linkedPerson",
            description="Other person resources linked indirectly by an edge. The full person or just the IDs may be populated depending on request parameters. We consider linked people distinct people, but they share information. Example: A contact with two outgoing edges. The two edges are considered separate, but linked people.",
        ),
    ] = None
    """
    Other person resources linked indirectly by an edge. The full person or just the IDs may be populated depending on request parameters. We consider linked people distinct people, but they share information. Example: A contact with two outgoing edges. The two edges are considered separate, but linked people.
    """

    location: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiLocation]] = None
    management_upchain: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiManagementUpchain]],
        FieldMetadata(alias="managementUpchain"),
        pydantic.Field(alias="managementUpchain"),
    ] = None
    maps_profile: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiMapsProfile]],
        FieldMetadata(alias="mapsProfile"),
        pydantic.Field(alias="mapsProfile", description="MapsProfile, see go/product-profiles-backend-api"),
    ] = None
    """
    MapsProfile, see go/product-profiles-backend-api
    """

    membership: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiMembership]] = pydantic.Field(
        default=None
    )
    """
    DEPRECATED. Please use `circle_membership` or `contact_group_membership` instead. Contact-groups and circles that this person is a member of.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonMetadata] = None
    mission: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiMission]] = None
    name: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiName]] = pydantic.Field(default=None)
    """
    See go/people-api-howto:names for details about names in PeopleAPI.
    """

    name_pronunciation_audio_metadata_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiNamePronunciationAudioMetadataInfo]],
        FieldMetadata(alias="namePronunciationAudioMetadataInfo"),
        pydantic.Field(
            alias="namePronunciationAudioMetadataInfo",
            description="Metadata info for a user's name pronunciation audio. See go/name-pronunication-backend.",
        ),
    ] = None
    """
    Metadata info for a user's name pronunciation audio. See go/name-pronunication-backend.
    """

    nickname: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiNickname]] = None
    occupation: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiOccupation]] = None
    organization: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiOrganization]] = None
    other_keyword: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiOtherKeyword]],
        FieldMetadata(alias="otherKeyword"),
        pydantic.Field(alias="otherKeyword", description="Legacy arbitrary key value fields"),
    ] = None
    """
    Legacy arbitrary key value fields
    """

    people_in_common: typing_extensions.Annotated[
        typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]],
        FieldMetadata(alias="peopleInCommon"),
        pydantic.Field(
            alias="peopleInCommon",
            description="DEPRECATED. This feature was stubbed, but never implemented. This field will not be populated with any results.",
        ),
    ] = None
    """
    DEPRECATED. This feature was stubbed, but never implemented. This field will not be populated with any results.
    """

    person_attribute: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPersonAttribute]],
        FieldMetadata(alias="personAttribute"),
        pydantic.Field(
            alias="personAttribute",
            description="In order to request this field, the client must set desired PersonAttributeKey in the dedicated RequestMask field `person_attribute`. Unlike other person fields, this field cannot be requested in the `include_field` field mask.",
        ),
    ] = None
    """
    In order to request this field, the client must set desired PersonAttributeKey in the dedicated RequestMask field `person_attribute`. Unlike other person fields, this field cannot be requested in the `include_field` field mask.
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personId"),
        pydantic.Field(
            alias="personId",
            description="The ID of the person. This is determined by the backend, is unstable, and may not be the same as a user_id. Internally referred as 'personKey' to distinguish from the common PersonId pojo. See go/people-api-concepts#person-id",
        ),
    ] = None
    """
    The ID of the person. This is determined by the backend, is unstable, and may not be the same as a user_id. Internally referred as 'personKey' to distinguish from the common PersonId pojo. See go/people-api-concepts#person-id
    """

    phone: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPhone]] = None
    photo: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPhoto]] = pydantic.Field(default=None)
    """
    See go/people-api-concepts/photos for usage details
    """

    place_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPlaceDetails]],
        FieldMetadata(alias="placeDetails"),
        pydantic.Field(
            alias="placeDetails",
            description="Data specific to places. Data which also applies to contacts and profiles such as name, phone, photo, etc. are returned in the corresponding Person fields.",
        ),
    ] = None
    """
    Data specific to places. Data which also applies to contacts and profiles such as name, phone, photo, etc. are returned in the corresponding Person fields.
    """

    plus_page_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPlusPageInfo]],
        FieldMetadata(alias="plusPageInfo"),
        pydantic.Field(alias="plusPageInfo", description="DEPRECATED. Info about plus pages in the person."),
    ] = None
    """
    DEPRECATED. Info about plus pages in the person.
    """

    posix_account: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPosixAccount]],
        FieldMetadata(alias="posixAccount"),
        pydantic.Field(alias="posixAccount"),
    ] = None
    profile_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profileUrl"),
        pydantic.Field(
            alias="profileUrl",
            description="DEPRECATED. No data is returned for this field anymore. (go/people-api-concepts#repeated): Use person.profile_url_repeated instead. Access to this field is restricted to a set of legacy clients. This is a Google+-only field. See go/fbs-g+-deprecation. NOTE: `Person.profile_url` is only populated for profile-centric person.",
        ),
    ] = None
    """
    DEPRECATED. No data is returned for this field anymore. (go/people-api-concepts#repeated): Use person.profile_url_repeated instead. Access to this field is restricted to a set of legacy clients. This is a Google+-only field. See go/fbs-g+-deprecation. NOTE: `Person.profile_url` is only populated for profile-centric person.
    """

    profile_url_repeated: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiProfileUrl]],
        FieldMetadata(alias="profileUrlRepeated"),
        pydantic.Field(
            alias="profileUrlRepeated",
            description="DEPRECATED. No data is returned for this field anymore. This is a Google+-only field. See go/fbs-g+-deprecation.",
        ),
    ] = None
    """
    DEPRECATED. No data is returned for this field anymore. This is a Google+-only field. See go/fbs-g+-deprecation.
    """

    pronoun: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPronoun]] = pydantic.Field(default=None)
    """
    Pronouns are not supported for consumer profiles. See go/pronouns-in-people-system-prd for more details.
    """

    read_only_profile_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfo]],
        FieldMetadata(alias="readOnlyProfileInfo"),
        pydantic.Field(
            alias="readOnlyProfileInfo",
            description="Information about the profiles that are a part of this Person. This is only applicable to PROFILE and DOMAIN_PROFILE containers.",
        ),
    ] = None
    """
    Information about the profiles that are a part of this Person. This is only applicable to PROFILE and DOMAIN_PROFILE containers.
    """

    relation: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRelation]] = pydantic.Field(default=None)
    """
    See go/relation-vs-relationship for relation vs relationship explanation.
    """

    relationship_interest: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRelationshipInterest]],
        FieldMetadata(alias="relationshipInterest"),
        pydantic.Field(
            alias="relationshipInterest", description="DEPRECATED. No data is returned for this field anymore."
        ),
    ] = None
    """
    DEPRECATED. No data is returned for this field anymore.
    """

    relationship_status: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRelationshipStatus]],
        FieldMetadata(alias="relationshipStatus"),
        pydantic.Field(
            alias="relationshipStatus", description="DEPRECATED. No data is returned for this field anymore."
        ),
    ] = None
    """
    DEPRECATED. No data is returned for this field anymore.
    """

    right_of_publicity_state: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRightOfPublicityState]],
        FieldMetadata(alias="rightOfPublicityState"),
        pydantic.Field(alias="rightOfPublicityState"),
    ] = None
    roster_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRosterDetails]],
        FieldMetadata(alias="rosterDetails"),
        pydantic.Field(
            alias="rosterDetails",
            description="Data specific to rosters (such as Google Groups and Chat Rooms). Data which also applies to contacts and profiles such as name, email, and photo, etc are returned in the corresponding Person fields.",
        ),
    ] = None
    """
    Data specific to rosters (such as Google Groups and Chat Rooms). Data which also applies to contacts and profiles such as name, email, and photo, etc are returned in the corresponding Person fields.
    """

    search_profile: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSearchProfile]],
        FieldMetadata(alias="searchProfile"),
        pydantic.Field(alias="searchProfile", description="Profile for Janata and Search. go/janata-profile-in-sgbe"),
    ] = None
    """
    Profile for Janata and Search. go/janata-profile-in-sgbe
    """

    sip_address: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSipAddress]],
        FieldMetadata(alias="sipAddress"),
        pydantic.Field(alias="sipAddress", description="SipAddress is currently in use by contacts."),
    ] = None
    """
    SipAddress is currently in use by contacts.
    """

    skills: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSkills]] = None
    social_connection: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSocialConnection]],
        FieldMetadata(alias="socialConnection"),
        pydantic.Field(
            alias="socialConnection",
            description="NOTE: this is used by go/starlight, but not actually used or returned in PeopleAPI. See b/27281119 for context. Please reach out to people-api-eng@ if you have questions.",
        ),
    ] = None
    """
    NOTE: this is used by go/starlight, but not actually used or returned in PeopleAPI. See b/27281119 for context. Please reach out to people-api-eng@ if you have questions.
    """

    sort_keys: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiSortKeys],
        FieldMetadata(alias="sortKeys"),
        pydantic.Field(alias="sortKeys"),
    ] = None
    ssh_public_key: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSshPublicKey]],
        FieldMetadata(alias="sshPublicKey"),
        pydantic.Field(alias="sshPublicKey"),
    ] = None
    tagline: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiTagline]] = pydantic.Field(default=None)
    """
    Only supported for PLACE container results, no data will be returned for profiles.
    """

    teams_extended_data: typing_extensions.Annotated[
        typing.Optional["AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData"],
        FieldMetadata(alias="teamsExtendedData"),
        pydantic.Field(
            alias="teamsExtendedData", description="DEPRECATED. *UNSUPPORTED*. This field is never populated."
        ),
    ] = None
    """
    DEPRECATED. *UNSUPPORTED*. This field is never populated.
    """

    user_defined: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiUserDefined]],
        FieldMetadata(alias="userDefined"),
        pydantic.Field(alias="userDefined", description="UserDefined is currently in use by contacts."),
    ] = None
    """
    UserDefined is currently in use by contacts.
    """

    visible_to_guests: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiVisibleToGuests]],
        FieldMetadata(alias="visibleToGuests"),
        pydantic.Field(
            alias="visibleToGuests",
            description="Add annotation_id and metadata (product_source) for visible to guests contacts go/visible-to-guests.",
        ),
    ] = None
    """
    Add annotation_id and metadata (product_source) for visible to guests contacts go/visible-to-guests.
    """

    website: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiWebsite]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .apps_people_oz_external_mergedpeopleapi_person_list_with_total_number import (
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
)
from .apps_people_oz_external_mergedpeopleapi_teams_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
)

update_forward_refs(
    AppsPeopleOzExternalMergedpeopleapiPerson,
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber=AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData=AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
)
