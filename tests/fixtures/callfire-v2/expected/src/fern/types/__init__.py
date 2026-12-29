



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .a2p_upgrade_lease_dto import A2PUpgradeLeaseDto
    from .a2p_upgrade_lease_dto_type import A2PUpgradeLeaseDtoType
    from .a2p_upgrade_lease_page import A2PUpgradeLeasePage
    from .account import Account
    from .account_brand import AccountBrand
    from .account_country import AccountCountry
    from .account_country_or_default import AccountCountryOrDefault
    from .account_entity_type import AccountEntityType
    from .account_industry import AccountIndustry
    from .account_receiver_period_time_unit import AccountReceiverPeriodTimeUnit
    from .account_status import AccountStatus
    from .account_trust_level import AccountTrustLevel
    from .api_credential import ApiCredential
    from .api_credential_page import ApiCredentialPage
    from .api_exception_handler import ApiExceptionHandler
    from .api_validator import ApiValidator
    from .auth_controller import AuthController
    from .auth_controller_auth_brand import AuthControllerAuthBrand
    from .auth_token import AuthToken
    from .auth_token_brand import AuthTokenBrand
    from .batch import Batch
    from .batch_page import BatchPage
    from .batch_request import BatchRequest
    from .batch_status import BatchStatus
    from .billing_plan_usage import BillingPlanUsage
    from .call import Call
    from .call_broadcast import CallBroadcast
    from .call_broadcast_answering_machine_config import CallBroadcastAnsweringMachineConfig
    from .call_broadcast_page import CallBroadcastPage
    from .call_broadcast_sounds import CallBroadcastSounds
    from .call_broadcast_sounds_dnc_sound_text_voice import CallBroadcastSoundsDncSoundTextVoice
    from .call_broadcast_sounds_live_sound_text_voice import CallBroadcastSoundsLiveSoundTextVoice
    from .call_broadcast_sounds_machine_sound_text_voice import CallBroadcastSoundsMachineSoundTextVoice
    from .call_broadcast_sounds_transfer_sound_text_voice import CallBroadcastSoundsTransferSoundTextVoice
    from .call_broadcast_stats import CallBroadcastStats
    from .call_broadcast_status import CallBroadcastStatus
    from .call_final_call_result import CallFinalCallResult
    from .call_list import CallList
    from .call_page import CallPage
    from .call_recipient import CallRecipient
    from .call_recipient_voice import CallRecipientVoice
    from .call_record import CallRecord
    from .call_record_result import CallRecordResult
    from .call_recording import CallRecording
    from .call_recording_list import CallRecordingList
    from .call_recording_state import CallRecordingState
    from .call_state import CallState
    from .call_tracking_config import CallTrackingConfig
    from .caller_id import CallerId
    from .caller_id_list import CallerIdList
    from .campaign_sound import CampaignSound
    from .campaign_sound_page import CampaignSoundPage
    from .campaign_sound_status import CampaignSoundStatus
    from .contact import Contact
    from .contact_history import ContactHistory
    from .contact_list import ContactList
    from .contact_list_page import ContactListPage
    from .contact_list_status import ContactListStatus
    from .contact_page import ContactPage
    from .credit_usage import CreditUsage
    from .date_time_zone import DateTimeZone
    from .delivery_report import DeliveryReport
    from .delivery_report_delivery_category import DeliveryReportDeliveryCategory
    from .delivery_report_delivery_state import DeliveryReportDeliveryState
    from .dnc_list_dto import DncListDto
    from .do_not_contact import DoNotContact
    from .do_not_contact_page import DoNotContactPage
    from .duration import Duration
    from .error_response import ErrorResponse
    from .google_analytics import GoogleAnalytics
    from .input_stream import InputStream
    from .item_list import ItemList
    from .item_list_items_item import ItemListItemsItem
    from .item_list_universal_do_not_contact import ItemListUniversalDoNotContact
    from .item_list_webhook_resource import ItemListWebhookResource
    from .ivr_inbound_config import IvrInboundConfig
    from .keyword import Keyword
    from .keyword_config import KeywordConfig
    from .keyword_lease import KeywordLease
    from .keyword_lease_page import KeywordLeasePage
    from .keyword_lease_status import KeywordLeaseStatus
    from .keyword_lease_type import KeywordLeaseType
    from .keyword_list import KeywordList
    from .local_date import LocalDate
    from .local_time import LocalTime
    from .local_time_restriction import LocalTimeRestriction
    from .local_time_zone_restriction import LocalTimeZoneRestriction
    from .locale import Locale
    from .managed_account_dto import ManagedAccountDto
    from .managed_account_dto_state import ManagedAccountDtoState
    from .managed_accounts_page import ManagedAccountsPage
    from .media import Media
    from .media_page import MediaPage
    from .message_template_category import MessageTemplateCategory
    from .message_template_category_page import MessageTemplateCategoryPage
    from .note import Note
    from .number import Number
    from .number_config import NumberConfig
    from .number_config_config_type import NumberConfigConfigType
    from .number_config_page import NumberConfigPage
    from .number_lease import NumberLease
    from .number_lease_call_feature_status import NumberLeaseCallFeatureStatus
    from .number_lease_page import NumberLeasePage
    from .number_lease_status import NumberLeaseStatus
    from .number_lease_text_feature_status import NumberLeaseTextFeatureStatus
    from .number_lease_type import NumberLeaseType
    from .number_list import NumberList
    from .number_order import NumberOrder
    from .number_order_item import NumberOrderItem
    from .number_order_status import NumberOrderStatus
    from .o_auth_session import OAuthSession
    from .o_auth_session_brand import OAuthSessionBrand
    from .o_auth_session_grant_type import OAuthSessionGrantType
    from .page import Page
    from .page_delivery_report import PageDeliveryReport
    from .page_items_item import PageItemsItem
    from .page_keyword_lease import PageKeywordLease
    from .page_number_order import PageNumberOrder
    from .page_text import PageText
    from .page_webhook import PageWebhook
    from .question_response import QuestionResponse
    from .recipient import Recipient
    from .region import Region
    from .region_page import RegionPage
    from .resource_id import ResourceId
    from .resource_id_list import ResourceIdList
    from .retry_config import RetryConfig
    from .schedule import Schedule
    from .streaming_output import StreamingOutput
    from .string_list import StringList
    from .temporal_unit import TemporalUnit
    from .text import Text
    from .text_auto_reply import TextAutoReply
    from .text_auto_reply_page import TextAutoReplyPage
    from .text_broadcast import TextBroadcast
    from .text_broadcast_big_message_strategy import TextBroadcastBigMessageStrategy
    from .text_broadcast_create_response import TextBroadcastCreateResponse
    from .text_broadcast_page import TextBroadcastPage
    from .text_broadcast_stats_dto import TextBroadcastStatsDto
    from .text_broadcast_status import TextBroadcastStatus
    from .text_final_text_result import TextFinalTextResult
    from .text_inbound_config import TextInboundConfig
    from .text_list import TextList
    from .text_page import TextPage
    from .text_recipient import TextRecipient
    from .text_record import TextRecord
    from .text_record_text_result import TextRecordTextResult
    from .text_state import TextState
    from .time_zone import TimeZone
    from .universal_do_not_contact import UniversalDoNotContact
    from .user import User
    from .user_brand import UserBrand
    from .user_controller import UserController
    from .user_music_on_hold import UserMusicOnHold
    from .user_user_state import UserUserState
    from .webhook import Webhook
    from .webhook_page import WebhookPage
    from .webhook_resource import WebhookResource
    from .weekly_schedule import WeeklySchedule
    from .zone_id import ZoneId
    from .zone_offset import ZoneOffset
    from .zone_offset_transition import ZoneOffsetTransition
    from .zone_offset_transition_rule import ZoneOffsetTransitionRule
    from .zone_offset_transition_rule_day_of_week import ZoneOffsetTransitionRuleDayOfWeek
    from .zone_offset_transition_rule_month import ZoneOffsetTransitionRuleMonth
    from .zone_offset_transition_rule_time_definition import ZoneOffsetTransitionRuleTimeDefinition
    from .zone_rules import ZoneRules
_dynamic_imports: typing.Dict[str, str] = {
    "A2PUpgradeLeaseDto": ".a2p_upgrade_lease_dto",
    "A2PUpgradeLeaseDtoType": ".a2p_upgrade_lease_dto_type",
    "A2PUpgradeLeasePage": ".a2p_upgrade_lease_page",
    "Account": ".account",
    "AccountBrand": ".account_brand",
    "AccountCountry": ".account_country",
    "AccountCountryOrDefault": ".account_country_or_default",
    "AccountEntityType": ".account_entity_type",
    "AccountIndustry": ".account_industry",
    "AccountReceiverPeriodTimeUnit": ".account_receiver_period_time_unit",
    "AccountStatus": ".account_status",
    "AccountTrustLevel": ".account_trust_level",
    "ApiCredential": ".api_credential",
    "ApiCredentialPage": ".api_credential_page",
    "ApiExceptionHandler": ".api_exception_handler",
    "ApiValidator": ".api_validator",
    "AuthController": ".auth_controller",
    "AuthControllerAuthBrand": ".auth_controller_auth_brand",
    "AuthToken": ".auth_token",
    "AuthTokenBrand": ".auth_token_brand",
    "Batch": ".batch",
    "BatchPage": ".batch_page",
    "BatchRequest": ".batch_request",
    "BatchStatus": ".batch_status",
    "BillingPlanUsage": ".billing_plan_usage",
    "Call": ".call",
    "CallBroadcast": ".call_broadcast",
    "CallBroadcastAnsweringMachineConfig": ".call_broadcast_answering_machine_config",
    "CallBroadcastPage": ".call_broadcast_page",
    "CallBroadcastSounds": ".call_broadcast_sounds",
    "CallBroadcastSoundsDncSoundTextVoice": ".call_broadcast_sounds_dnc_sound_text_voice",
    "CallBroadcastSoundsLiveSoundTextVoice": ".call_broadcast_sounds_live_sound_text_voice",
    "CallBroadcastSoundsMachineSoundTextVoice": ".call_broadcast_sounds_machine_sound_text_voice",
    "CallBroadcastSoundsTransferSoundTextVoice": ".call_broadcast_sounds_transfer_sound_text_voice",
    "CallBroadcastStats": ".call_broadcast_stats",
    "CallBroadcastStatus": ".call_broadcast_status",
    "CallFinalCallResult": ".call_final_call_result",
    "CallList": ".call_list",
    "CallPage": ".call_page",
    "CallRecipient": ".call_recipient",
    "CallRecipientVoice": ".call_recipient_voice",
    "CallRecord": ".call_record",
    "CallRecordResult": ".call_record_result",
    "CallRecording": ".call_recording",
    "CallRecordingList": ".call_recording_list",
    "CallRecordingState": ".call_recording_state",
    "CallState": ".call_state",
    "CallTrackingConfig": ".call_tracking_config",
    "CallerId": ".caller_id",
    "CallerIdList": ".caller_id_list",
    "CampaignSound": ".campaign_sound",
    "CampaignSoundPage": ".campaign_sound_page",
    "CampaignSoundStatus": ".campaign_sound_status",
    "Contact": ".contact",
    "ContactHistory": ".contact_history",
    "ContactList": ".contact_list",
    "ContactListPage": ".contact_list_page",
    "ContactListStatus": ".contact_list_status",
    "ContactPage": ".contact_page",
    "CreditUsage": ".credit_usage",
    "DateTimeZone": ".date_time_zone",
    "DeliveryReport": ".delivery_report",
    "DeliveryReportDeliveryCategory": ".delivery_report_delivery_category",
    "DeliveryReportDeliveryState": ".delivery_report_delivery_state",
    "DncListDto": ".dnc_list_dto",
    "DoNotContact": ".do_not_contact",
    "DoNotContactPage": ".do_not_contact_page",
    "Duration": ".duration",
    "ErrorResponse": ".error_response",
    "GoogleAnalytics": ".google_analytics",
    "InputStream": ".input_stream",
    "ItemList": ".item_list",
    "ItemListItemsItem": ".item_list_items_item",
    "ItemListUniversalDoNotContact": ".item_list_universal_do_not_contact",
    "ItemListWebhookResource": ".item_list_webhook_resource",
    "IvrInboundConfig": ".ivr_inbound_config",
    "Keyword": ".keyword",
    "KeywordConfig": ".keyword_config",
    "KeywordLease": ".keyword_lease",
    "KeywordLeasePage": ".keyword_lease_page",
    "KeywordLeaseStatus": ".keyword_lease_status",
    "KeywordLeaseType": ".keyword_lease_type",
    "KeywordList": ".keyword_list",
    "LocalDate": ".local_date",
    "LocalTime": ".local_time",
    "LocalTimeRestriction": ".local_time_restriction",
    "LocalTimeZoneRestriction": ".local_time_zone_restriction",
    "Locale": ".locale",
    "ManagedAccountDto": ".managed_account_dto",
    "ManagedAccountDtoState": ".managed_account_dto_state",
    "ManagedAccountsPage": ".managed_accounts_page",
    "Media": ".media",
    "MediaPage": ".media_page",
    "MessageTemplateCategory": ".message_template_category",
    "MessageTemplateCategoryPage": ".message_template_category_page",
    "Note": ".note",
    "Number": ".number",
    "NumberConfig": ".number_config",
    "NumberConfigConfigType": ".number_config_config_type",
    "NumberConfigPage": ".number_config_page",
    "NumberLease": ".number_lease",
    "NumberLeaseCallFeatureStatus": ".number_lease_call_feature_status",
    "NumberLeasePage": ".number_lease_page",
    "NumberLeaseStatus": ".number_lease_status",
    "NumberLeaseTextFeatureStatus": ".number_lease_text_feature_status",
    "NumberLeaseType": ".number_lease_type",
    "NumberList": ".number_list",
    "NumberOrder": ".number_order",
    "NumberOrderItem": ".number_order_item",
    "NumberOrderStatus": ".number_order_status",
    "OAuthSession": ".o_auth_session",
    "OAuthSessionBrand": ".o_auth_session_brand",
    "OAuthSessionGrantType": ".o_auth_session_grant_type",
    "Page": ".page",
    "PageDeliveryReport": ".page_delivery_report",
    "PageItemsItem": ".page_items_item",
    "PageKeywordLease": ".page_keyword_lease",
    "PageNumberOrder": ".page_number_order",
    "PageText": ".page_text",
    "PageWebhook": ".page_webhook",
    "QuestionResponse": ".question_response",
    "Recipient": ".recipient",
    "Region": ".region",
    "RegionPage": ".region_page",
    "ResourceId": ".resource_id",
    "ResourceIdList": ".resource_id_list",
    "RetryConfig": ".retry_config",
    "Schedule": ".schedule",
    "StreamingOutput": ".streaming_output",
    "StringList": ".string_list",
    "TemporalUnit": ".temporal_unit",
    "Text": ".text",
    "TextAutoReply": ".text_auto_reply",
    "TextAutoReplyPage": ".text_auto_reply_page",
    "TextBroadcast": ".text_broadcast",
    "TextBroadcastBigMessageStrategy": ".text_broadcast_big_message_strategy",
    "TextBroadcastCreateResponse": ".text_broadcast_create_response",
    "TextBroadcastPage": ".text_broadcast_page",
    "TextBroadcastStatsDto": ".text_broadcast_stats_dto",
    "TextBroadcastStatus": ".text_broadcast_status",
    "TextFinalTextResult": ".text_final_text_result",
    "TextInboundConfig": ".text_inbound_config",
    "TextList": ".text_list",
    "TextPage": ".text_page",
    "TextRecipient": ".text_recipient",
    "TextRecord": ".text_record",
    "TextRecordTextResult": ".text_record_text_result",
    "TextState": ".text_state",
    "TimeZone": ".time_zone",
    "UniversalDoNotContact": ".universal_do_not_contact",
    "User": ".user",
    "UserBrand": ".user_brand",
    "UserController": ".user_controller",
    "UserMusicOnHold": ".user_music_on_hold",
    "UserUserState": ".user_user_state",
    "Webhook": ".webhook",
    "WebhookPage": ".webhook_page",
    "WebhookResource": ".webhook_resource",
    "WeeklySchedule": ".weekly_schedule",
    "ZoneId": ".zone_id",
    "ZoneOffset": ".zone_offset",
    "ZoneOffsetTransition": ".zone_offset_transition",
    "ZoneOffsetTransitionRule": ".zone_offset_transition_rule",
    "ZoneOffsetTransitionRuleDayOfWeek": ".zone_offset_transition_rule_day_of_week",
    "ZoneOffsetTransitionRuleMonth": ".zone_offset_transition_rule_month",
    "ZoneOffsetTransitionRuleTimeDefinition": ".zone_offset_transition_rule_time_definition",
    "ZoneRules": ".zone_rules",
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
    "A2PUpgradeLeaseDto",
    "A2PUpgradeLeaseDtoType",
    "A2PUpgradeLeasePage",
    "Account",
    "AccountBrand",
    "AccountCountry",
    "AccountCountryOrDefault",
    "AccountEntityType",
    "AccountIndustry",
    "AccountReceiverPeriodTimeUnit",
    "AccountStatus",
    "AccountTrustLevel",
    "ApiCredential",
    "ApiCredentialPage",
    "ApiExceptionHandler",
    "ApiValidator",
    "AuthController",
    "AuthControllerAuthBrand",
    "AuthToken",
    "AuthTokenBrand",
    "Batch",
    "BatchPage",
    "BatchRequest",
    "BatchStatus",
    "BillingPlanUsage",
    "Call",
    "CallBroadcast",
    "CallBroadcastAnsweringMachineConfig",
    "CallBroadcastPage",
    "CallBroadcastSounds",
    "CallBroadcastSoundsDncSoundTextVoice",
    "CallBroadcastSoundsLiveSoundTextVoice",
    "CallBroadcastSoundsMachineSoundTextVoice",
    "CallBroadcastSoundsTransferSoundTextVoice",
    "CallBroadcastStats",
    "CallBroadcastStatus",
    "CallFinalCallResult",
    "CallList",
    "CallPage",
    "CallRecipient",
    "CallRecipientVoice",
    "CallRecord",
    "CallRecordResult",
    "CallRecording",
    "CallRecordingList",
    "CallRecordingState",
    "CallState",
    "CallTrackingConfig",
    "CallerId",
    "CallerIdList",
    "CampaignSound",
    "CampaignSoundPage",
    "CampaignSoundStatus",
    "Contact",
    "ContactHistory",
    "ContactList",
    "ContactListPage",
    "ContactListStatus",
    "ContactPage",
    "CreditUsage",
    "DateTimeZone",
    "DeliveryReport",
    "DeliveryReportDeliveryCategory",
    "DeliveryReportDeliveryState",
    "DncListDto",
    "DoNotContact",
    "DoNotContactPage",
    "Duration",
    "ErrorResponse",
    "GoogleAnalytics",
    "InputStream",
    "ItemList",
    "ItemListItemsItem",
    "ItemListUniversalDoNotContact",
    "ItemListWebhookResource",
    "IvrInboundConfig",
    "Keyword",
    "KeywordConfig",
    "KeywordLease",
    "KeywordLeasePage",
    "KeywordLeaseStatus",
    "KeywordLeaseType",
    "KeywordList",
    "LocalDate",
    "LocalTime",
    "LocalTimeRestriction",
    "LocalTimeZoneRestriction",
    "Locale",
    "ManagedAccountDto",
    "ManagedAccountDtoState",
    "ManagedAccountsPage",
    "Media",
    "MediaPage",
    "MessageTemplateCategory",
    "MessageTemplateCategoryPage",
    "Note",
    "Number",
    "NumberConfig",
    "NumberConfigConfigType",
    "NumberConfigPage",
    "NumberLease",
    "NumberLeaseCallFeatureStatus",
    "NumberLeasePage",
    "NumberLeaseStatus",
    "NumberLeaseTextFeatureStatus",
    "NumberLeaseType",
    "NumberList",
    "NumberOrder",
    "NumberOrderItem",
    "NumberOrderStatus",
    "OAuthSession",
    "OAuthSessionBrand",
    "OAuthSessionGrantType",
    "Page",
    "PageDeliveryReport",
    "PageItemsItem",
    "PageKeywordLease",
    "PageNumberOrder",
    "PageText",
    "PageWebhook",
    "QuestionResponse",
    "Recipient",
    "Region",
    "RegionPage",
    "ResourceId",
    "ResourceIdList",
    "RetryConfig",
    "Schedule",
    "StreamingOutput",
    "StringList",
    "TemporalUnit",
    "Text",
    "TextAutoReply",
    "TextAutoReplyPage",
    "TextBroadcast",
    "TextBroadcastBigMessageStrategy",
    "TextBroadcastCreateResponse",
    "TextBroadcastPage",
    "TextBroadcastStatsDto",
    "TextBroadcastStatus",
    "TextFinalTextResult",
    "TextInboundConfig",
    "TextList",
    "TextPage",
    "TextRecipient",
    "TextRecord",
    "TextRecordTextResult",
    "TextState",
    "TimeZone",
    "UniversalDoNotContact",
    "User",
    "UserBrand",
    "UserController",
    "UserMusicOnHold",
    "UserUserState",
    "Webhook",
    "WebhookPage",
    "WebhookResource",
    "WeeklySchedule",
    "ZoneId",
    "ZoneOffset",
    "ZoneOffsetTransition",
    "ZoneOffsetTransitionRule",
    "ZoneOffsetTransitionRuleDayOfWeek",
    "ZoneOffsetTransitionRuleMonth",
    "ZoneOffsetTransitionRuleTimeDefinition",
    "ZoneRules",
]
