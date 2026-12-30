

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_communication_fuzzy_ngram_match_log import AssistantLogsCommunicationFuzzyNgramMatchLog
from .assistant_logs_communication_google_account_provenance import AssistantLogsCommunicationGoogleAccountProvenance
from .assistant_logs_communication_person_metadata_log import AssistantLogsCommunicationPersonMetadataLog
from .assistant_logs_communication_personal_contact_data_log_matched_name_type import (
    AssistantLogsCommunicationPersonalContactDataLogMatchedNameType,
)
from .assistant_logs_communication_personal_contact_data_log_pkg_reference_type import (
    AssistantLogsCommunicationPersonalContactDataLogPkgReferenceType,
)
from .assistant_logs_communication_personal_contact_data_log_recognition_alternate_source import (
    AssistantLogsCommunicationPersonalContactDataLogRecognitionAlternateSource,
)
from .assistant_logs_communication_personal_contact_data_log_source import (
    AssistantLogsCommunicationPersonalContactDataLogSource,
)
from .assistant_logs_communication_phone_log import AssistantLogsCommunicationPhoneLog
from .majel_contact_information_shortcut_information import MajelContactInformationShortcutInformation


class AssistantLogsCommunicationPersonalContactDataLog(UniversalBaseModel):
    """
    Contact meta data. Next ID: 30
    """

    account_provenance: typing_extensions.Annotated[
        typing.Optional[AssistantLogsCommunicationGoogleAccountProvenance],
        FieldMetadata(alias="accountProvenance"),
        pydantic.Field(alias="accountProvenance", description="Google AccountProvenance of the contact."),
    ] = None
    """
    Google AccountProvenance of the contact.
    """

    common_name_alias_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="commonNameAliasConfidence"),
        pydantic.Field(
            alias="commonNameAliasConfidence",
            description="Populated if matched_name_type is GIVEN_NAME_ALIAS or FULL_NAME_ALIAS.",
        ),
    ] = None
    """
    Populated if matched_name_type is GIVEN_NAME_ALIAS or FULL_NAME_ALIAS.
    """

    concept_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conceptId"),
        pydantic.Field(
            alias="conceptId",
            description='Concept id for relationships in English, e.g. "Mother" for all non-English locales. It\'s only populated for source = RELATIONSHIP.',
        ),
    ] = None
    """
    Concept id for relationships in English, e.g. "Mother" for all non-English locales. It's only populated for source = RELATIONSHIP.
    """

    device_contact_attributes: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="deviceContactAttributes"),
        pydantic.Field(
            alias="deviceContactAttributes",
            description="Integer value corresponding to DeviceContactExtraMetadata.Attribute enum. http://google3/social/graph/wire/proto/merged_person.proto?l=933&rcl=320308954",
        ),
    ] = None
    """
    Integer value corresponding to DeviceContactExtraMetadata.Attribute enum. http://google3/social/graph/wire/proto/merged_person.proto?l=933&rcl=320308954
    """

    email_id_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="emailIdCount"),
        pydantic.Field(alias="emailIdCount", description="# emails stored for the contact."),
    ] = None
    """
    # emails stored for the contact.
    """

    fuzzy_ngram_match: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsCommunicationFuzzyNgramMatchLog]],
        FieldMetadata(alias="fuzzyNgramMatch"),
        pydantic.Field(
            alias="fuzzyNgramMatch",
            description="Populate only if ContactRecognitionAlternate.Source is 'FUZZY_CONTACT_MATCH'.",
        ),
    ] = None
    """
    Populate only if ContactRecognitionAlternate.Source is 'FUZZY_CONTACT_MATCH'.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(
            alias="gaiaId",
            description="Contact owner's gaia id from cs/symbol::symbol:quality_qrewrite.PersonalContactData.shared_contact_owner_gaia_id. Only populated for is_shared = true and non sign-out mode and user is not the owner of the contact(shared contact from other user). This field is not being logged in P2.",
        ),
    ] = None
    """
    Contact owner's gaia id from cs/symbol::symbol:quality_qrewrite.PersonalContactData.shared_contact_owner_gaia_id. Only populated for is_shared = true and non sign-out mode and user is not the owner of the contact(shared contact from other user). This field is not being logged in P2.
    """

    is_contact_from_secondary_account: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isContactFromSecondaryAccount"),
        pydantic.Field(
            alias="isContactFromSecondaryAccount",
            description="Boolean value indicating whether selected contact is from different account than the logged in account.",
        ),
    ] = None
    """
    Boolean value indicating whether selected contact is from different account than the logged in account.
    """

    is_shared: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isShared"),
        pydantic.Field(
            alias="isShared",
            description="If this is a shared contact. This is true in 2 cases: - User is calling their own contacts that have been marked as shared. - User is calling shared contacts from some other user's contact list. This field is not being logged in P2.",
        ),
    ] = None
    """
    If this is a shared contact. This is true in 2 cases: - User is calling their own contacts that have been marked as shared. - User is calling shared contacts from some other user's contact list. This field is not being logged in P2.
    """

    is_transliterated_match: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTransliteratedMatch"),
        pydantic.Field(
            alias="isTransliteratedMatch", description="Indicate the contact matches the transliterated query."
        ),
    ] = None
    """
    Indicate the contact matches the transliterated query.
    """

    is_vanity_contact: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVanityContact"),
        pydantic.Field(
            alias="isVanityContact",
            description="True if the contact is a vanity contact(has email = user's email address).",
        ),
    ] = None
    """
    True if the contact is a vanity contact(has email = user's email address).
    """

    is_visible_to_guests_relationship: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVisibleToGuestsRelationship"),
        pydantic.Field(
            alias="isVisibleToGuestsRelationship",
            description='If the lookup was done using relationship which is visible to guests. This value will only be set if lookup was done using relationship. E.g. user has a guest relationship (doctor) -> (John) And user says "call doctor", then this value will be true.',
        ),
    ] = None
    """
    If the lookup was done using relationship which is visible to guests. This value will only be set if lookup was done using relationship. E.g. user has a guest relationship (doctor) -> (John) And user says "call doctor", then this value will be true.
    """

    matched_name_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsCommunicationPersonalContactDataLogMatchedNameType],
        FieldMetadata(alias="matchedNameType"),
        pydantic.Field(alias="matchedNameType", description="The matched name type of a contact candidate."),
    ] = None
    """
    The matched name type of a contact candidate.
    """

    matched_recognition_alternate_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedRecognitionAlternateName"),
        pydantic.Field(
            alias="matchedRecognitionAlternateName",
            description="Alternate recognition term which was used to match this contact.",
        ),
    ] = None
    """
    Alternate recognition term which was used to match this contact.
    """

    matched_starlight_lookup_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="matchedStarlightLookupName"),
        pydantic.Field(
            alias="matchedStarlightLookupName",
            description='Ngram matched by starlight lookup for fuzzy matching in fulfillment. We need this to analyze how many contacts are returned by starlight lookup that is not matched by fuzzy matching. For example, "Komal Dear" is matched to "Komal Dr" by fuzzy match. When doing starlight lookup, "Komal" and "Dr" will be looked up separately. So "Dr xxx" will also be returned. We want to see how often this happens.',
        ),
    ] = None
    """
    Ngram matched by starlight lookup for fuzzy matching in fulfillment. We need this to analyze how many contacts are returned by starlight lookup that is not matched by fuzzy matching. For example, "Komal Dear" is matched to "Komal Dr" by fuzzy match. When doing starlight lookup, "Komal" and "Dr" will be looked up separately. So "Dr xxx" will also be returned. We want to see how often this happens.
    """

    metadata: typing.Optional[AssistantLogsCommunicationPersonMetadataLog] = pydantic.Field(default=None)
    """
    PersonMetadata of the selected contact.
    """

    name_matched_contact_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="nameMatchedContactIndex"),
        pydantic.Field(
            alias="nameMatchedContactIndex",
            description="The indices of the contact in |candidate_contact| whose name matches the |selected_contact_data|. |candidate_contact|: http://google3/logs/proto/assistant/contact.proto?l=111&rcl=306283376 |selected_contact_data|: http://google3/logs/proto/assistant/contact.proto?l=108&rcl=306283376",
        ),
    ] = None
    """
    The indices of the contact in |candidate_contact| whose name matches the |selected_contact_data|. |candidate_contact|: http://google3/logs/proto/assistant/contact.proto?l=111&rcl=306283376 |selected_contact_data|: http://google3/logs/proto/assistant/contact.proto?l=108&rcl=306283376
    """

    original_query_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalQueryName"),
        pydantic.Field(alias="originalQueryName", description="The original name in the query as transcribed by ASR."),
    ] = None
    """
    The original name in the query as transcribed by ASR.
    """

    phone: typing.Optional[typing.List[AssistantLogsCommunicationPhoneLog]] = pydantic.Field(default=None)
    """
    Information regarding the phone endpoints of the selected contact. Currently it is only logged for selected candidate.
    """

    phone_number_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="phoneNumberCount"),
        pydantic.Field(alias="phoneNumberCount", description="# phone_numbers stored for the contact."),
    ] = None
    """
    # phone_numbers stored for the contact.
    """

    pkg_reference_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsCommunicationPersonalContactDataLogPkgReferenceType],
        FieldMetadata(alias="pkgReferenceType"),
        pydantic.Field(
            alias="pkgReferenceType",
            description="Encodes if pkg_person was resolved via a name or relationship reference.",
        ),
    ] = None
    """
    Encodes if pkg_person was resolved via a name or relationship reference.
    """

    recognition_alternate_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="recognitionAlternateScore"),
        pydantic.Field(
            alias="recognitionAlternateScore",
            description="Populate only if ContactRecognitionAlternate.Source is not NONE.",
        ),
    ] = None
    """
    Populate only if ContactRecognitionAlternate.Source is not NONE.
    """

    recognition_alternate_source: typing_extensions.Annotated[
        typing.Optional[AssistantLogsCommunicationPersonalContactDataLogRecognitionAlternateSource],
        FieldMetadata(alias="recognitionAlternateSource"),
        pydantic.Field(
            alias="recognitionAlternateSource",
            description="Recognition alternative source type. If not none, then it indicates the personal contact data is alternative and how the alternative is fulfilled.",
        ),
    ] = None
    """
    Recognition alternative source type. If not none, then it indicates the personal contact data is alternative and how the alternative is fulfilled.
    """

    relationship_memory_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relationshipMemoryCount"),
        pydantic.Field(
            alias="relationshipMemoryCount",
            description="The number of resolved relationship names and contact pointers from Assistant Memory.",
        ),
    ] = None
    """
    The number of resolved relationship names and contact pointers from Assistant Memory.
    """

    selected_phone: typing_extensions.Annotated[
        typing.Optional[AssistantLogsCommunicationPhoneLog],
        FieldMetadata(alias="selectedPhone"),
        pydantic.Field(
            alias="selectedPhone",
            description="Information regarding the selected phone endpoint. Currently it is only logged for selected candidate.",
        ),
    ] = None
    """
    Information regarding the selected phone endpoint. Currently it is only logged for selected candidate.
    """

    shortcut_contact_info: typing_extensions.Annotated[
        typing.Optional[MajelContactInformationShortcutInformation],
        FieldMetadata(alias="shortcutContactInfo"),
        pydantic.Field(alias="shortcutContactInfo", description="Shortcut information of the contact."),
    ] = None
    """
    Shortcut information of the contact.
    """

    source: typing.Optional[AssistantLogsCommunicationPersonalContactDataLogSource] = pydantic.Field(default=None)
    """
    The contact source of a contact candidate.
    """

    system_contact_group_id: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="systemContactGroupId"),
        pydantic.Field(
            alias="systemContactGroupId",
            description="Integer value corresponding to SystemContactGroup enum. http://google3/social/graph/wire/proto/merged_person.proto?l=3151&rcl=320308954",
        ),
    ] = None
    """
    Integer value corresponding to SystemContactGroup enum. http://google3/social/graph/wire/proto/merged_person.proto?l=3151&rcl=320308954
    """

    whatsapp_phone_number_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="whatsappPhoneNumberCount"),
        pydantic.Field(
            alias="whatsappPhoneNumberCount",
            description="DEPRECATED. Use phone instead. Used before 2020-01-13. Number of phone numbers annotated with Whatsapp.",
        ),
    ] = None
    """
    DEPRECATED. Use phone instead. Used before 2020-01-13. Number of phone numbers annotated with Whatsapp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
