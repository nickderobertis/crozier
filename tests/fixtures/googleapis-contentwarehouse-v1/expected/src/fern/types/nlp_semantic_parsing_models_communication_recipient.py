

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_calendar_event import AssistantApiCoreTypesCalendarEvent
from .assistant_api_core_types_calendar_event_wrapper import AssistantApiCoreTypesCalendarEventWrapper
from .nlp_semantic_parsing_models_communication_recipient_name_annotation_source import (
    NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource,
)
from .nlp_semantic_parsing_models_communication_recipient_number_annotation_source import (
    NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource,
)
from .nlp_semantic_parsing_models_communication_recipient_recipient_type import (
    NlpSemanticParsingModelsCommunicationRecipientRecipientType,
)
from .nlp_semantic_parsing_models_communication_relationship_argument import (
    NlpSemanticParsingModelsCommunicationRelationshipArgument,
)
from .nlp_semantic_parsing_models_person_person import NlpSemanticParsingModelsPersonPerson


class NlpSemanticParsingModelsCommunicationRecipient(UniversalBaseModel):
    """
    It can be a contact (person name), a business name, an email address or a phone number. NOTE: Unfortunately the name of this message is not generic enough. Contact would be a better name.
    """

    calendar_event: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEvent],
        FieldMetadata(alias="calendarEvent"),
        pydantic.Field(alias="calendarEvent"),
    ] = None
    calendar_event_wrapper: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEventWrapper],
        FieldMetadata(alias="calendarEventWrapper"),
        pydantic.Field(alias="calendarEventWrapper"),
    ] = None
    contact: typing.Optional[NlpSemanticParsingModelsPersonPerson] = pydantic.Field(default=None)
    """
    Contact details (e.g. gaia_id, phone, etc). Replaces 'focus_name' above.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="Required, but should only be used inside Aqua and must not be used by outside clients!!",
        ),
    ] = None
    """
    Required, but should only be used inside Aqua and must not be used by outside clients!!
    """

    is_annotated_from_text: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAnnotatedFromText"), pydantic.Field(alias="isAnnotatedFromText")
    ] = None
    name_annotation_source: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource],
        FieldMetadata(alias="nameAnnotationSource"),
        pydantic.Field(
            alias="nameAnnotationSource", description="Deprecated in favor of recipient.contact.name_annotation_source."
        ),
    ] = None
    """
    Deprecated in favor of recipient.contact.name_annotation_source.
    """

    number_annotation_source: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource],
        FieldMetadata(alias="numberAnnotationSource"),
        pydantic.Field(alias="numberAnnotationSource"),
    ] = None
    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(
            alias="rawText",
            description='NOTE: for CONTACT recipient, this is *NOT* the real raw text of the recipient span of historical reasons. Major differences includes: - stripping possessive suffix, e.g. "John\'s" -> "John" - stripping prefix/suffix/title, e.g. "Mr. John" -> "John" - uninflect name for languages like Russian, e.g. "Андрею" -> "Андрей" Currently this is the same as .contact.name, and is used as the string shown to the user on clientside UI. If you\'re looking for real raw text, use .contact.raw_text',
        ),
    ] = None
    """
    NOTE: for CONTACT recipient, this is *NOT* the real raw text of the recipient span of historical reasons. Major differences includes: - stripping possessive suffix, e.g. "John's" -> "John" - stripping prefix/suffix/title, e.g. "Mr. John" -> "John" - uninflect name for languages like Russian, e.g. "Андрею" -> "Андрей" Currently this is the same as .contact.name, and is used as the string shown to the user on clientside UI. If you're looking for real raw text, use .contact.raw_text
    """

    recipient_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsCommunicationRecipientRecipientType],
        FieldMetadata(alias="recipientType"),
        pydantic.Field(alias="recipientType"),
    ] = None
    relationship: typing.Optional[NlpSemanticParsingModelsCommunicationRelationshipArgument] = pydantic.Field(
        default=None
    )
    """
    A reference to a person by relationship name. eg. my father.
    """

    sensitive_num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sensitiveNumBytes"), pydantic.Field(alias="sensitiveNumBytes")
    ] = None
    sensitive_start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sensitiveStartByte"),
        pydantic.Field(
            alias="sensitiveStartByte",
            description="The beginning and end of the recipient name that should be removed before logging.",
        ),
    ] = None
    """
    The beginning and end of the recipient name that should be removed before logging.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    NlpSemanticParsingModelsCommunicationRecipient,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
