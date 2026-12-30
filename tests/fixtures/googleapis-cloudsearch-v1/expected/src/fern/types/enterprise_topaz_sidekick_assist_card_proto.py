

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry
from .enterprise_topaz_sidekick_agenda_group_card_proto import EnterpriseTopazSidekickAgendaGroupCardProto
from .enterprise_topaz_sidekick_answer_suggested_query_answer_card import (
    EnterpriseTopazSidekickAnswerSuggestedQueryAnswerCard,
)
from .enterprise_topaz_sidekick_assist_card_proto_card_type import EnterpriseTopazSidekickAssistCardProtoCardType
from .enterprise_topaz_sidekick_card_metadata import EnterpriseTopazSidekickCardMetadata
from .enterprise_topaz_sidekick_conflicting_events_card_proto import EnterpriseTopazSidekickConflictingEventsCardProto
from .enterprise_topaz_sidekick_document_per_category_list import EnterpriseTopazSidekickDocumentPerCategoryList
from .enterprise_topaz_sidekick_find_meeting_time_card_proto import EnterpriseTopazSidekickFindMeetingTimeCardProto
from .enterprise_topaz_sidekick_generic_answer_card import EnterpriseTopazSidekickGenericAnswerCard
from .enterprise_topaz_sidekick_get_and_keep_ahead_card_proto import EnterpriseTopazSidekickGetAndKeepAheadCardProto
from .enterprise_topaz_sidekick_meeting_notes_card_proto import EnterpriseTopazSidekickMeetingNotesCardProto
from .enterprise_topaz_sidekick_meeting_notes_card_request import EnterpriseTopazSidekickMeetingNotesCardRequest
from .enterprise_topaz_sidekick_people_answer_person_answer_card import (
    EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard,
)
from .enterprise_topaz_sidekick_people_answer_related_people_answer_card import (
    EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard,
)
from .enterprise_topaz_sidekick_people_disambiguation_card import EnterpriseTopazSidekickPeopleDisambiguationCard
from .enterprise_topaz_sidekick_person_profile_card import EnterpriseTopazSidekickPersonProfileCard
from .enterprise_topaz_sidekick_personalized_docs_card_proto import EnterpriseTopazSidekickPersonalizedDocsCardProto
from .enterprise_topaz_sidekick_recent_documents_card_proto import EnterpriseTopazSidekickRecentDocumentsCardProto
from .enterprise_topaz_sidekick_share_meeting_docs_card_proto import EnterpriseTopazSidekickShareMeetingDocsCardProto
from .people_promotion_card import PeoplePromotionCard
from .third_party_generic_card import ThirdPartyGenericCard


class EnterpriseTopazSidekickAssistCardProto(UniversalBaseModel):
    """
    Wrapper proto for the Assist cards.
    """

    agenda_group_card_proto: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAgendaGroupCardProto],
        FieldMetadata(alias="agendaGroupCardProto"),
        pydantic.Field(alias="agendaGroupCardProto", description="Agenda group card."),
    ] = None
    """
    Agenda group card.
    """

    card_metadata: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickCardMetadata],
        FieldMetadata(alias="cardMetadata"),
        pydantic.Field(
            alias="cardMetadata", description="Card metadata such as chronology and render mode of the card."
        ),
    ] = None
    """
    Card metadata such as chronology and render mode of the card.
    """

    card_type: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAssistCardProtoCardType],
        FieldMetadata(alias="cardType"),
        pydantic.Field(alias="cardType", description="Card type."),
    ] = None
    """
    Card type.
    """

    conflicting_meetings_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickConflictingEventsCardProto],
        FieldMetadata(alias="conflictingMeetingsCard"),
        pydantic.Field(alias="conflictingMeetingsCard", description="Conflicting events card."),
    ] = None
    """
    Conflicting events card.
    """

    document_list_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryList],
        FieldMetadata(alias="documentListCard"),
        pydantic.Field(
            alias="documentListCard", description="Answer card for documents that are applicable to the current query."
        ),
    ] = None
    """
    Answer card for documents that are applicable to the current query.
    """

    documents_with_mentions: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryList],
        FieldMetadata(alias="documentsWithMentions"),
        pydantic.Field(alias="documentsWithMentions", description="Documents with mentions."),
    ] = None
    """
    Documents with mentions.
    """

    find_meeting_time_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickFindMeetingTimeCardProto],
        FieldMetadata(alias="findMeetingTimeCard"),
        pydantic.Field(alias="findMeetingTimeCard", description="Find meeting time card."),
    ] = None
    """
    Find meeting time card.
    """

    generic_answer_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickGenericAnswerCard],
        FieldMetadata(alias="genericAnswerCard"),
        pydantic.Field(alias="genericAnswerCard", description="Generic answer card."),
    ] = None
    """
    Generic answer card.
    """

    get_and_keep_ahead_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickGetAndKeepAheadCardProto],
        FieldMetadata(alias="getAndKeepAheadCard"),
        pydantic.Field(alias="getAndKeepAheadCard", description="Get and keep ahead card."),
    ] = None
    """
    Get and keep ahead card.
    """

    meeting: typing.Optional[EnterpriseTopazSidekickAgendaEntry] = pydantic.Field(default=None)
    """
    Meeting card.
    """

    meeting_notes_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickMeetingNotesCardProto],
        FieldMetadata(alias="meetingNotesCard"),
        pydantic.Field(alias="meetingNotesCard", description="Meeting notes card."),
    ] = None
    """
    Meeting notes card.
    """

    meeting_notes_card_request: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickMeetingNotesCardRequest],
        FieldMetadata(alias="meetingNotesCardRequest"),
        pydantic.Field(alias="meetingNotesCardRequest", description="Request for meeting notes card."),
    ] = None
    """
    Request for meeting notes card.
    """

    people_disambiguation_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleDisambiguationCard],
        FieldMetadata(alias="peopleDisambiguationCard"),
        pydantic.Field(alias="peopleDisambiguationCard", description="The people disambiguation card."),
    ] = None
    """
    The people disambiguation card.
    """

    people_promotion_card: typing_extensions.Annotated[
        typing.Optional[PeoplePromotionCard],
        FieldMetadata(alias="peoplePromotionCard"),
        pydantic.Field(alias="peoplePromotionCard", description="People Search promotion card."),
    ] = None
    """
    People Search promotion card.
    """

    person_answer_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard],
        FieldMetadata(alias="personAnswerCard"),
        pydantic.Field(alias="personAnswerCard", description="Answer card that represents a single person."),
    ] = None
    """
    Answer card that represents a single person.
    """

    person_profile_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPersonProfileCard],
        FieldMetadata(alias="personProfileCard"),
        pydantic.Field(alias="personProfileCard", description="Full profile card."),
    ] = None
    """
    Full profile card.
    """

    personalized_docs_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPersonalizedDocsCardProto],
        FieldMetadata(alias="personalizedDocsCard"),
        pydantic.Field(alias="personalizedDocsCard", description="Card with recommended documents for the user."),
    ] = None
    """
    Card with recommended documents for the user.
    """

    related_people_answer_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard],
        FieldMetadata(alias="relatedPeopleAnswerCard"),
        pydantic.Field(
            alias="relatedPeopleAnswerCard",
            description="Answer card that represents a list of people related to a person.",
        ),
    ] = None
    """
    Answer card that represents a list of people related to a person.
    """

    share_meeting_docs_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickShareMeetingDocsCardProto],
        FieldMetadata(alias="shareMeetingDocsCard"),
        pydantic.Field(alias="shareMeetingDocsCard", description="Sahre meeting docs card."),
    ] = None
    """
    Sahre meeting docs card.
    """

    shared_documents: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryList],
        FieldMetadata(alias="sharedDocuments"),
        pydantic.Field(alias="sharedDocuments", description="Shared documents."),
    ] = None
    """
    Shared documents.
    """

    suggested_query_answer_card: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAnswerSuggestedQueryAnswerCard],
        FieldMetadata(alias="suggestedQueryAnswerCard"),
        pydantic.Field(
            alias="suggestedQueryAnswerCard",
            description="Answer card for what natural language queries the user can ask.",
        ),
    ] = None
    """
    Answer card for what natural language queries the user can ask.
    """

    third_party_answer_card: typing_extensions.Annotated[
        typing.Optional[ThirdPartyGenericCard],
        FieldMetadata(alias="thirdPartyAnswerCard"),
        pydantic.Field(alias="thirdPartyAnswerCard", description="Third party answer cards."),
    ] = None
    """
    Third party answer cards.
    """

    work_in_progress_card_proto: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickRecentDocumentsCardProto],
        FieldMetadata(alias="workInProgressCardProto"),
        pydantic.Field(alias="workInProgressCardProto", description="Work In Progress card."),
    ] = None
    """
    Work In Progress card.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickAssistCardProto)
