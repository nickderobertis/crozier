

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_logs_communication_personal_contact_data_log import AssistantLogsCommunicationPersonalContactDataLog
from .assistant_verticals_common_contact_match_signal import AssistantVerticalsCommonContactMatchSignal
from .copley_lexical_metadata import CopleyLexicalMetadata
from .quality_qrewrite_account_provenance import QualityQrewriteAccountProvenance
from .quality_qrewrite_personal_contact_data_lookup_name_source import (
    QualityQrewritePersonalContactDataLookupNameSource,
)
from .quality_qrewrite_personal_contact_data_matched_name_type import QualityQrewritePersonalContactDataMatchedNameType
from .quality_qrewrite_personal_contact_data_pkg_reference_type import (
    QualityQrewritePersonalContactDataPkgReferenceType,
)
from .quality_qrewrite_personal_contact_data_recognition_alternate_source import (
    QualityQrewritePersonalContactDataRecognitionAlternateSource,
)
from .quality_qrewrite_personal_contact_data_source import QualityQrewritePersonalContactDataSource
from .quality_qrewrite_relationship_memory_data import QualityQrewriteRelationshipMemoryData


class QualityQrewritePersonalContactData(UniversalBaseModel):
    """
    Contact metadata Next Id: 36
    """

    account_provenance: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteAccountProvenance],
        FieldMetadata(alias="accountProvenance"),
        pydantic.Field(
            alias="accountProvenance",
            description="Tracks the account owner of this contact. See go/cross-account-understanding.",
        ),
    ] = None
    """
    Tracks the account owner of this contact. See go/cross-account-understanding.
    """

    additional_contact_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Dict[str, typing.Any]]],
        FieldMetadata(alias="additionalContactMetadata"),
        pydantic.Field(
            alias="additionalContactMetadata",
            description="Other metadata relating with the contact. This field is added so that the value can be copied to the corresponding field |additional_contact_metadata| in person.proto, that later will be logged to Assistant Interaction Event footprint from client side.",
        ),
    ] = None
    """
    Other metadata relating with the contact. This field is added so that the value can be copied to the corresponding field |additional_contact_metadata| in person.proto, that later will be logged to Assistant Interaction Event footprint from client side.
    """

    common_name_alias_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="commonNameAliasConfidence"),
        pydantic.Field(
            alias="commonNameAliasConfidence",
            description="Populated only if matched_name_type is GIVEN_NAME_ALIAS or FULL_NAME_ALIAS.",
        ),
    ] = None
    """
    Populated only if matched_name_type is GIVEN_NAME_ALIAS or FULL_NAME_ALIAS.
    """

    concept_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conceptId"),
        pydantic.Field(
            alias="conceptId",
            description='Concept id for relationships in query language, e.g. "Mother" in English, "Mère" in French. It\'s only populated for source = RELATIONSHIP.',
        ),
    ] = None
    """
    Concept id for relationships in query language, e.g. "Mother" in English, "Mère" in French. It's only populated for source = RELATIONSHIP.
    """

    concept_id_en: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conceptIdEn"),
        pydantic.Field(
            alias="conceptIdEn",
            description='Concept id for relationships in English, e.g. "Mother" for all non-English locales. It\'s only populated for source = RELATIONSHIP. It is used as the key to store relationship in memory (see http://go/assistant-relationship). For English, this field is not filled, and we will use concept_id field as the relationship key in memory.',
        ),
    ] = None
    """
    Concept id for relationships in English, e.g. "Mother" for all non-English locales. It's only populated for source = RELATIONSHIP. It is used as the key to store relationship in memory (see http://go/assistant-relationship). For English, this field is not filled, and we will use concept_id field as the relationship key in memory.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="TODO(shuaiwang) these are kept here temporarily because aqua regression tests are still referring to them, migrating aqua regression tests to use the new person_data field depends on binary change (i.e. this proto change) so there's a period we need to keep both.",
        ),
    ] = None
    """
    TODO(shuaiwang) these are kept here temporarily because aqua regression tests are still referring to them, migrating aqua regression tests to use the new person_data field depends on binary change (i.e. this proto change) so there's a period we need to keep both.
    """

    family_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="familyName"), pydantic.Field(alias="familyName")
    ] = None
    ffrac_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ffracScore"),
        pydantic.Field(alias="ffracScore", description="The ffrac score of the suggested contact from Starlight."),
    ] = None
    """
    The ffrac score of the suggested contact from Starlight.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gaiaId"), pydantic.Field(alias="gaiaId")
    ] = None
    given_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="givenName"), pydantic.Field(alias="givenName")
    ] = None
    has_address_for_device_contacts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAddressForDeviceContacts"),
        pydantic.Field(
            alias="hasAddressForDeviceContacts",
            description="Whether we have address info for this contact. IMPORTANT, READ BEFORE USING THIS FIELD: - This is a temporary solution to export this info for device contacts. - This could only be set for device contacts, contacts from other sources won't have this bit set even if there's address available inside person_data. - This will go away once Starlight supports device contacts, addresses will be available inside person_data the same way as Focus contacts. TODO(shuaiwang) remove after b/20412551",
        ),
    ] = None
    """
    Whether we have address info for this contact. IMPORTANT, READ BEFORE USING THIS FIELD: - This is a temporary solution to export this info for device contacts. - This could only be set for device contacts, contacts from other sources won't have this bit set even if there's address available inside person_data. - This will go away once Starlight supports device contacts, addresses will be available inside person_data the same way as Focus contacts. TODO(shuaiwang) remove after b/20412551
    """

    has_gplus_profile: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasGplusProfile"), pydantic.Field(alias="hasGplusProfile")
    ] = None
    is_from_on_device_lookup: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFromOnDeviceLookup"),
        pydantic.Field(alias="isFromOnDeviceLookup", description="If the contact data is from on device lookup."),
    ] = None
    """
    If the contact data is from on device lookup.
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

    lookup_name_source: typing_extensions.Annotated[
        typing.Optional[QualityQrewritePersonalContactDataLookupNameSource],
        FieldMetadata(alias="lookupNameSource"),
        pydantic.Field(alias="lookupNameSource"),
    ] = None
    match_signal: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsCommonContactMatchSignal],
        FieldMetadata(alias="matchSignal"),
        pydantic.Field(alias="matchSignal", description="Populate only if AlternateSource is not NONE."),
    ] = None
    """
    Populate only if AlternateSource is not NONE.
    """

    matched_name_type: typing_extensions.Annotated[
        typing.Optional[QualityQrewritePersonalContactDataMatchedNameType],
        FieldMetadata(alias="matchedNameType"),
        pydantic.Field(
            alias="matchedNameType",
            description="LINT.ThenChange(//depot/google3/assistant/verticals/communication/\\ fulfillment/proto/contact_logging_enums.proto, //depot/google3/assistant/api/dialog_state/values/person.proto, //depot/google3/assistant/context/proto/person.proto)",
        ),
    ] = None
    """
    LINT.ThenChange(//depot/google3/assistant/verticals/communication/\\ fulfillment/proto/contact_logging_enums.proto, //depot/google3/assistant/api/dialog_state/values/person.proto, //depot/google3/assistant/context/proto/person.proto)
    """

    matched_recognition_alternate_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedRecognitionAlternateName"),
        pydantic.Field(
            alias="matchedRecognitionAlternateName",
            description="Alternate name from recognition that has contact matched. Need this to make name correction history log consistent.",
        ),
    ] = None
    """
    Alternate name from recognition that has contact matched. Need this to make name correction history log consistent.
    """

    person_data: typing_extensions.Annotated[
        typing.Optional["AppsPeopleOzExternalMergedpeopleapiPerson"],
        FieldMetadata(alias="personData"),
        pydantic.Field(alias="personData", description="Metadata such as name, email, phone, etc."),
    ] = None
    """
    Metadata such as name, email, phone, etc.
    """

    personal_contact_data_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsCommunicationPersonalContactDataLog],
        FieldMetadata(alias="personalContactDataLog"),
        pydantic.Field(
            alias="personalContactDataLog",
            description="Log version of PersonalContactData. Holds e.g. FUZZY match results. It is populated in NamedContactFrame when fuzzy match is performed: http://google3/quality/dialog_manager/frames/contact/named_contact_frame.cc?l=255&rcl=331994299 Currently only fuzzy ngram match results are logged here.",
        ),
    ] = None
    """
    Log version of PersonalContactData. Holds e.g. FUZZY match results. It is populated in NamedContactFrame when fuzzy match is performed: http://google3/quality/dialog_manager/frames/contact/named_contact_frame.cc?l=255&rcl=331994299 Currently only fuzzy ngram match results are logged here.
    """

    pkg_person: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingQRefAnnotation"],
        FieldMetadata(alias="pkgPerson"),
        pydantic.Field(
            alias="pkgPerson",
            description="Contains information about a Copley Person resolution (go/copley-people). This field is used to propagate metadata related to the resolved person, used for attribution and logging. Meaningful data (addresses, phone numbers) are copied into person_data.",
        ),
    ] = None
    """
    Contains information about a Copley Person resolution (go/copley-people). This field is used to propagate metadata related to the resolved person, used for attribution and logging. Meaningful data (addresses, phone numbers) are copied into person_data.
    """

    pkg_reference_type: typing_extensions.Annotated[
        typing.Optional[QualityQrewritePersonalContactDataPkgReferenceType],
        FieldMetadata(alias="pkgReferenceType"),
        pydantic.Field(alias="pkgReferenceType"),
    ] = None
    recognition_alternate_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="recognitionAlternateScore"),
        pydantic.Field(alias="recognitionAlternateScore", description="Populate only if AlternateSource is not NONE."),
    ] = None
    """
    Populate only if AlternateSource is not NONE.
    """

    recognition_alternate_source: typing_extensions.Annotated[
        typing.Optional[QualityQrewritePersonalContactDataRecognitionAlternateSource],
        FieldMetadata(alias="recognitionAlternateSource"),
        pydantic.Field(
            alias="recognitionAlternateSource",
            description="If not none, then it indicates the personal contact data is alternate and how the alternate is fulfilled.",
        ),
    ] = None
    """
    If not none, then it indicates the personal contact data is alternate and how the alternate is fulfilled.
    """

    relationship_lexical_info: typing_extensions.Annotated[
        typing.Optional[CopleyLexicalMetadata],
        FieldMetadata(alias="relationshipLexicalInfo"),
        pydantic.Field(
            alias="relationshipLexicalInfo",
            description='Lexical information for relationships in query language, e.g. "Mother" in English, "Mère" in French. It\'s only populated for source = RELATIONSHIP.',
        ),
    ] = None
    """
    Lexical information for relationships in query language, e.g. "Mother" in English, "Mère" in French. It's only populated for source = RELATIONSHIP.
    """

    relationship_memory: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityQrewriteRelationshipMemoryData]],
        FieldMetadata(alias="relationshipMemory"),
        pydantic.Field(
            alias="relationshipMemory",
            description="Resolved relationship names and contact pointers from Assistant Memory. This field is populated into both relationship annotation (source = RELATIONSHIP) and Focus/device contacts retrieved by that contact name. The data from Assistant Memory comes from two different columns: ASSISTANT_SETTINGS and PWS_CONTACT_ANNOTATION. We support multiple people with same relationship (e.g. multiple brothers) by using a repeated relationship_memory field. Examples are at go/person-subgrammar-relationship.",
        ),
    ] = None
    """
    Resolved relationship names and contact pointers from Assistant Memory. This field is populated into both relationship annotation (source = RELATIONSHIP) and Focus/device contacts retrieved by that contact name. The data from Assistant Memory comes from two different columns: ASSISTANT_SETTINGS and PWS_CONTACT_ANNOTATION. We support multiple people with same relationship (e.g. multiple brothers) by using a repeated relationship_memory field. Examples are at go/person-subgrammar-relationship.
    """

    shared_contact_owner_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sharedContactOwnerGaiaId"),
        pydantic.Field(
            alias="sharedContactOwnerGaiaId",
            description="Gaia ID of the user this contact belongs to. Only populates if contact is shared from another user. See go/shared-contacts-assistant. E.g. user A triggers the request and uses user B's contact data (which is marked as visible to user A). This field will be populated with user B's gaia id.",
        ),
    ] = None
    """
    Gaia ID of the user this contact belongs to. Only populates if contact is shared from another user. See go/shared-contacts-assistant. E.g. user A triggers the request and uses user B's contact data (which is marked as visible to user A). This field will be populated with user B's gaia id.
    """

    source: typing.Optional[QualityQrewritePersonalContactDataSource] = pydantic.Field(default=None)
    """
    LINT.ThenChange(//depot/google3/assistant/verticals/communication/\\ fulfillment/proto/contact_logging_enums.proto, //depot/google3/assistant/api/dialog_state/values/person.proto, //depot/google3/assistant/context/proto/person.proto) Data source of the contact data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .apps_people_oz_external_mergedpeopleapi_person import AppsPeopleOzExternalMergedpeopleapiPerson
from .apps_people_oz_external_mergedpeopleapi_person_list_with_total_number import (
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
)
from .apps_people_oz_external_mergedpeopleapi_teams_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
)
from .nlp_semantic_parsing_q_ref_annotation import NlpSemanticParsingQRefAnnotation

update_forward_refs(
    QualityQrewritePersonalContactData,
    AppsPeopleOzExternalMergedpeopleapiPerson=AppsPeopleOzExternalMergedpeopleapiPerson,
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber=AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData=AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
