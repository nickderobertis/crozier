



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action import Action
    from .audit_logging_settings import AuditLoggingSettings
    from .background_colored_text import BackgroundColoredText
    from .background_colored_text_background_color import BackgroundColoredTextBackgroundColor
    from .boolean_operator_options import BooleanOperatorOptions
    from .boolean_property_options import BooleanPropertyOptions
    from .check_access_response import CheckAccessResponse
    from .composite_filter import CompositeFilter
    from .composite_filter_logic_operator import CompositeFilterLogicOperator
    from .content import Content
    from .context import Context
    from .context_app_item import ContextAppItem
    from .context_attribute import ContextAttribute
    from .context_surface_item import ContextSurfaceItem
    from .context_type_item import ContextTypeItem
    from .customer_index_stats import CustomerIndexStats
    from .customer_query_stats import CustomerQueryStats
    from .customer_search_application_stats import CustomerSearchApplicationStats
    from .customer_session_stats import CustomerSessionStats
    from .customer_settings import CustomerSettings
    from .customer_user_stats import CustomerUserStats
    from .data_source import DataSource
    from .data_source_index_stats import DataSourceIndexStats
    from .data_source_restriction import DataSourceRestriction
    from .date import Date
    from .date_operator_options import DateOperatorOptions
    from .date_property_options import DatePropertyOptions
    from .date_values import DateValues
    from .debug_options import DebugOptions
    from .displayed_property import DisplayedProperty
    from .double_operator_options import DoubleOperatorOptions
    from .double_property_options import DoublePropertyOptions
    from .double_values import DoubleValues
    from .drive_follow_up_restrict import DriveFollowUpRestrict
    from .drive_follow_up_restrict_type import DriveFollowUpRestrictType
    from .drive_location_restrict import DriveLocationRestrict
    from .drive_location_restrict_type import DriveLocationRestrictType
    from .drive_mime_type_restrict import DriveMimeTypeRestrict
    from .drive_mime_type_restrict_type import DriveMimeTypeRestrictType
    from .drive_time_span_restrict import DriveTimeSpanRestrict
    from .drive_time_span_restrict_type import DriveTimeSpanRestrictType
    from .email_address import EmailAddress
    from .enterprise_topaz_frontend_teams_link import EnterpriseTopazFrontendTeamsLink
    from .enterprise_topaz_frontend_teams_person_core_phone_number import (
        EnterpriseTopazFrontendTeamsPersonCorePhoneNumber,
    )
    from .enterprise_topaz_frontend_teams_person_core_phone_number_type import (
        EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType,
    )
    from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry
    from .enterprise_topaz_sidekick_agenda_entry_chronology import EnterpriseTopazSidekickAgendaEntryChronology
    from .enterprise_topaz_sidekick_agenda_entry_current_user_attending_status import (
        EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus,
    )
    from .enterprise_topaz_sidekick_agenda_group_card_proto import EnterpriseTopazSidekickAgendaGroupCardProto
    from .enterprise_topaz_sidekick_agenda_group_card_proto_context import (
        EnterpriseTopazSidekickAgendaGroupCardProtoContext,
    )
    from .enterprise_topaz_sidekick_agenda_group_card_proto_context_events_restrict import (
        EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict,
    )
    from .enterprise_topaz_sidekick_agenda_item import EnterpriseTopazSidekickAgendaItem
    from .enterprise_topaz_sidekick_answer_answer_list import EnterpriseTopazSidekickAnswerAnswerList
    from .enterprise_topaz_sidekick_answer_answer_list_labeled_answer import (
        EnterpriseTopazSidekickAnswerAnswerListLabeledAnswer,
    )
    from .enterprise_topaz_sidekick_answer_answer_list_type import EnterpriseTopazSidekickAnswerAnswerListType
    from .enterprise_topaz_sidekick_answer_suggested_query_answer_card import (
        EnterpriseTopazSidekickAnswerSuggestedQueryAnswerCard,
    )
    from .enterprise_topaz_sidekick_answer_suggested_query_category import (
        EnterpriseTopazSidekickAnswerSuggestedQueryCategory,
    )
    from .enterprise_topaz_sidekick_answer_suggested_query_category_category import (
        EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory,
    )
    from .enterprise_topaz_sidekick_assist_card_proto import EnterpriseTopazSidekickAssistCardProto
    from .enterprise_topaz_sidekick_assist_card_proto_card_type import EnterpriseTopazSidekickAssistCardProtoCardType
    from .enterprise_topaz_sidekick_card_metadata import EnterpriseTopazSidekickCardMetadata
    from .enterprise_topaz_sidekick_card_metadata_card_category import EnterpriseTopazSidekickCardMetadataCardCategory
    from .enterprise_topaz_sidekick_card_metadata_chronology import EnterpriseTopazSidekickCardMetadataChronology
    from .enterprise_topaz_sidekick_card_metadata_render_mode import EnterpriseTopazSidekickCardMetadataRenderMode
    from .enterprise_topaz_sidekick_common_debug_info import EnterpriseTopazSidekickCommonDebugInfo
    from .enterprise_topaz_sidekick_common_document import EnterpriseTopazSidekickCommonDocument
    from .enterprise_topaz_sidekick_common_document_access_type import EnterpriseTopazSidekickCommonDocumentAccessType
    from .enterprise_topaz_sidekick_common_document_drive_document_metadata import (
        EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata,
    )
    from .enterprise_topaz_sidekick_common_document_drive_document_metadata_scope import (
        EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope,
    )
    from .enterprise_topaz_sidekick_common_document_justification import (
        EnterpriseTopazSidekickCommonDocumentJustification,
    )
    from .enterprise_topaz_sidekick_common_document_justification_reason import (
        EnterpriseTopazSidekickCommonDocumentJustificationReason,
    )
    from .enterprise_topaz_sidekick_common_document_provenance import EnterpriseTopazSidekickCommonDocumentProvenance
    from .enterprise_topaz_sidekick_common_document_reason import EnterpriseTopazSidekickCommonDocumentReason
    from .enterprise_topaz_sidekick_common_document_type import EnterpriseTopazSidekickCommonDocumentType
    from .enterprise_topaz_sidekick_common_person import EnterpriseTopazSidekickCommonPerson
    from .enterprise_topaz_sidekick_common_person_birthday import EnterpriseTopazSidekickCommonPersonBirthday
    from .enterprise_topaz_sidekick_conflicting_events_card_proto import (
        EnterpriseTopazSidekickConflictingEventsCardProto,
    )
    from .enterprise_topaz_sidekick_document_group import EnterpriseTopazSidekickDocumentGroup
    from .enterprise_topaz_sidekick_document_group_group_type import EnterpriseTopazSidekickDocumentGroupGroupType
    from .enterprise_topaz_sidekick_document_per_category_list import EnterpriseTopazSidekickDocumentPerCategoryList
    from .enterprise_topaz_sidekick_document_per_category_list_document_per_category_list_entry import (
        EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry,
    )
    from .enterprise_topaz_sidekick_document_per_category_list_document_per_category_list_entry_category import (
        EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory,
    )
    from .enterprise_topaz_sidekick_document_per_category_list_list_type import (
        EnterpriseTopazSidekickDocumentPerCategoryListListType,
    )
    from .enterprise_topaz_sidekick_find_meeting_time_card_proto import EnterpriseTopazSidekickFindMeetingTimeCardProto
    from .enterprise_topaz_sidekick_gap import EnterpriseTopazSidekickGap
    from .enterprise_topaz_sidekick_generic_answer_card import EnterpriseTopazSidekickGenericAnswerCard
    from .enterprise_topaz_sidekick_get_and_keep_ahead_card_proto import EnterpriseTopazSidekickGetAndKeepAheadCardProto
    from .enterprise_topaz_sidekick_get_and_keep_ahead_card_proto_declined_events import (
        EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents,
    )
    from .enterprise_topaz_sidekick_meeting_notes_card_error import EnterpriseTopazSidekickMeetingNotesCardError
    from .enterprise_topaz_sidekick_meeting_notes_card_error_reason import (
        EnterpriseTopazSidekickMeetingNotesCardErrorReason,
    )
    from .enterprise_topaz_sidekick_meeting_notes_card_proto import EnterpriseTopazSidekickMeetingNotesCardProto
    from .enterprise_topaz_sidekick_meeting_notes_card_request import EnterpriseTopazSidekickMeetingNotesCardRequest
    from .enterprise_topaz_sidekick_meeting_notes_card_request_can_create_for_item import (
        EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem,
    )
    from .enterprise_topaz_sidekick_nlp_metadata import EnterpriseTopazSidekickNlpMetadata
    from .enterprise_topaz_sidekick_people_answer_disambiguation_info import (
        EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo,
    )
    from .enterprise_topaz_sidekick_people_answer_disambiguation_info_disambiguation_person import (
        EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson,
    )
    from .enterprise_topaz_sidekick_people_answer_people_answer_card_header import (
        EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader,
    )
    from .enterprise_topaz_sidekick_people_answer_person_answer_card import (
        EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard,
    )
    from .enterprise_topaz_sidekick_people_answer_person_answer_card_response_status import (
        EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus,
    )
    from .enterprise_topaz_sidekick_people_answer_related_people_answer_card import (
        EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard,
    )
    from .enterprise_topaz_sidekick_people_answer_related_people_answer_card_relation_type import (
        EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType,
    )
    from .enterprise_topaz_sidekick_people_answer_related_people_answer_card_response_status import (
        EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus,
    )
    from .enterprise_topaz_sidekick_people_disambiguation_card import EnterpriseTopazSidekickPeopleDisambiguationCard
    from .enterprise_topaz_sidekick_person import EnterpriseTopazSidekickPerson
    from .enterprise_topaz_sidekick_person_affinity_level import EnterpriseTopazSidekickPersonAffinityLevel
    from .enterprise_topaz_sidekick_person_attending_status import EnterpriseTopazSidekickPersonAttendingStatus
    from .enterprise_topaz_sidekick_person_profile_card import EnterpriseTopazSidekickPersonProfileCard
    from .enterprise_topaz_sidekick_person_profile_card_related_people import (
        EnterpriseTopazSidekickPersonProfileCardRelatedPeople,
    )
    from .enterprise_topaz_sidekick_person_profile_card_related_people_relation import (
        EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation,
    )
    from .enterprise_topaz_sidekick_personalized_docs_card_proto import EnterpriseTopazSidekickPersonalizedDocsCardProto
    from .enterprise_topaz_sidekick_ranking_params import EnterpriseTopazSidekickRankingParams
    from .enterprise_topaz_sidekick_ranking_params_priority import EnterpriseTopazSidekickRankingParamsPriority
    from .enterprise_topaz_sidekick_ranking_params_type import EnterpriseTopazSidekickRankingParamsType
    from .enterprise_topaz_sidekick_recent_documents_card_proto import EnterpriseTopazSidekickRecentDocumentsCardProto
    from .enterprise_topaz_sidekick_scheduled_meeting import EnterpriseTopazSidekickScheduledMeeting
    from .enterprise_topaz_sidekick_share_meeting_docs_card_proto import (
        EnterpriseTopazSidekickShareMeetingDocsCardProto,
    )
    from .enterprise_topaz_sidekick_time_slot import EnterpriseTopazSidekickTimeSlot
    from .enum_operator_options import EnumOperatorOptions
    from .enum_property_options import EnumPropertyOptions
    from .enum_property_options_ordered_ranking import EnumPropertyOptionsOrderedRanking
    from .enum_value_pair import EnumValuePair
    from .enum_values import EnumValues
    from .error_info import ErrorInfo
    from .error_message import ErrorMessage
    from .facet_bucket import FacetBucket
    from .facet_options import FacetOptions
    from .facet_result import FacetResult
    from .field_violation import FieldViolation
    from .filter import Filter
    from .filter_options import FilterOptions
    from .freshness_options import FreshnessOptions
    from .g_suite_principal import GSuitePrincipal
    from .get_customer_index_stats_response import GetCustomerIndexStatsResponse
    from .get_customer_query_stats_response import GetCustomerQueryStatsResponse
    from .get_customer_search_application_stats_response import GetCustomerSearchApplicationStatsResponse
    from .get_customer_session_stats_response import GetCustomerSessionStatsResponse
    from .get_customer_user_stats_response import GetCustomerUserStatsResponse
    from .get_data_source_index_stats_response import GetDataSourceIndexStatsResponse
    from .get_search_application_query_stats_response import GetSearchApplicationQueryStatsResponse
    from .get_search_application_session_stats_response import GetSearchApplicationSessionStatsResponse
    from .get_search_application_user_stats_response import GetSearchApplicationUserStatsResponse
    from .html_operator_options import HtmlOperatorOptions
    from .html_property_options import HtmlPropertyOptions
    from .html_values import HtmlValues
    from .index_item_options import IndexItemOptions
    from .integer_faceting_options import IntegerFacetingOptions
    from .integer_operator_options import IntegerOperatorOptions
    from .integer_property_options import IntegerPropertyOptions
    from .integer_property_options_ordered_ranking import IntegerPropertyOptionsOrderedRanking
    from .integer_values import IntegerValues
    from .interaction import Interaction
    from .interaction_type import InteractionType
    from .item import Item
    from .item_acl import ItemAcl
    from .item_acl_acl_inheritance_type import ItemAclAclInheritanceType
    from .item_content import ItemContent
    from .item_content_content_format import ItemContentContentFormat
    from .item_count_by_status import ItemCountByStatus
    from .item_count_by_status_status_code import ItemCountByStatusStatusCode
    from .item_item_type import ItemItemType
    from .item_metadata import ItemMetadata
    from .item_status import ItemStatus
    from .item_status_code import ItemStatusCode
    from .item_structured_data import ItemStructuredData
    from .list_data_source_response import ListDataSourceResponse
    from .list_item_names_for_unmapped_identity_response import ListItemNamesForUnmappedIdentityResponse
    from .list_items_response import ListItemsResponse
    from .list_operations_response import ListOperationsResponse
    from .list_query_sources_response import ListQuerySourcesResponse
    from .list_search_applications_response import ListSearchApplicationsResponse
    from .list_unmapped_identities_response import ListUnmappedIdentitiesResponse
    from .map_info import MapInfo
    from .map_tile import MapTile
    from .match_range import MatchRange
    from .media import Media
    from .metadata import Metadata
    from .metaline import Metaline
    from .name import Name
    from .named_property import NamedProperty
    from .oauth_scope import OauthScope
    from .object_definition import ObjectDefinition
    from .object_display_options import ObjectDisplayOptions
    from .object_options import ObjectOptions
    from .object_property_options import ObjectPropertyOptions
    from .object_values import ObjectValues
    from .operation import Operation
    from .people_promotion_card import PeoplePromotionCard
    from .people_suggestion import PeopleSuggestion
    from .person import Person
    from .person_core import PersonCore
    from .person_core_availability_status import PersonCoreAvailabilityStatus
    from .phone_number import PhoneNumber
    from .phone_number_type import PhoneNumberType
    from .photo import Photo
    from .poll_items_response import PollItemsResponse
    from .principal import Principal
    from .processing_error import ProcessingError
    from .processing_error_code import ProcessingErrorCode
    from .property_definition import PropertyDefinition
    from .property_display_options import PropertyDisplayOptions
    from .push_item import PushItem
    from .push_item_type import PushItemType
    from .query_activity import QueryActivity
    from .query_count_by_status import QueryCountByStatus
    from .query_interpretation import QueryInterpretation
    from .query_interpretation_config import QueryInterpretationConfig
    from .query_interpretation_interpretation_type import QueryInterpretationInterpretationType
    from .query_interpretation_options import QueryInterpretationOptions
    from .query_interpretation_reason import QueryInterpretationReason
    from .query_item import QueryItem
    from .query_operator import QueryOperator
    from .query_operator_type import QueryOperatorType
    from .query_source import QuerySource
    from .query_suggestion import QuerySuggestion
    from .remove_activity_response import RemoveActivityResponse
    from .repository_error import RepositoryError
    from .repository_error_type import RepositoryErrorType
    from .request_options import RequestOptions
    from .response_debug_info import ResponseDebugInfo
    from .restrict_item import RestrictItem
    from .result_counts import ResultCounts
    from .result_debug_info import ResultDebugInfo
    from .result_display_field import ResultDisplayField
    from .result_display_line import ResultDisplayLine
    from .result_display_metadata import ResultDisplayMetadata
    from .retrieval_importance import RetrievalImportance
    from .retrieval_importance_importance import RetrievalImportanceImportance
    from .safe_html_proto import SafeHtmlProto
    from .safe_url_proto import SafeUrlProto
    from .schema import Schema
    from .scoring_config import ScoringConfig
    from .search_application import SearchApplication
    from .search_application_query_stats import SearchApplicationQueryStats
    from .search_application_session_stats import SearchApplicationSessionStats
    from .search_application_user_stats import SearchApplicationUserStats
    from .search_items_by_view_url_response import SearchItemsByViewUrlResponse
    from .search_quality_metadata import SearchQualityMetadata
    from .search_response import SearchResponse
    from .search_result import SearchResult
    from .snippet import Snippet
    from .sort_options import SortOptions
    from .sort_options_sort_order import SortOptionsSortOrder
    from .source import Source
    from .source_config import SourceConfig
    from .source_crowding_config import SourceCrowdingConfig
    from .source_predefined_source import SourcePredefinedSource
    from .source_result_count import SourceResultCount
    from .source_scoring_config import SourceScoringConfig
    from .source_scoring_config_source_importance import SourceScoringConfigSourceImportance
    from .spell_result import SpellResult
    from .spell_result_suggestion_type import SpellResultSuggestionType
    from .status import Status
    from .structured_data_object import StructuredDataObject
    from .structured_result import StructuredResult
    from .suggest_response import SuggestResponse
    from .suggest_result import SuggestResult
    from .text_operator_options import TextOperatorOptions
    from .text_property_options import TextPropertyOptions
    from .text_values import TextValues
    from .third_party_generic_card import ThirdPartyGenericCard
    from .timestamp_operator_options import TimestampOperatorOptions
    from .timestamp_property_options import TimestampPropertyOptions
    from .timestamp_values import TimestampValues
    from .unmapped_identity import UnmappedIdentity
    from .unmapped_identity_resolution_status_code import UnmappedIdentityResolutionStatusCode
    from .update_data_source_request import UpdateDataSourceRequest
    from .upload_item_ref import UploadItemRef
    from .user_activity import UserActivity
    from .value import Value
    from .value_filter import ValueFilter
    from .vpc_settings import VpcSettings
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".action",
    "AuditLoggingSettings": ".audit_logging_settings",
    "BackgroundColoredText": ".background_colored_text",
    "BackgroundColoredTextBackgroundColor": ".background_colored_text_background_color",
    "BooleanOperatorOptions": ".boolean_operator_options",
    "BooleanPropertyOptions": ".boolean_property_options",
    "CheckAccessResponse": ".check_access_response",
    "CompositeFilter": ".composite_filter",
    "CompositeFilterLogicOperator": ".composite_filter_logic_operator",
    "Content": ".content",
    "Context": ".context",
    "ContextAppItem": ".context_app_item",
    "ContextAttribute": ".context_attribute",
    "ContextSurfaceItem": ".context_surface_item",
    "ContextTypeItem": ".context_type_item",
    "CustomerIndexStats": ".customer_index_stats",
    "CustomerQueryStats": ".customer_query_stats",
    "CustomerSearchApplicationStats": ".customer_search_application_stats",
    "CustomerSessionStats": ".customer_session_stats",
    "CustomerSettings": ".customer_settings",
    "CustomerUserStats": ".customer_user_stats",
    "DataSource": ".data_source",
    "DataSourceIndexStats": ".data_source_index_stats",
    "DataSourceRestriction": ".data_source_restriction",
    "Date": ".date",
    "DateOperatorOptions": ".date_operator_options",
    "DatePropertyOptions": ".date_property_options",
    "DateValues": ".date_values",
    "DebugOptions": ".debug_options",
    "DisplayedProperty": ".displayed_property",
    "DoubleOperatorOptions": ".double_operator_options",
    "DoublePropertyOptions": ".double_property_options",
    "DoubleValues": ".double_values",
    "DriveFollowUpRestrict": ".drive_follow_up_restrict",
    "DriveFollowUpRestrictType": ".drive_follow_up_restrict_type",
    "DriveLocationRestrict": ".drive_location_restrict",
    "DriveLocationRestrictType": ".drive_location_restrict_type",
    "DriveMimeTypeRestrict": ".drive_mime_type_restrict",
    "DriveMimeTypeRestrictType": ".drive_mime_type_restrict_type",
    "DriveTimeSpanRestrict": ".drive_time_span_restrict",
    "DriveTimeSpanRestrictType": ".drive_time_span_restrict_type",
    "EmailAddress": ".email_address",
    "EnterpriseTopazFrontendTeamsLink": ".enterprise_topaz_frontend_teams_link",
    "EnterpriseTopazFrontendTeamsPersonCorePhoneNumber": ".enterprise_topaz_frontend_teams_person_core_phone_number",
    "EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType": ".enterprise_topaz_frontend_teams_person_core_phone_number_type",
    "EnterpriseTopazSidekickAgendaEntry": ".enterprise_topaz_sidekick_agenda_entry",
    "EnterpriseTopazSidekickAgendaEntryChronology": ".enterprise_topaz_sidekick_agenda_entry_chronology",
    "EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus": ".enterprise_topaz_sidekick_agenda_entry_current_user_attending_status",
    "EnterpriseTopazSidekickAgendaGroupCardProto": ".enterprise_topaz_sidekick_agenda_group_card_proto",
    "EnterpriseTopazSidekickAgendaGroupCardProtoContext": ".enterprise_topaz_sidekick_agenda_group_card_proto_context",
    "EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict": ".enterprise_topaz_sidekick_agenda_group_card_proto_context_events_restrict",
    "EnterpriseTopazSidekickAgendaItem": ".enterprise_topaz_sidekick_agenda_item",
    "EnterpriseTopazSidekickAnswerAnswerList": ".enterprise_topaz_sidekick_answer_answer_list",
    "EnterpriseTopazSidekickAnswerAnswerListLabeledAnswer": ".enterprise_topaz_sidekick_answer_answer_list_labeled_answer",
    "EnterpriseTopazSidekickAnswerAnswerListType": ".enterprise_topaz_sidekick_answer_answer_list_type",
    "EnterpriseTopazSidekickAnswerSuggestedQueryAnswerCard": ".enterprise_topaz_sidekick_answer_suggested_query_answer_card",
    "EnterpriseTopazSidekickAnswerSuggestedQueryCategory": ".enterprise_topaz_sidekick_answer_suggested_query_category",
    "EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory": ".enterprise_topaz_sidekick_answer_suggested_query_category_category",
    "EnterpriseTopazSidekickAssistCardProto": ".enterprise_topaz_sidekick_assist_card_proto",
    "EnterpriseTopazSidekickAssistCardProtoCardType": ".enterprise_topaz_sidekick_assist_card_proto_card_type",
    "EnterpriseTopazSidekickCardMetadata": ".enterprise_topaz_sidekick_card_metadata",
    "EnterpriseTopazSidekickCardMetadataCardCategory": ".enterprise_topaz_sidekick_card_metadata_card_category",
    "EnterpriseTopazSidekickCardMetadataChronology": ".enterprise_topaz_sidekick_card_metadata_chronology",
    "EnterpriseTopazSidekickCardMetadataRenderMode": ".enterprise_topaz_sidekick_card_metadata_render_mode",
    "EnterpriseTopazSidekickCommonDebugInfo": ".enterprise_topaz_sidekick_common_debug_info",
    "EnterpriseTopazSidekickCommonDocument": ".enterprise_topaz_sidekick_common_document",
    "EnterpriseTopazSidekickCommonDocumentAccessType": ".enterprise_topaz_sidekick_common_document_access_type",
    "EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata": ".enterprise_topaz_sidekick_common_document_drive_document_metadata",
    "EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope": ".enterprise_topaz_sidekick_common_document_drive_document_metadata_scope",
    "EnterpriseTopazSidekickCommonDocumentJustification": ".enterprise_topaz_sidekick_common_document_justification",
    "EnterpriseTopazSidekickCommonDocumentJustificationReason": ".enterprise_topaz_sidekick_common_document_justification_reason",
    "EnterpriseTopazSidekickCommonDocumentProvenance": ".enterprise_topaz_sidekick_common_document_provenance",
    "EnterpriseTopazSidekickCommonDocumentReason": ".enterprise_topaz_sidekick_common_document_reason",
    "EnterpriseTopazSidekickCommonDocumentType": ".enterprise_topaz_sidekick_common_document_type",
    "EnterpriseTopazSidekickCommonPerson": ".enterprise_topaz_sidekick_common_person",
    "EnterpriseTopazSidekickCommonPersonBirthday": ".enterprise_topaz_sidekick_common_person_birthday",
    "EnterpriseTopazSidekickConflictingEventsCardProto": ".enterprise_topaz_sidekick_conflicting_events_card_proto",
    "EnterpriseTopazSidekickDocumentGroup": ".enterprise_topaz_sidekick_document_group",
    "EnterpriseTopazSidekickDocumentGroupGroupType": ".enterprise_topaz_sidekick_document_group_group_type",
    "EnterpriseTopazSidekickDocumentPerCategoryList": ".enterprise_topaz_sidekick_document_per_category_list",
    "EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry": ".enterprise_topaz_sidekick_document_per_category_list_document_per_category_list_entry",
    "EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory": ".enterprise_topaz_sidekick_document_per_category_list_document_per_category_list_entry_category",
    "EnterpriseTopazSidekickDocumentPerCategoryListListType": ".enterprise_topaz_sidekick_document_per_category_list_list_type",
    "EnterpriseTopazSidekickFindMeetingTimeCardProto": ".enterprise_topaz_sidekick_find_meeting_time_card_proto",
    "EnterpriseTopazSidekickGap": ".enterprise_topaz_sidekick_gap",
    "EnterpriseTopazSidekickGenericAnswerCard": ".enterprise_topaz_sidekick_generic_answer_card",
    "EnterpriseTopazSidekickGetAndKeepAheadCardProto": ".enterprise_topaz_sidekick_get_and_keep_ahead_card_proto",
    "EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents": ".enterprise_topaz_sidekick_get_and_keep_ahead_card_proto_declined_events",
    "EnterpriseTopazSidekickMeetingNotesCardError": ".enterprise_topaz_sidekick_meeting_notes_card_error",
    "EnterpriseTopazSidekickMeetingNotesCardErrorReason": ".enterprise_topaz_sidekick_meeting_notes_card_error_reason",
    "EnterpriseTopazSidekickMeetingNotesCardProto": ".enterprise_topaz_sidekick_meeting_notes_card_proto",
    "EnterpriseTopazSidekickMeetingNotesCardRequest": ".enterprise_topaz_sidekick_meeting_notes_card_request",
    "EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem": ".enterprise_topaz_sidekick_meeting_notes_card_request_can_create_for_item",
    "EnterpriseTopazSidekickNlpMetadata": ".enterprise_topaz_sidekick_nlp_metadata",
    "EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo": ".enterprise_topaz_sidekick_people_answer_disambiguation_info",
    "EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson": ".enterprise_topaz_sidekick_people_answer_disambiguation_info_disambiguation_person",
    "EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader": ".enterprise_topaz_sidekick_people_answer_people_answer_card_header",
    "EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard": ".enterprise_topaz_sidekick_people_answer_person_answer_card",
    "EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus": ".enterprise_topaz_sidekick_people_answer_person_answer_card_response_status",
    "EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard": ".enterprise_topaz_sidekick_people_answer_related_people_answer_card",
    "EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType": ".enterprise_topaz_sidekick_people_answer_related_people_answer_card_relation_type",
    "EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus": ".enterprise_topaz_sidekick_people_answer_related_people_answer_card_response_status",
    "EnterpriseTopazSidekickPeopleDisambiguationCard": ".enterprise_topaz_sidekick_people_disambiguation_card",
    "EnterpriseTopazSidekickPerson": ".enterprise_topaz_sidekick_person",
    "EnterpriseTopazSidekickPersonAffinityLevel": ".enterprise_topaz_sidekick_person_affinity_level",
    "EnterpriseTopazSidekickPersonAttendingStatus": ".enterprise_topaz_sidekick_person_attending_status",
    "EnterpriseTopazSidekickPersonProfileCard": ".enterprise_topaz_sidekick_person_profile_card",
    "EnterpriseTopazSidekickPersonProfileCardRelatedPeople": ".enterprise_topaz_sidekick_person_profile_card_related_people",
    "EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation": ".enterprise_topaz_sidekick_person_profile_card_related_people_relation",
    "EnterpriseTopazSidekickPersonalizedDocsCardProto": ".enterprise_topaz_sidekick_personalized_docs_card_proto",
    "EnterpriseTopazSidekickRankingParams": ".enterprise_topaz_sidekick_ranking_params",
    "EnterpriseTopazSidekickRankingParamsPriority": ".enterprise_topaz_sidekick_ranking_params_priority",
    "EnterpriseTopazSidekickRankingParamsType": ".enterprise_topaz_sidekick_ranking_params_type",
    "EnterpriseTopazSidekickRecentDocumentsCardProto": ".enterprise_topaz_sidekick_recent_documents_card_proto",
    "EnterpriseTopazSidekickScheduledMeeting": ".enterprise_topaz_sidekick_scheduled_meeting",
    "EnterpriseTopazSidekickShareMeetingDocsCardProto": ".enterprise_topaz_sidekick_share_meeting_docs_card_proto",
    "EnterpriseTopazSidekickTimeSlot": ".enterprise_topaz_sidekick_time_slot",
    "EnumOperatorOptions": ".enum_operator_options",
    "EnumPropertyOptions": ".enum_property_options",
    "EnumPropertyOptionsOrderedRanking": ".enum_property_options_ordered_ranking",
    "EnumValuePair": ".enum_value_pair",
    "EnumValues": ".enum_values",
    "ErrorInfo": ".error_info",
    "ErrorMessage": ".error_message",
    "FacetBucket": ".facet_bucket",
    "FacetOptions": ".facet_options",
    "FacetResult": ".facet_result",
    "FieldViolation": ".field_violation",
    "Filter": ".filter",
    "FilterOptions": ".filter_options",
    "FreshnessOptions": ".freshness_options",
    "GSuitePrincipal": ".g_suite_principal",
    "GetCustomerIndexStatsResponse": ".get_customer_index_stats_response",
    "GetCustomerQueryStatsResponse": ".get_customer_query_stats_response",
    "GetCustomerSearchApplicationStatsResponse": ".get_customer_search_application_stats_response",
    "GetCustomerSessionStatsResponse": ".get_customer_session_stats_response",
    "GetCustomerUserStatsResponse": ".get_customer_user_stats_response",
    "GetDataSourceIndexStatsResponse": ".get_data_source_index_stats_response",
    "GetSearchApplicationQueryStatsResponse": ".get_search_application_query_stats_response",
    "GetSearchApplicationSessionStatsResponse": ".get_search_application_session_stats_response",
    "GetSearchApplicationUserStatsResponse": ".get_search_application_user_stats_response",
    "HtmlOperatorOptions": ".html_operator_options",
    "HtmlPropertyOptions": ".html_property_options",
    "HtmlValues": ".html_values",
    "IndexItemOptions": ".index_item_options",
    "IntegerFacetingOptions": ".integer_faceting_options",
    "IntegerOperatorOptions": ".integer_operator_options",
    "IntegerPropertyOptions": ".integer_property_options",
    "IntegerPropertyOptionsOrderedRanking": ".integer_property_options_ordered_ranking",
    "IntegerValues": ".integer_values",
    "Interaction": ".interaction",
    "InteractionType": ".interaction_type",
    "Item": ".item",
    "ItemAcl": ".item_acl",
    "ItemAclAclInheritanceType": ".item_acl_acl_inheritance_type",
    "ItemContent": ".item_content",
    "ItemContentContentFormat": ".item_content_content_format",
    "ItemCountByStatus": ".item_count_by_status",
    "ItemCountByStatusStatusCode": ".item_count_by_status_status_code",
    "ItemItemType": ".item_item_type",
    "ItemMetadata": ".item_metadata",
    "ItemStatus": ".item_status",
    "ItemStatusCode": ".item_status_code",
    "ItemStructuredData": ".item_structured_data",
    "ListDataSourceResponse": ".list_data_source_response",
    "ListItemNamesForUnmappedIdentityResponse": ".list_item_names_for_unmapped_identity_response",
    "ListItemsResponse": ".list_items_response",
    "ListOperationsResponse": ".list_operations_response",
    "ListQuerySourcesResponse": ".list_query_sources_response",
    "ListSearchApplicationsResponse": ".list_search_applications_response",
    "ListUnmappedIdentitiesResponse": ".list_unmapped_identities_response",
    "MapInfo": ".map_info",
    "MapTile": ".map_tile",
    "MatchRange": ".match_range",
    "Media": ".media",
    "Metadata": ".metadata",
    "Metaline": ".metaline",
    "Name": ".name",
    "NamedProperty": ".named_property",
    "OauthScope": ".oauth_scope",
    "ObjectDefinition": ".object_definition",
    "ObjectDisplayOptions": ".object_display_options",
    "ObjectOptions": ".object_options",
    "ObjectPropertyOptions": ".object_property_options",
    "ObjectValues": ".object_values",
    "Operation": ".operation",
    "PeoplePromotionCard": ".people_promotion_card",
    "PeopleSuggestion": ".people_suggestion",
    "Person": ".person",
    "PersonCore": ".person_core",
    "PersonCoreAvailabilityStatus": ".person_core_availability_status",
    "PhoneNumber": ".phone_number",
    "PhoneNumberType": ".phone_number_type",
    "Photo": ".photo",
    "PollItemsResponse": ".poll_items_response",
    "Principal": ".principal",
    "ProcessingError": ".processing_error",
    "ProcessingErrorCode": ".processing_error_code",
    "PropertyDefinition": ".property_definition",
    "PropertyDisplayOptions": ".property_display_options",
    "PushItem": ".push_item",
    "PushItemType": ".push_item_type",
    "QueryActivity": ".query_activity",
    "QueryCountByStatus": ".query_count_by_status",
    "QueryInterpretation": ".query_interpretation",
    "QueryInterpretationConfig": ".query_interpretation_config",
    "QueryInterpretationInterpretationType": ".query_interpretation_interpretation_type",
    "QueryInterpretationOptions": ".query_interpretation_options",
    "QueryInterpretationReason": ".query_interpretation_reason",
    "QueryItem": ".query_item",
    "QueryOperator": ".query_operator",
    "QueryOperatorType": ".query_operator_type",
    "QuerySource": ".query_source",
    "QuerySuggestion": ".query_suggestion",
    "RemoveActivityResponse": ".remove_activity_response",
    "RepositoryError": ".repository_error",
    "RepositoryErrorType": ".repository_error_type",
    "RequestOptions": ".request_options",
    "ResponseDebugInfo": ".response_debug_info",
    "RestrictItem": ".restrict_item",
    "ResultCounts": ".result_counts",
    "ResultDebugInfo": ".result_debug_info",
    "ResultDisplayField": ".result_display_field",
    "ResultDisplayLine": ".result_display_line",
    "ResultDisplayMetadata": ".result_display_metadata",
    "RetrievalImportance": ".retrieval_importance",
    "RetrievalImportanceImportance": ".retrieval_importance_importance",
    "SafeHtmlProto": ".safe_html_proto",
    "SafeUrlProto": ".safe_url_proto",
    "Schema": ".schema",
    "ScoringConfig": ".scoring_config",
    "SearchApplication": ".search_application",
    "SearchApplicationQueryStats": ".search_application_query_stats",
    "SearchApplicationSessionStats": ".search_application_session_stats",
    "SearchApplicationUserStats": ".search_application_user_stats",
    "SearchItemsByViewUrlResponse": ".search_items_by_view_url_response",
    "SearchQualityMetadata": ".search_quality_metadata",
    "SearchResponse": ".search_response",
    "SearchResult": ".search_result",
    "Snippet": ".snippet",
    "SortOptions": ".sort_options",
    "SortOptionsSortOrder": ".sort_options_sort_order",
    "Source": ".source",
    "SourceConfig": ".source_config",
    "SourceCrowdingConfig": ".source_crowding_config",
    "SourcePredefinedSource": ".source_predefined_source",
    "SourceResultCount": ".source_result_count",
    "SourceScoringConfig": ".source_scoring_config",
    "SourceScoringConfigSourceImportance": ".source_scoring_config_source_importance",
    "SpellResult": ".spell_result",
    "SpellResultSuggestionType": ".spell_result_suggestion_type",
    "Status": ".status",
    "StructuredDataObject": ".structured_data_object",
    "StructuredResult": ".structured_result",
    "SuggestResponse": ".suggest_response",
    "SuggestResult": ".suggest_result",
    "TextOperatorOptions": ".text_operator_options",
    "TextPropertyOptions": ".text_property_options",
    "TextValues": ".text_values",
    "ThirdPartyGenericCard": ".third_party_generic_card",
    "TimestampOperatorOptions": ".timestamp_operator_options",
    "TimestampPropertyOptions": ".timestamp_property_options",
    "TimestampValues": ".timestamp_values",
    "UnmappedIdentity": ".unmapped_identity",
    "UnmappedIdentityResolutionStatusCode": ".unmapped_identity_resolution_status_code",
    "UpdateDataSourceRequest": ".update_data_source_request",
    "UploadItemRef": ".upload_item_ref",
    "UserActivity": ".user_activity",
    "Value": ".value",
    "ValueFilter": ".value_filter",
    "VpcSettings": ".vpc_settings",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Action",
    "AuditLoggingSettings",
    "BackgroundColoredText",
    "BackgroundColoredTextBackgroundColor",
    "BooleanOperatorOptions",
    "BooleanPropertyOptions",
    "CheckAccessResponse",
    "CompositeFilter",
    "CompositeFilterLogicOperator",
    "Content",
    "Context",
    "ContextAppItem",
    "ContextAttribute",
    "ContextSurfaceItem",
    "ContextTypeItem",
    "CustomerIndexStats",
    "CustomerQueryStats",
    "CustomerSearchApplicationStats",
    "CustomerSessionStats",
    "CustomerSettings",
    "CustomerUserStats",
    "DataSource",
    "DataSourceIndexStats",
    "DataSourceRestriction",
    "Date",
    "DateOperatorOptions",
    "DatePropertyOptions",
    "DateValues",
    "DebugOptions",
    "DisplayedProperty",
    "DoubleOperatorOptions",
    "DoublePropertyOptions",
    "DoubleValues",
    "DriveFollowUpRestrict",
    "DriveFollowUpRestrictType",
    "DriveLocationRestrict",
    "DriveLocationRestrictType",
    "DriveMimeTypeRestrict",
    "DriveMimeTypeRestrictType",
    "DriveTimeSpanRestrict",
    "DriveTimeSpanRestrictType",
    "EmailAddress",
    "EnterpriseTopazFrontendTeamsLink",
    "EnterpriseTopazFrontendTeamsPersonCorePhoneNumber",
    "EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType",
    "EnterpriseTopazSidekickAgendaEntry",
    "EnterpriseTopazSidekickAgendaEntryChronology",
    "EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus",
    "EnterpriseTopazSidekickAgendaGroupCardProto",
    "EnterpriseTopazSidekickAgendaGroupCardProtoContext",
    "EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict",
    "EnterpriseTopazSidekickAgendaItem",
    "EnterpriseTopazSidekickAnswerAnswerList",
    "EnterpriseTopazSidekickAnswerAnswerListLabeledAnswer",
    "EnterpriseTopazSidekickAnswerAnswerListType",
    "EnterpriseTopazSidekickAnswerSuggestedQueryAnswerCard",
    "EnterpriseTopazSidekickAnswerSuggestedQueryCategory",
    "EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory",
    "EnterpriseTopazSidekickAssistCardProto",
    "EnterpriseTopazSidekickAssistCardProtoCardType",
    "EnterpriseTopazSidekickCardMetadata",
    "EnterpriseTopazSidekickCardMetadataCardCategory",
    "EnterpriseTopazSidekickCardMetadataChronology",
    "EnterpriseTopazSidekickCardMetadataRenderMode",
    "EnterpriseTopazSidekickCommonDebugInfo",
    "EnterpriseTopazSidekickCommonDocument",
    "EnterpriseTopazSidekickCommonDocumentAccessType",
    "EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata",
    "EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope",
    "EnterpriseTopazSidekickCommonDocumentJustification",
    "EnterpriseTopazSidekickCommonDocumentJustificationReason",
    "EnterpriseTopazSidekickCommonDocumentProvenance",
    "EnterpriseTopazSidekickCommonDocumentReason",
    "EnterpriseTopazSidekickCommonDocumentType",
    "EnterpriseTopazSidekickCommonPerson",
    "EnterpriseTopazSidekickCommonPersonBirthday",
    "EnterpriseTopazSidekickConflictingEventsCardProto",
    "EnterpriseTopazSidekickDocumentGroup",
    "EnterpriseTopazSidekickDocumentGroupGroupType",
    "EnterpriseTopazSidekickDocumentPerCategoryList",
    "EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry",
    "EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory",
    "EnterpriseTopazSidekickDocumentPerCategoryListListType",
    "EnterpriseTopazSidekickFindMeetingTimeCardProto",
    "EnterpriseTopazSidekickGap",
    "EnterpriseTopazSidekickGenericAnswerCard",
    "EnterpriseTopazSidekickGetAndKeepAheadCardProto",
    "EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents",
    "EnterpriseTopazSidekickMeetingNotesCardError",
    "EnterpriseTopazSidekickMeetingNotesCardErrorReason",
    "EnterpriseTopazSidekickMeetingNotesCardProto",
    "EnterpriseTopazSidekickMeetingNotesCardRequest",
    "EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem",
    "EnterpriseTopazSidekickNlpMetadata",
    "EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo",
    "EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson",
    "EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader",
    "EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard",
    "EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus",
    "EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard",
    "EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType",
    "EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus",
    "EnterpriseTopazSidekickPeopleDisambiguationCard",
    "EnterpriseTopazSidekickPerson",
    "EnterpriseTopazSidekickPersonAffinityLevel",
    "EnterpriseTopazSidekickPersonAttendingStatus",
    "EnterpriseTopazSidekickPersonProfileCard",
    "EnterpriseTopazSidekickPersonProfileCardRelatedPeople",
    "EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation",
    "EnterpriseTopazSidekickPersonalizedDocsCardProto",
    "EnterpriseTopazSidekickRankingParams",
    "EnterpriseTopazSidekickRankingParamsPriority",
    "EnterpriseTopazSidekickRankingParamsType",
    "EnterpriseTopazSidekickRecentDocumentsCardProto",
    "EnterpriseTopazSidekickScheduledMeeting",
    "EnterpriseTopazSidekickShareMeetingDocsCardProto",
    "EnterpriseTopazSidekickTimeSlot",
    "EnumOperatorOptions",
    "EnumPropertyOptions",
    "EnumPropertyOptionsOrderedRanking",
    "EnumValuePair",
    "EnumValues",
    "ErrorInfo",
    "ErrorMessage",
    "FacetBucket",
    "FacetOptions",
    "FacetResult",
    "FieldViolation",
    "Filter",
    "FilterOptions",
    "FreshnessOptions",
    "GSuitePrincipal",
    "GetCustomerIndexStatsResponse",
    "GetCustomerQueryStatsResponse",
    "GetCustomerSearchApplicationStatsResponse",
    "GetCustomerSessionStatsResponse",
    "GetCustomerUserStatsResponse",
    "GetDataSourceIndexStatsResponse",
    "GetSearchApplicationQueryStatsResponse",
    "GetSearchApplicationSessionStatsResponse",
    "GetSearchApplicationUserStatsResponse",
    "HtmlOperatorOptions",
    "HtmlPropertyOptions",
    "HtmlValues",
    "IndexItemOptions",
    "IntegerFacetingOptions",
    "IntegerOperatorOptions",
    "IntegerPropertyOptions",
    "IntegerPropertyOptionsOrderedRanking",
    "IntegerValues",
    "Interaction",
    "InteractionType",
    "Item",
    "ItemAcl",
    "ItemAclAclInheritanceType",
    "ItemContent",
    "ItemContentContentFormat",
    "ItemCountByStatus",
    "ItemCountByStatusStatusCode",
    "ItemItemType",
    "ItemMetadata",
    "ItemStatus",
    "ItemStatusCode",
    "ItemStructuredData",
    "ListDataSourceResponse",
    "ListItemNamesForUnmappedIdentityResponse",
    "ListItemsResponse",
    "ListOperationsResponse",
    "ListQuerySourcesResponse",
    "ListSearchApplicationsResponse",
    "ListUnmappedIdentitiesResponse",
    "MapInfo",
    "MapTile",
    "MatchRange",
    "Media",
    "Metadata",
    "Metaline",
    "Name",
    "NamedProperty",
    "OauthScope",
    "ObjectDefinition",
    "ObjectDisplayOptions",
    "ObjectOptions",
    "ObjectPropertyOptions",
    "ObjectValues",
    "Operation",
    "PeoplePromotionCard",
    "PeopleSuggestion",
    "Person",
    "PersonCore",
    "PersonCoreAvailabilityStatus",
    "PhoneNumber",
    "PhoneNumberType",
    "Photo",
    "PollItemsResponse",
    "Principal",
    "ProcessingError",
    "ProcessingErrorCode",
    "PropertyDefinition",
    "PropertyDisplayOptions",
    "PushItem",
    "PushItemType",
    "QueryActivity",
    "QueryCountByStatus",
    "QueryInterpretation",
    "QueryInterpretationConfig",
    "QueryInterpretationInterpretationType",
    "QueryInterpretationOptions",
    "QueryInterpretationReason",
    "QueryItem",
    "QueryOperator",
    "QueryOperatorType",
    "QuerySource",
    "QuerySuggestion",
    "RemoveActivityResponse",
    "RepositoryError",
    "RepositoryErrorType",
    "RequestOptions",
    "ResponseDebugInfo",
    "RestrictItem",
    "ResultCounts",
    "ResultDebugInfo",
    "ResultDisplayField",
    "ResultDisplayLine",
    "ResultDisplayMetadata",
    "RetrievalImportance",
    "RetrievalImportanceImportance",
    "SafeHtmlProto",
    "SafeUrlProto",
    "Schema",
    "ScoringConfig",
    "SearchApplication",
    "SearchApplicationQueryStats",
    "SearchApplicationSessionStats",
    "SearchApplicationUserStats",
    "SearchItemsByViewUrlResponse",
    "SearchQualityMetadata",
    "SearchResponse",
    "SearchResult",
    "Snippet",
    "SortOptions",
    "SortOptionsSortOrder",
    "Source",
    "SourceConfig",
    "SourceCrowdingConfig",
    "SourcePredefinedSource",
    "SourceResultCount",
    "SourceScoringConfig",
    "SourceScoringConfigSourceImportance",
    "SpellResult",
    "SpellResultSuggestionType",
    "Status",
    "StructuredDataObject",
    "StructuredResult",
    "SuggestResponse",
    "SuggestResult",
    "TextOperatorOptions",
    "TextPropertyOptions",
    "TextValues",
    "ThirdPartyGenericCard",
    "TimestampOperatorOptions",
    "TimestampPropertyOptions",
    "TimestampValues",
    "UnmappedIdentity",
    "UnmappedIdentityResolutionStatusCode",
    "UpdateDataSourceRequest",
    "UploadItemRef",
    "UserActivity",
    "Value",
    "ValueFilter",
    "VpcSettings",
]
