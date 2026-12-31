



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .admin_task_embedding_stats import AdminTaskEmbeddingStats
    from .admin_task_embedding_stats_error import AdminTaskEmbeddingStatsError
    from .admin_task_embedding_stats_unauthorized import AdminTaskEmbeddingStatsUnauthorized
    from .ai_gateway_model_row import AiGatewayModelRow
    from .ai_models_error import AiModelsError
    from .ai_models_paginated_response import AiModelsPaginatedResponse
    from .ai_models_paginated_response_pagination import AiModelsPaginatedResponsePagination
    from .ai_whitelist_created_response import AiWhitelistCreatedResponse
    from .ai_whitelist_enabled_update import AiWhitelistEnabledUpdate
    from .ai_whitelist_me_response import AiWhitelistMeResponse
    from .ai_whitelist_message import AiWhitelistMessage
    from .ai_whitelist_success import AiWhitelistSuccess
    from .ai_whitelist_unauthorized import AiWhitelistUnauthorized
    from .app_session_configuration_error import AppSessionConfigurationError
    from .aurora_forecast_error import AuroraForecastError
    from .aurora_forecast_response import AuroraForecastResponse
    from .aurora_forecast_row import AuroraForecastRow
    from .aurora_health_error import AuroraHealthError
    from .aurora_health_forbidden import AuroraHealthForbidden
    from .aurora_health_response import AuroraHealthResponse
    from .aurora_health_unauthorized import AuroraHealthUnauthorized
    from .aurora_ingest_message import AuroraIngestMessage
    from .aurora_ingest_response import AuroraIngestResponse
    from .aurora_metric_row import AuroraMetricRow
    from .aurora_metrics_error import AuroraMetricsError
    from .auth_me_response import AuthMeResponse
    from .auth_me_unauthorized import AuthMeUnauthorized
    from .auth_mfa_assurance_level_error import AuthMfaAssuranceLevelError
    from .auth_mfa_assurance_level_response import AuthMfaAssuranceLevelResponse
    from .auth_mfa_enroll_totp_response import AuthMfaEnrollTotpResponse
    from .auth_mfa_error import AuthMfaError
    from .auth_mfa_factor import AuthMfaFactor
    from .auth_mfa_factors_response import AuthMfaFactorsResponse
    from .auth_mfa_unenroll_response import AuthMfaUnenrollResponse
    from .auth_mfa_unenroll_response_data import AuthMfaUnenrollResponseData
    from .bad_request_error_body import BadRequestErrorBody
    from .browser_state_recovery_forbidden import BrowserStateRecoveryForbidden
    from .calendar_mock_event import CalendarMockEvent
    from .calendar_mock_response import CalendarMockResponse
    from .changelog_delete_response import ChangelogDeleteResponse
    from .changelog_editor_document import ChangelogEditorDocument
    from .changelog_editor_document_type import ChangelogEditorDocumentType
    from .changelog_entry import ChangelogEntry
    from .changelog_entry_category import ChangelogEntryCategory
    from .changelog_entry_content import ChangelogEntryContent
    from .changelog_entry_list_error import ChangelogEntryListError
    from .changelog_entry_list_response import ChangelogEntryListResponse
    from .changelog_entry_list_response_pagination import ChangelogEntryListResponsePagination
    from .changelog_entry_lookup_error import ChangelogEntryLookupError
    from .changelog_input_error import ChangelogInputError
    from .changelog_input_error_errors_item import ChangelogInputErrorErrorsItem
    from .changelog_mutation_error import ChangelogMutationError
    from .cms_workspace import CmsWorkspace
    from .cms_workspace_workspace_members_item import CmsWorkspaceWorkspaceMembersItem
    from .cms_workspaces_error import CmsWorkspacesError
    from .cms_workspaces_response import CmsWorkspacesResponse
    from .cms_workspaces_unauthorized import CmsWorkspacesUnauthorized
    from .conflict_error_body import ConflictErrorBody
    from .contact_data_layer_not_ready import ContactDataLayerNotReady
    from .contact_data_layer_not_ready_code import ContactDataLayerNotReadyCode
    from .contact_data_layer_status import ContactDataLayerStatus
    from .contact_data_layer_status_missing_item import ContactDataLayerStatusMissingItem
    from .contact_same_origin_required import ContactSameOriginRequired
    from .contact_server_error import ContactServerError
    from .contact_unauthorized import ContactUnauthorized
    from .contact_validation_error import ContactValidationError
    from .crawler_uncrawled_url import CrawlerUncrawledUrl
    from .create_support_inquiry_request_product import CreateSupportInquiryRequestProduct
    from .create_support_inquiry_request_type import CreateSupportInquiryRequestType
    from .create_support_inquiry_response import CreateSupportInquiryResponse
    from .cron_configuration_error import CronConfigurationError
    from .cron_configuration_error_error import CronConfigurationErrorError
    from .cron_unauthorized import CronUnauthorized
    from .current_user_calendar_settings import CurrentUserCalendarSettings
    from .current_user_calendar_settings_error import CurrentUserCalendarSettingsError
    from .current_user_calendar_settings_first_day_of_week import CurrentUserCalendarSettingsFirstDayOfWeek
    from .current_user_calendar_settings_patch_request_first_day_of_week import (
        CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek,
    )
    from .current_user_calendar_settings_patch_request_time_format import (
        CurrentUserCalendarSettingsPatchRequestTimeFormat,
    )
    from .current_user_calendar_settings_time_format import CurrentUserCalendarSettingsTimeFormat
    from .current_user_calendar_settings_validation_error import CurrentUserCalendarSettingsValidationError
    from .current_user_calendar_settings_validation_error_details_item import (
        CurrentUserCalendarSettingsValidationErrorDetailsItem,
    )
    from .current_user_default_workspace import CurrentUserDefaultWorkspace
    from .current_user_default_workspace_error import CurrentUserDefaultWorkspaceError
    from .current_user_default_workspace_error_errors_item import CurrentUserDefaultWorkspaceErrorErrorsItem
    from .current_user_default_workspace_patch_response import CurrentUserDefaultWorkspacePatchResponse
    from .current_user_default_workspace_response import CurrentUserDefaultWorkspaceResponse
    from .current_user_full_name_patch_message import CurrentUserFullNamePatchMessage
    from .current_user_full_name_unauthorized import CurrentUserFullNameUnauthorized
    from .current_user_full_name_validation_error import CurrentUserFullNameValidationError
    from .current_user_full_name_validation_error_errors_item import CurrentUserFullNameValidationErrorErrorsItem
    from .current_user_profile import CurrentUserProfile
    from .delete_api_v1infrastructure_email_blacklist_entry_id_response import (
        DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse,
    )
    from .devbox_cache_list_response import DevboxCacheListResponse
    from .devbox_cache_prune_response import DevboxCachePruneResponse
    from .devbox_forbidden import DevboxForbidden
    from .disabled_group_check_email import DisabledGroupCheckEmail
    from .disabled_group_check_email_message import DisabledGroupCheckEmailMessage
    from .discord_cron_invalid_json import DiscordCronInvalidJson
    from .discord_cron_invalid_json_error import DiscordCronInvalidJsonError
    from .discord_cron_request_failed import DiscordCronRequestFailed
    from .discord_cron_request_failed_error import DiscordCronRequestFailedError
    from .education_course_module_list_response import EducationCourseModuleListResponse
    from .education_course_module_list_response_data_item import EducationCourseModuleListResponseDataItem
    from .education_course_module_message import EducationCourseModuleMessage
    from .finance_budget_status_message import FinanceBudgetStatusMessage
    from .finance_budget_status_response import FinanceBudgetStatusResponse
    from .finance_chart_balance_message import FinanceChartBalanceMessage
    from .finance_chart_balance_response import FinanceChartBalanceResponse
    from .finance_debt_summary_message import FinanceDebtSummaryMessage
    from .finance_debt_summary_response import FinanceDebtSummaryResponse
    from .finance_filter_users_message import FinanceFilterUsersMessage
    from .finance_filter_users_response import FinanceFilterUsersResponse
    from .finance_recurring_transactions_message import FinanceRecurringTransactionsMessage
    from .finance_subscription_invoice_context_message import FinanceSubscriptionInvoiceContextMessage
    from .finance_subscription_invoice_context_response import FinanceSubscriptionInvoiceContextResponse
    from .finance_subscription_invoice_context_response_latest_invoices_item import (
        FinanceSubscriptionInvoiceContextResponseLatestInvoicesItem,
    )
    from .finance_upcoming_recurring_transactions_response import FinanceUpcomingRecurringTransactionsResponse
    from .forbidden_error_body import ForbiddenErrorBody
    from .get_api_v1auth_otp_settings_request_client import GetApiV1AuthOtpSettingsRequestClient
    from .get_api_v1auth_otp_settings_request_platform import GetApiV1AuthOtpSettingsRequestPlatform
    from .get_api_v1hive_ai_models_request_enabled import GetApiV1HiveAiModelsRequestEnabled
    from .get_api_v1infrastructure_abuse_events_response import GetApiV1InfrastructureAbuseEventsResponse
    from .get_api_v1infrastructure_abuse_intelligence_response import GetApiV1InfrastructureAbuseIntelligenceResponse
    from .get_api_v1infrastructure_abuse_intelligence_response_summary import (
        GetApiV1InfrastructureAbuseIntelligenceResponseSummary,
    )
    from .get_api_v1infrastructure_ai_models_request_enabled import GetApiV1InfrastructureAiModelsRequestEnabled
    from .get_api_v1infrastructure_ai_models_request_format import GetApiV1InfrastructureAiModelsRequestFormat
    from .get_api_v1infrastructure_ai_models_response import GetApiV1InfrastructureAiModelsResponse
    from .get_api_v1infrastructure_blocked_ips_response import GetApiV1InfrastructureBlockedIpsResponse
    from .get_api_v1infrastructure_post_email_queue_response import GetApiV1InfrastructurePostEmailQueueResponse
    from .get_api_v1inventory_orders_public_token_response import GetApiV1InventoryOrdersPublicTokenResponse
    from .get_api_v1inventory_storefronts_slug_response import GetApiV1InventoryStorefrontsSlugResponse
    from .get_api_v1mobile_version_check_request_platform import GetApiV1MobileVersionCheckRequestPlatform
    from .get_api_v1storage_list_request_sort_by import GetApiV1StorageListRequestSortBy
    from .get_api_v1storage_list_request_sort_order import GetApiV1StorageListRequestSortOrder
    from .get_api_v1workspaces_ws_id_chat_conversations_conversation_id_messages_response import (
        GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse,
    )
    from .get_api_v1workspaces_ws_id_chat_conversations_request_archived import (
        GetApiV1WorkspacesWsIdChatConversationsRequestArchived,
    )
    from .get_api_v1workspaces_ws_id_chat_conversations_request_scope import (
        GetApiV1WorkspacesWsIdChatConversationsRequestScope,
    )
    from .get_api_v1workspaces_ws_id_chat_conversations_response import GetApiV1WorkspacesWsIdChatConversationsResponse
    from .get_api_v1workspaces_ws_id_crawlers_status_response import GetApiV1WorkspacesWsIdCrawlersStatusResponse
    from .get_api_v1workspaces_ws_id_finance_filter_users_request_type import (
        GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType,
    )
    from .get_api_workspaces_ws_id_finance_charts_balance_request_include_confidential import (
        GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential,
    )
    from .get_api_ws_id_crawlers_domains_response import GetApiWsIdCrawlersDomainsResponse
    from .get_api_ws_id_crawlers_list_response import GetApiWsIdCrawlersListResponse
    from .get_api_ws_id_crawlers_uncrawled_response import GetApiWsIdCrawlersUncrawledResponse
    from .get_api_ws_id_crawlers_uncrawled_response_pagination import GetApiWsIdCrawlersUncrawledResponsePagination
    from .get_serwist_path_request_path import GetSerwistPathRequestPath
    from .grouped_score_names_migration_disabled import GroupedScoreNamesMigrationDisabled
    from .grouped_score_names_migration_disabled_error import GroupedScoreNamesMigrationDisabledError
    from .hive_access_error import HiveAccessError
    from .hive_access_required import HiveAccessRequired
    from .hive_access_response import HiveAccessResponse
    from .hive_access_unauthorized import HiveAccessUnauthorized
    from .hive_ai_model import HiveAiModel
    from .hive_ai_models_error import HiveAiModelsError
    from .hive_ai_models_response import HiveAiModelsResponse
    from .holiday_bulk_import_item import HolidayBulkImportItem
    from .holiday_bulk_import_response import HolidayBulkImportResponse
    from .holiday_delete_response import HolidayDeleteResponse
    from .holiday_input_error import HolidayInputError
    from .holiday_mutation_error import HolidayMutationError
    from .holiday_update_bad_request import HolidayUpdateBadRequest
    from .holidays_error import HolidaysError
    from .infrastructure_migration_forbidden import InfrastructureMigrationForbidden
    from .infrastructure_migration_forbidden_error import InfrastructureMigrationForbiddenError
    from .infrastructure_paginated_rows_message import InfrastructurePaginatedRowsMessage
    from .infrastructure_paginated_rows_response import InfrastructurePaginatedRowsResponse
    from .internal_authorization_error import InternalAuthorizationError
    from .internal_authorization_error_error import InternalAuthorizationErrorError
    from .internal_configuration_error import InternalConfigurationError
    from .internal_configuration_error_error import InternalConfigurationErrorError
    from .internal_server_error_body import InternalServerErrorBody
    from .legacy_health import LegacyHealth
    from .legacy_health_status import LegacyHealthStatus
    from .migration_cutover_gates import MigrationCutoverGates
    from .migration_cutover_gates_counts import MigrationCutoverGatesCounts
    from .migration_cutover_gates_gates_item import MigrationCutoverGatesGatesItem
    from .migration_cutover_gates_gates_item_status import MigrationCutoverGatesGatesItemStatus
    from .migration_progress import MigrationProgress
    from .migration_status import MigrationStatus
    from .migration_status_backend import MigrationStatusBackend
    from .migration_status_frontend_targets_item import MigrationStatusFrontendTargetsItem
    from .migration_status_route_ownership import MigrationStatusRouteOwnership
    from .mira_achievement import MiraAchievement
    from .mira_achievement_stats import MiraAchievementStats
    from .mira_achievements_error import MiraAchievementsError
    from .mira_achievements_response import MiraAchievementsResponse
    from .mobile_platform_version_policy import MobilePlatformVersionPolicy
    from .mobile_platform_version_policy_update import MobilePlatformVersionPolicyUpdate
    from .mobile_version_check import MobileVersionCheck
    from .mobile_version_check_error import MobileVersionCheckError
    from .mobile_version_check_platform import MobileVersionCheckPlatform
    from .mobile_version_check_status import MobileVersionCheckStatus
    from .mobile_version_policies import MobileVersionPolicies
    from .mobile_version_policies_message import MobileVersionPoliciesMessage
    from .mobile_version_policies_update_response import MobileVersionPoliciesUpdateResponse
    from .mobile_version_policies_update_response_message import MobileVersionPoliciesUpdateResponseMessage
    from .mobile_version_policies_validation_message import MobileVersionPoliciesValidationMessage
    from .not_found_error_body import NotFoundErrorBody
    from .not_implemented import NotImplemented
    from .not_implemented_message import NotImplementedMessage
    from .notification_unread_count_error import NotificationUnreadCountError
    from .notification_unread_count_response import NotificationUnreadCountResponse
    from .nova_current_team_error import NovaCurrentTeamError
    from .nova_current_team_response import NovaCurrentTeamResponse
    from .nova_unauthorized import NovaUnauthorized
    from .obsolete_infrastructure_migration_disabled import ObsoleteInfrastructureMigrationDisabled
    from .obsolete_infrastructure_migration_disabled_error import ObsoleteInfrastructureMigrationDisabledError
    from .obsolete_workspace_migration_disabled import ObsoleteWorkspaceMigrationDisabled
    from .obsolete_workspace_migration_disabled_error import ObsoleteWorkspaceMigrationDisabledError
    from .onboarding_progress import OnboardingProgress
    from .onboarding_progress_message import OnboardingProgressMessage
    from .otp_settings_response import OtpSettingsResponse
    from .otp_settings_server_error import OtpSettingsServerError
    from .otp_settings_server_error_error import OtpSettingsServerErrorError
    from .otp_settings_validation_error import OtpSettingsValidationError
    from .post_api_v1infrastructure_email_blacklist_request_entry_type import (
        PostApiV1InfrastructureEmailBlacklistRequestEntryType,
    )
    from .post_api_v1infrastructure_languages_request_locale import PostApiV1InfrastructureLanguagesRequestLocale
    from .preference_success import PreferenceSuccess
    from .preference_success_message import PreferenceSuccessMessage
    from .preference_validation_error import PreferenceValidationError
    from .profile_update_response import ProfileUpdateResponse
    from .profile_update_response_message import ProfileUpdateResponseMessage
    from .request_body_length_required_error import RequestBodyLengthRequiredError
    from .request_body_length_required_error_error import RequestBodyLengthRequiredErrorError
    from .request_body_too_large_error import RequestBodyTooLargeError
    from .request_body_too_large_error_error import RequestBodyTooLargeErrorError
    from .retired_legacy_api_route import RetiredLegacyApiRoute
    from .retired_legacy_api_route_error import RetiredLegacyApiRouteError
    from .retired_workspace_encryption_migration_disabled import RetiredWorkspaceEncryptionMigrationDisabled
    from .retired_workspace_encryption_migration_disabled_error import RetiredWorkspaceEncryptionMigrationDisabledError
    from .retired_workspace_export_migration_disabled import RetiredWorkspaceExportMigrationDisabled
    from .retired_workspace_export_migration_disabled_error import RetiredWorkspaceExportMigrationDisabledError
    from .retired_workspace_storage_migration_disabled import RetiredWorkspaceStorageMigrationDisabled
    from .retired_workspace_storage_migration_disabled_error import RetiredWorkspaceStorageMigrationDisabledError
    from .route_manifest_progress import RouteManifestProgress
    from .route_manifest_progress_bucket import RouteManifestProgressBucket
    from .route_manifest_progress_route import RouteManifestProgressRoute
    from .route_manifest_progress_route_method import RouteManifestProgressRouteMethod
    from .route_manifest_progress_route_methods_item import RouteManifestProgressRouteMethodsItem
    from .route_manifest_progress_route_status import RouteManifestProgressRouteStatus
    from .route_manifest_progress_route_target_owner import RouteManifestProgressRouteTargetOwner
    from .route_manifest_summary import RouteManifestSummary
    from .route_manifest_summary_method_counts import RouteManifestSummaryMethodCounts
    from .route_migration_manifest import RouteMigrationManifest
    from .route_migration_manifest_routes_item import RouteMigrationManifestRoutesItem
    from .route_migration_manifest_routes_item_method import RouteMigrationManifestRoutesItemMethod
    from .route_migration_manifest_routes_item_methods_item import RouteMigrationManifestRoutesItemMethodsItem
    from .route_migration_manifest_routes_item_status import RouteMigrationManifestRoutesItemStatus
    from .route_migration_manifest_routes_item_target_owner import RouteMigrationManifestRoutesItemTargetOwner
    from .service_unavailable_error_body import ServiceUnavailableErrorBody
    from .storage_list_error import StorageListError
    from .storage_list_error_code import StorageListErrorCode
    from .storage_list_pagination import StorageListPagination
    from .storage_list_response import StorageListResponse
    from .storage_object import StorageObject
    from .supabase_auth_user import SupabaseAuthUser
    from .support_inquiry_admin_unauthorized import SupportInquiryAdminUnauthorized
    from .support_inquiry_update_error import SupportInquiryUpdateError
    from .support_inquiry_update_validation_error import SupportInquiryUpdateValidationError
    from .support_inquiry_update_validation_error_details_item import SupportInquiryUpdateValidationErrorDetailsItem
    from .task_board_status_definition import TaskBoardStatusDefinition
    from .task_board_status_definition_status import TaskBoardStatusDefinitionStatus
    from .task_board_status_template import TaskBoardStatusTemplate
    from .task_board_status_templates_error import TaskBoardStatusTemplatesError
    from .task_board_status_templates_response import TaskBoardStatusTemplatesResponse
    from .task_board_status_templates_unauthorized import TaskBoardStatusTemplatesUnauthorized
    from .time_tracking_export_error import TimeTrackingExportError
    from .time_tracking_export_pagination import TimeTrackingExportPagination
    from .time_tracking_export_response import TimeTrackingExportResponse
    from .timezone_create_request_utc import TimezoneCreateRequestUtc
    from .timezone_row import TimezoneRow
    from .timezone_write_request_utc import TimezoneWriteRequestUtc
    from .timezones_message import TimezonesMessage
    from .unauthorized_error_body import UnauthorizedErrorBody
    from .update_support_inquiry_response import UpdateSupportInquiryResponse
    from .update_support_inquiry_response_data import UpdateSupportInquiryResponseData
    from .user_field_type import UserFieldType
    from .user_field_type_id import UserFieldTypeId
    from .user_field_types import UserFieldTypes
    from .user_identities_message import UserIdentitiesMessage
    from .user_identities_response import UserIdentitiesResponse
    from .user_identities_unauthorized import UserIdentitiesUnauthorized
    from .user_profile_patch_message import UserProfilePatchMessage
    from .user_profile_patch_response import UserProfilePatchResponse
    from .user_profile_patch_validation_error import UserProfilePatchValidationError
    from .user_status_changes_message import UserStatusChangesMessage
    from .user_status_changes_response import UserStatusChangesResponse
    from .vietnamese_holiday import VietnameseHoliday
    from .workspace_ai_credits_error import WorkspaceAiCreditsError
    from .workspace_ai_credits_included import WorkspaceAiCreditsIncluded
    from .workspace_ai_credits_payg import WorkspaceAiCreditsPayg
    from .workspace_ai_credits_response import WorkspaceAiCreditsResponse
    from .workspace_ai_credits_response_balance_scope import WorkspaceAiCreditsResponseBalanceScope
    from .workspace_billing_credit_pack import WorkspaceBillingCreditPack
    from .workspace_billing_error import WorkspaceBillingError
    from .workspace_billing_json_value import WorkspaceBillingJsonValue
    from .workspace_billing_order import WorkspaceBillingOrder
    from .workspace_billing_product import WorkspaceBillingProduct
    from .workspace_billing_response import WorkspaceBillingResponse
    from .workspace_billing_seat_status import WorkspaceBillingSeatStatus
    from .workspace_billing_subscription import WorkspaceBillingSubscription
    from .workspace_education_access_response import WorkspaceEducationAccessResponse
    from .workspace_habits_access_message import WorkspaceHabitsAccessMessage
    from .workspace_habits_access_response import WorkspaceHabitsAccessResponse
    from .workspace_limit_error import WorkspaceLimitError
    from .workspace_limit_response import WorkspaceLimitResponse
    from .workspace_limit_unauthorized import WorkspaceLimitUnauthorized
    from .workspace_mention_emails_response import WorkspaceMentionEmailsResponse
    from .workspace_mention_error import WorkspaceMentionError
    from .workspace_mobile_module_flags_error import WorkspaceMobileModuleFlagsError
    from .workspace_mobile_module_flags_response import WorkspaceMobileModuleFlagsResponse
    from .workspace_permission_check_error import WorkspacePermissionCheckError
    from .workspace_permission_check_response import WorkspacePermissionCheckResponse
    from .workspace_post_permissions_response import WorkspacePostPermissionsResponse
    from .workspace_settings_permissions_response import WorkspaceSettingsPermissionsResponse
    from .workspace_user_row import WorkspaceUserRow
    from .workspace_user_status_change_row import WorkspaceUserStatusChangeRow
    from .workspace_users_message import WorkspaceUsersMessage
    from .workspace_users_response import WorkspaceUsersResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AdminTaskEmbeddingStats": ".admin_task_embedding_stats",
    "AdminTaskEmbeddingStatsError": ".admin_task_embedding_stats_error",
    "AdminTaskEmbeddingStatsUnauthorized": ".admin_task_embedding_stats_unauthorized",
    "AiGatewayModelRow": ".ai_gateway_model_row",
    "AiModelsError": ".ai_models_error",
    "AiModelsPaginatedResponse": ".ai_models_paginated_response",
    "AiModelsPaginatedResponsePagination": ".ai_models_paginated_response_pagination",
    "AiWhitelistCreatedResponse": ".ai_whitelist_created_response",
    "AiWhitelistEnabledUpdate": ".ai_whitelist_enabled_update",
    "AiWhitelistMeResponse": ".ai_whitelist_me_response",
    "AiWhitelistMessage": ".ai_whitelist_message",
    "AiWhitelistSuccess": ".ai_whitelist_success",
    "AiWhitelistUnauthorized": ".ai_whitelist_unauthorized",
    "AppSessionConfigurationError": ".app_session_configuration_error",
    "AuroraForecastError": ".aurora_forecast_error",
    "AuroraForecastResponse": ".aurora_forecast_response",
    "AuroraForecastRow": ".aurora_forecast_row",
    "AuroraHealthError": ".aurora_health_error",
    "AuroraHealthForbidden": ".aurora_health_forbidden",
    "AuroraHealthResponse": ".aurora_health_response",
    "AuroraHealthUnauthorized": ".aurora_health_unauthorized",
    "AuroraIngestMessage": ".aurora_ingest_message",
    "AuroraIngestResponse": ".aurora_ingest_response",
    "AuroraMetricRow": ".aurora_metric_row",
    "AuroraMetricsError": ".aurora_metrics_error",
    "AuthMeResponse": ".auth_me_response",
    "AuthMeUnauthorized": ".auth_me_unauthorized",
    "AuthMfaAssuranceLevelError": ".auth_mfa_assurance_level_error",
    "AuthMfaAssuranceLevelResponse": ".auth_mfa_assurance_level_response",
    "AuthMfaEnrollTotpResponse": ".auth_mfa_enroll_totp_response",
    "AuthMfaError": ".auth_mfa_error",
    "AuthMfaFactor": ".auth_mfa_factor",
    "AuthMfaFactorsResponse": ".auth_mfa_factors_response",
    "AuthMfaUnenrollResponse": ".auth_mfa_unenroll_response",
    "AuthMfaUnenrollResponseData": ".auth_mfa_unenroll_response_data",
    "BadRequestErrorBody": ".bad_request_error_body",
    "BrowserStateRecoveryForbidden": ".browser_state_recovery_forbidden",
    "CalendarMockEvent": ".calendar_mock_event",
    "CalendarMockResponse": ".calendar_mock_response",
    "ChangelogDeleteResponse": ".changelog_delete_response",
    "ChangelogEditorDocument": ".changelog_editor_document",
    "ChangelogEditorDocumentType": ".changelog_editor_document_type",
    "ChangelogEntry": ".changelog_entry",
    "ChangelogEntryCategory": ".changelog_entry_category",
    "ChangelogEntryContent": ".changelog_entry_content",
    "ChangelogEntryListError": ".changelog_entry_list_error",
    "ChangelogEntryListResponse": ".changelog_entry_list_response",
    "ChangelogEntryListResponsePagination": ".changelog_entry_list_response_pagination",
    "ChangelogEntryLookupError": ".changelog_entry_lookup_error",
    "ChangelogInputError": ".changelog_input_error",
    "ChangelogInputErrorErrorsItem": ".changelog_input_error_errors_item",
    "ChangelogMutationError": ".changelog_mutation_error",
    "CmsWorkspace": ".cms_workspace",
    "CmsWorkspaceWorkspaceMembersItem": ".cms_workspace_workspace_members_item",
    "CmsWorkspacesError": ".cms_workspaces_error",
    "CmsWorkspacesResponse": ".cms_workspaces_response",
    "CmsWorkspacesUnauthorized": ".cms_workspaces_unauthorized",
    "ConflictErrorBody": ".conflict_error_body",
    "ContactDataLayerNotReady": ".contact_data_layer_not_ready",
    "ContactDataLayerNotReadyCode": ".contact_data_layer_not_ready_code",
    "ContactDataLayerStatus": ".contact_data_layer_status",
    "ContactDataLayerStatusMissingItem": ".contact_data_layer_status_missing_item",
    "ContactSameOriginRequired": ".contact_same_origin_required",
    "ContactServerError": ".contact_server_error",
    "ContactUnauthorized": ".contact_unauthorized",
    "ContactValidationError": ".contact_validation_error",
    "CrawlerUncrawledUrl": ".crawler_uncrawled_url",
    "CreateSupportInquiryRequestProduct": ".create_support_inquiry_request_product",
    "CreateSupportInquiryRequestType": ".create_support_inquiry_request_type",
    "CreateSupportInquiryResponse": ".create_support_inquiry_response",
    "CronConfigurationError": ".cron_configuration_error",
    "CronConfigurationErrorError": ".cron_configuration_error_error",
    "CronUnauthorized": ".cron_unauthorized",
    "CurrentUserCalendarSettings": ".current_user_calendar_settings",
    "CurrentUserCalendarSettingsError": ".current_user_calendar_settings_error",
    "CurrentUserCalendarSettingsFirstDayOfWeek": ".current_user_calendar_settings_first_day_of_week",
    "CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek": ".current_user_calendar_settings_patch_request_first_day_of_week",
    "CurrentUserCalendarSettingsPatchRequestTimeFormat": ".current_user_calendar_settings_patch_request_time_format",
    "CurrentUserCalendarSettingsTimeFormat": ".current_user_calendar_settings_time_format",
    "CurrentUserCalendarSettingsValidationError": ".current_user_calendar_settings_validation_error",
    "CurrentUserCalendarSettingsValidationErrorDetailsItem": ".current_user_calendar_settings_validation_error_details_item",
    "CurrentUserDefaultWorkspace": ".current_user_default_workspace",
    "CurrentUserDefaultWorkspaceError": ".current_user_default_workspace_error",
    "CurrentUserDefaultWorkspaceErrorErrorsItem": ".current_user_default_workspace_error_errors_item",
    "CurrentUserDefaultWorkspacePatchResponse": ".current_user_default_workspace_patch_response",
    "CurrentUserDefaultWorkspaceResponse": ".current_user_default_workspace_response",
    "CurrentUserFullNamePatchMessage": ".current_user_full_name_patch_message",
    "CurrentUserFullNameUnauthorized": ".current_user_full_name_unauthorized",
    "CurrentUserFullNameValidationError": ".current_user_full_name_validation_error",
    "CurrentUserFullNameValidationErrorErrorsItem": ".current_user_full_name_validation_error_errors_item",
    "CurrentUserProfile": ".current_user_profile",
    "DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse": ".delete_api_v1infrastructure_email_blacklist_entry_id_response",
    "DevboxCacheListResponse": ".devbox_cache_list_response",
    "DevboxCachePruneResponse": ".devbox_cache_prune_response",
    "DevboxForbidden": ".devbox_forbidden",
    "DisabledGroupCheckEmail": ".disabled_group_check_email",
    "DisabledGroupCheckEmailMessage": ".disabled_group_check_email_message",
    "DiscordCronInvalidJson": ".discord_cron_invalid_json",
    "DiscordCronInvalidJsonError": ".discord_cron_invalid_json_error",
    "DiscordCronRequestFailed": ".discord_cron_request_failed",
    "DiscordCronRequestFailedError": ".discord_cron_request_failed_error",
    "EducationCourseModuleListResponse": ".education_course_module_list_response",
    "EducationCourseModuleListResponseDataItem": ".education_course_module_list_response_data_item",
    "EducationCourseModuleMessage": ".education_course_module_message",
    "FinanceBudgetStatusMessage": ".finance_budget_status_message",
    "FinanceBudgetStatusResponse": ".finance_budget_status_response",
    "FinanceChartBalanceMessage": ".finance_chart_balance_message",
    "FinanceChartBalanceResponse": ".finance_chart_balance_response",
    "FinanceDebtSummaryMessage": ".finance_debt_summary_message",
    "FinanceDebtSummaryResponse": ".finance_debt_summary_response",
    "FinanceFilterUsersMessage": ".finance_filter_users_message",
    "FinanceFilterUsersResponse": ".finance_filter_users_response",
    "FinanceRecurringTransactionsMessage": ".finance_recurring_transactions_message",
    "FinanceSubscriptionInvoiceContextMessage": ".finance_subscription_invoice_context_message",
    "FinanceSubscriptionInvoiceContextResponse": ".finance_subscription_invoice_context_response",
    "FinanceSubscriptionInvoiceContextResponseLatestInvoicesItem": ".finance_subscription_invoice_context_response_latest_invoices_item",
    "FinanceUpcomingRecurringTransactionsResponse": ".finance_upcoming_recurring_transactions_response",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "GetApiV1AuthOtpSettingsRequestClient": ".get_api_v1auth_otp_settings_request_client",
    "GetApiV1AuthOtpSettingsRequestPlatform": ".get_api_v1auth_otp_settings_request_platform",
    "GetApiV1HiveAiModelsRequestEnabled": ".get_api_v1hive_ai_models_request_enabled",
    "GetApiV1InfrastructureAbuseEventsResponse": ".get_api_v1infrastructure_abuse_events_response",
    "GetApiV1InfrastructureAbuseIntelligenceResponse": ".get_api_v1infrastructure_abuse_intelligence_response",
    "GetApiV1InfrastructureAbuseIntelligenceResponseSummary": ".get_api_v1infrastructure_abuse_intelligence_response_summary",
    "GetApiV1InfrastructureAiModelsRequestEnabled": ".get_api_v1infrastructure_ai_models_request_enabled",
    "GetApiV1InfrastructureAiModelsRequestFormat": ".get_api_v1infrastructure_ai_models_request_format",
    "GetApiV1InfrastructureAiModelsResponse": ".get_api_v1infrastructure_ai_models_response",
    "GetApiV1InfrastructureBlockedIpsResponse": ".get_api_v1infrastructure_blocked_ips_response",
    "GetApiV1InfrastructurePostEmailQueueResponse": ".get_api_v1infrastructure_post_email_queue_response",
    "GetApiV1InventoryOrdersPublicTokenResponse": ".get_api_v1inventory_orders_public_token_response",
    "GetApiV1InventoryStorefrontsSlugResponse": ".get_api_v1inventory_storefronts_slug_response",
    "GetApiV1MobileVersionCheckRequestPlatform": ".get_api_v1mobile_version_check_request_platform",
    "GetApiV1StorageListRequestSortBy": ".get_api_v1storage_list_request_sort_by",
    "GetApiV1StorageListRequestSortOrder": ".get_api_v1storage_list_request_sort_order",
    "GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse": ".get_api_v1workspaces_ws_id_chat_conversations_conversation_id_messages_response",
    "GetApiV1WorkspacesWsIdChatConversationsRequestArchived": ".get_api_v1workspaces_ws_id_chat_conversations_request_archived",
    "GetApiV1WorkspacesWsIdChatConversationsRequestScope": ".get_api_v1workspaces_ws_id_chat_conversations_request_scope",
    "GetApiV1WorkspacesWsIdChatConversationsResponse": ".get_api_v1workspaces_ws_id_chat_conversations_response",
    "GetApiV1WorkspacesWsIdCrawlersStatusResponse": ".get_api_v1workspaces_ws_id_crawlers_status_response",
    "GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType": ".get_api_v1workspaces_ws_id_finance_filter_users_request_type",
    "GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential": ".get_api_workspaces_ws_id_finance_charts_balance_request_include_confidential",
    "GetApiWsIdCrawlersDomainsResponse": ".get_api_ws_id_crawlers_domains_response",
    "GetApiWsIdCrawlersListResponse": ".get_api_ws_id_crawlers_list_response",
    "GetApiWsIdCrawlersUncrawledResponse": ".get_api_ws_id_crawlers_uncrawled_response",
    "GetApiWsIdCrawlersUncrawledResponsePagination": ".get_api_ws_id_crawlers_uncrawled_response_pagination",
    "GetSerwistPathRequestPath": ".get_serwist_path_request_path",
    "GroupedScoreNamesMigrationDisabled": ".grouped_score_names_migration_disabled",
    "GroupedScoreNamesMigrationDisabledError": ".grouped_score_names_migration_disabled_error",
    "HiveAccessError": ".hive_access_error",
    "HiveAccessRequired": ".hive_access_required",
    "HiveAccessResponse": ".hive_access_response",
    "HiveAccessUnauthorized": ".hive_access_unauthorized",
    "HiveAiModel": ".hive_ai_model",
    "HiveAiModelsError": ".hive_ai_models_error",
    "HiveAiModelsResponse": ".hive_ai_models_response",
    "HolidayBulkImportItem": ".holiday_bulk_import_item",
    "HolidayBulkImportResponse": ".holiday_bulk_import_response",
    "HolidayDeleteResponse": ".holiday_delete_response",
    "HolidayInputError": ".holiday_input_error",
    "HolidayMutationError": ".holiday_mutation_error",
    "HolidayUpdateBadRequest": ".holiday_update_bad_request",
    "HolidaysError": ".holidays_error",
    "InfrastructureMigrationForbidden": ".infrastructure_migration_forbidden",
    "InfrastructureMigrationForbiddenError": ".infrastructure_migration_forbidden_error",
    "InfrastructurePaginatedRowsMessage": ".infrastructure_paginated_rows_message",
    "InfrastructurePaginatedRowsResponse": ".infrastructure_paginated_rows_response",
    "InternalAuthorizationError": ".internal_authorization_error",
    "InternalAuthorizationErrorError": ".internal_authorization_error_error",
    "InternalConfigurationError": ".internal_configuration_error",
    "InternalConfigurationErrorError": ".internal_configuration_error_error",
    "InternalServerErrorBody": ".internal_server_error_body",
    "LegacyHealth": ".legacy_health",
    "LegacyHealthStatus": ".legacy_health_status",
    "MigrationCutoverGates": ".migration_cutover_gates",
    "MigrationCutoverGatesCounts": ".migration_cutover_gates_counts",
    "MigrationCutoverGatesGatesItem": ".migration_cutover_gates_gates_item",
    "MigrationCutoverGatesGatesItemStatus": ".migration_cutover_gates_gates_item_status",
    "MigrationProgress": ".migration_progress",
    "MigrationStatus": ".migration_status",
    "MigrationStatusBackend": ".migration_status_backend",
    "MigrationStatusFrontendTargetsItem": ".migration_status_frontend_targets_item",
    "MigrationStatusRouteOwnership": ".migration_status_route_ownership",
    "MiraAchievement": ".mira_achievement",
    "MiraAchievementStats": ".mira_achievement_stats",
    "MiraAchievementsError": ".mira_achievements_error",
    "MiraAchievementsResponse": ".mira_achievements_response",
    "MobilePlatformVersionPolicy": ".mobile_platform_version_policy",
    "MobilePlatformVersionPolicyUpdate": ".mobile_platform_version_policy_update",
    "MobileVersionCheck": ".mobile_version_check",
    "MobileVersionCheckError": ".mobile_version_check_error",
    "MobileVersionCheckPlatform": ".mobile_version_check_platform",
    "MobileVersionCheckStatus": ".mobile_version_check_status",
    "MobileVersionPolicies": ".mobile_version_policies",
    "MobileVersionPoliciesMessage": ".mobile_version_policies_message",
    "MobileVersionPoliciesUpdateResponse": ".mobile_version_policies_update_response",
    "MobileVersionPoliciesUpdateResponseMessage": ".mobile_version_policies_update_response_message",
    "MobileVersionPoliciesValidationMessage": ".mobile_version_policies_validation_message",
    "NotFoundErrorBody": ".not_found_error_body",
    "NotImplemented": ".not_implemented",
    "NotImplementedMessage": ".not_implemented_message",
    "NotificationUnreadCountError": ".notification_unread_count_error",
    "NotificationUnreadCountResponse": ".notification_unread_count_response",
    "NovaCurrentTeamError": ".nova_current_team_error",
    "NovaCurrentTeamResponse": ".nova_current_team_response",
    "NovaUnauthorized": ".nova_unauthorized",
    "ObsoleteInfrastructureMigrationDisabled": ".obsolete_infrastructure_migration_disabled",
    "ObsoleteInfrastructureMigrationDisabledError": ".obsolete_infrastructure_migration_disabled_error",
    "ObsoleteWorkspaceMigrationDisabled": ".obsolete_workspace_migration_disabled",
    "ObsoleteWorkspaceMigrationDisabledError": ".obsolete_workspace_migration_disabled_error",
    "OnboardingProgress": ".onboarding_progress",
    "OnboardingProgressMessage": ".onboarding_progress_message",
    "OtpSettingsResponse": ".otp_settings_response",
    "OtpSettingsServerError": ".otp_settings_server_error",
    "OtpSettingsServerErrorError": ".otp_settings_server_error_error",
    "OtpSettingsValidationError": ".otp_settings_validation_error",
    "PostApiV1InfrastructureEmailBlacklistRequestEntryType": ".post_api_v1infrastructure_email_blacklist_request_entry_type",
    "PostApiV1InfrastructureLanguagesRequestLocale": ".post_api_v1infrastructure_languages_request_locale",
    "PreferenceSuccess": ".preference_success",
    "PreferenceSuccessMessage": ".preference_success_message",
    "PreferenceValidationError": ".preference_validation_error",
    "ProfileUpdateResponse": ".profile_update_response",
    "ProfileUpdateResponseMessage": ".profile_update_response_message",
    "RequestBodyLengthRequiredError": ".request_body_length_required_error",
    "RequestBodyLengthRequiredErrorError": ".request_body_length_required_error_error",
    "RequestBodyTooLargeError": ".request_body_too_large_error",
    "RequestBodyTooLargeErrorError": ".request_body_too_large_error_error",
    "RetiredLegacyApiRoute": ".retired_legacy_api_route",
    "RetiredLegacyApiRouteError": ".retired_legacy_api_route_error",
    "RetiredWorkspaceEncryptionMigrationDisabled": ".retired_workspace_encryption_migration_disabled",
    "RetiredWorkspaceEncryptionMigrationDisabledError": ".retired_workspace_encryption_migration_disabled_error",
    "RetiredWorkspaceExportMigrationDisabled": ".retired_workspace_export_migration_disabled",
    "RetiredWorkspaceExportMigrationDisabledError": ".retired_workspace_export_migration_disabled_error",
    "RetiredWorkspaceStorageMigrationDisabled": ".retired_workspace_storage_migration_disabled",
    "RetiredWorkspaceStorageMigrationDisabledError": ".retired_workspace_storage_migration_disabled_error",
    "RouteManifestProgress": ".route_manifest_progress",
    "RouteManifestProgressBucket": ".route_manifest_progress_bucket",
    "RouteManifestProgressRoute": ".route_manifest_progress_route",
    "RouteManifestProgressRouteMethod": ".route_manifest_progress_route_method",
    "RouteManifestProgressRouteMethodsItem": ".route_manifest_progress_route_methods_item",
    "RouteManifestProgressRouteStatus": ".route_manifest_progress_route_status",
    "RouteManifestProgressRouteTargetOwner": ".route_manifest_progress_route_target_owner",
    "RouteManifestSummary": ".route_manifest_summary",
    "RouteManifestSummaryMethodCounts": ".route_manifest_summary_method_counts",
    "RouteMigrationManifest": ".route_migration_manifest",
    "RouteMigrationManifestRoutesItem": ".route_migration_manifest_routes_item",
    "RouteMigrationManifestRoutesItemMethod": ".route_migration_manifest_routes_item_method",
    "RouteMigrationManifestRoutesItemMethodsItem": ".route_migration_manifest_routes_item_methods_item",
    "RouteMigrationManifestRoutesItemStatus": ".route_migration_manifest_routes_item_status",
    "RouteMigrationManifestRoutesItemTargetOwner": ".route_migration_manifest_routes_item_target_owner",
    "ServiceUnavailableErrorBody": ".service_unavailable_error_body",
    "StorageListError": ".storage_list_error",
    "StorageListErrorCode": ".storage_list_error_code",
    "StorageListPagination": ".storage_list_pagination",
    "StorageListResponse": ".storage_list_response",
    "StorageObject": ".storage_object",
    "SupabaseAuthUser": ".supabase_auth_user",
    "SupportInquiryAdminUnauthorized": ".support_inquiry_admin_unauthorized",
    "SupportInquiryUpdateError": ".support_inquiry_update_error",
    "SupportInquiryUpdateValidationError": ".support_inquiry_update_validation_error",
    "SupportInquiryUpdateValidationErrorDetailsItem": ".support_inquiry_update_validation_error_details_item",
    "TaskBoardStatusDefinition": ".task_board_status_definition",
    "TaskBoardStatusDefinitionStatus": ".task_board_status_definition_status",
    "TaskBoardStatusTemplate": ".task_board_status_template",
    "TaskBoardStatusTemplatesError": ".task_board_status_templates_error",
    "TaskBoardStatusTemplatesResponse": ".task_board_status_templates_response",
    "TaskBoardStatusTemplatesUnauthorized": ".task_board_status_templates_unauthorized",
    "TimeTrackingExportError": ".time_tracking_export_error",
    "TimeTrackingExportPagination": ".time_tracking_export_pagination",
    "TimeTrackingExportResponse": ".time_tracking_export_response",
    "TimezoneCreateRequestUtc": ".timezone_create_request_utc",
    "TimezoneRow": ".timezone_row",
    "TimezoneWriteRequestUtc": ".timezone_write_request_utc",
    "TimezonesMessage": ".timezones_message",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
    "UpdateSupportInquiryResponse": ".update_support_inquiry_response",
    "UpdateSupportInquiryResponseData": ".update_support_inquiry_response_data",
    "UserFieldType": ".user_field_type",
    "UserFieldTypeId": ".user_field_type_id",
    "UserFieldTypes": ".user_field_types",
    "UserIdentitiesMessage": ".user_identities_message",
    "UserIdentitiesResponse": ".user_identities_response",
    "UserIdentitiesUnauthorized": ".user_identities_unauthorized",
    "UserProfilePatchMessage": ".user_profile_patch_message",
    "UserProfilePatchResponse": ".user_profile_patch_response",
    "UserProfilePatchValidationError": ".user_profile_patch_validation_error",
    "UserStatusChangesMessage": ".user_status_changes_message",
    "UserStatusChangesResponse": ".user_status_changes_response",
    "VietnameseHoliday": ".vietnamese_holiday",
    "WorkspaceAiCreditsError": ".workspace_ai_credits_error",
    "WorkspaceAiCreditsIncluded": ".workspace_ai_credits_included",
    "WorkspaceAiCreditsPayg": ".workspace_ai_credits_payg",
    "WorkspaceAiCreditsResponse": ".workspace_ai_credits_response",
    "WorkspaceAiCreditsResponseBalanceScope": ".workspace_ai_credits_response_balance_scope",
    "WorkspaceBillingCreditPack": ".workspace_billing_credit_pack",
    "WorkspaceBillingError": ".workspace_billing_error",
    "WorkspaceBillingJsonValue": ".workspace_billing_json_value",
    "WorkspaceBillingOrder": ".workspace_billing_order",
    "WorkspaceBillingProduct": ".workspace_billing_product",
    "WorkspaceBillingResponse": ".workspace_billing_response",
    "WorkspaceBillingSeatStatus": ".workspace_billing_seat_status",
    "WorkspaceBillingSubscription": ".workspace_billing_subscription",
    "WorkspaceEducationAccessResponse": ".workspace_education_access_response",
    "WorkspaceHabitsAccessMessage": ".workspace_habits_access_message",
    "WorkspaceHabitsAccessResponse": ".workspace_habits_access_response",
    "WorkspaceLimitError": ".workspace_limit_error",
    "WorkspaceLimitResponse": ".workspace_limit_response",
    "WorkspaceLimitUnauthorized": ".workspace_limit_unauthorized",
    "WorkspaceMentionEmailsResponse": ".workspace_mention_emails_response",
    "WorkspaceMentionError": ".workspace_mention_error",
    "WorkspaceMobileModuleFlagsError": ".workspace_mobile_module_flags_error",
    "WorkspaceMobileModuleFlagsResponse": ".workspace_mobile_module_flags_response",
    "WorkspacePermissionCheckError": ".workspace_permission_check_error",
    "WorkspacePermissionCheckResponse": ".workspace_permission_check_response",
    "WorkspacePostPermissionsResponse": ".workspace_post_permissions_response",
    "WorkspaceSettingsPermissionsResponse": ".workspace_settings_permissions_response",
    "WorkspaceUserRow": ".workspace_user_row",
    "WorkspaceUserStatusChangeRow": ".workspace_user_status_change_row",
    "WorkspaceUsersMessage": ".workspace_users_message",
    "WorkspaceUsersResponse": ".workspace_users_response",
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
    "AdminTaskEmbeddingStats",
    "AdminTaskEmbeddingStatsError",
    "AdminTaskEmbeddingStatsUnauthorized",
    "AiGatewayModelRow",
    "AiModelsError",
    "AiModelsPaginatedResponse",
    "AiModelsPaginatedResponsePagination",
    "AiWhitelistCreatedResponse",
    "AiWhitelistEnabledUpdate",
    "AiWhitelistMeResponse",
    "AiWhitelistMessage",
    "AiWhitelistSuccess",
    "AiWhitelistUnauthorized",
    "AppSessionConfigurationError",
    "AuroraForecastError",
    "AuroraForecastResponse",
    "AuroraForecastRow",
    "AuroraHealthError",
    "AuroraHealthForbidden",
    "AuroraHealthResponse",
    "AuroraHealthUnauthorized",
    "AuroraIngestMessage",
    "AuroraIngestResponse",
    "AuroraMetricRow",
    "AuroraMetricsError",
    "AuthMeResponse",
    "AuthMeUnauthorized",
    "AuthMfaAssuranceLevelError",
    "AuthMfaAssuranceLevelResponse",
    "AuthMfaEnrollTotpResponse",
    "AuthMfaError",
    "AuthMfaFactor",
    "AuthMfaFactorsResponse",
    "AuthMfaUnenrollResponse",
    "AuthMfaUnenrollResponseData",
    "BadRequestErrorBody",
    "BrowserStateRecoveryForbidden",
    "CalendarMockEvent",
    "CalendarMockResponse",
    "ChangelogDeleteResponse",
    "ChangelogEditorDocument",
    "ChangelogEditorDocumentType",
    "ChangelogEntry",
    "ChangelogEntryCategory",
    "ChangelogEntryContent",
    "ChangelogEntryListError",
    "ChangelogEntryListResponse",
    "ChangelogEntryListResponsePagination",
    "ChangelogEntryLookupError",
    "ChangelogInputError",
    "ChangelogInputErrorErrorsItem",
    "ChangelogMutationError",
    "CmsWorkspace",
    "CmsWorkspaceWorkspaceMembersItem",
    "CmsWorkspacesError",
    "CmsWorkspacesResponse",
    "CmsWorkspacesUnauthorized",
    "ConflictErrorBody",
    "ContactDataLayerNotReady",
    "ContactDataLayerNotReadyCode",
    "ContactDataLayerStatus",
    "ContactDataLayerStatusMissingItem",
    "ContactSameOriginRequired",
    "ContactServerError",
    "ContactUnauthorized",
    "ContactValidationError",
    "CrawlerUncrawledUrl",
    "CreateSupportInquiryRequestProduct",
    "CreateSupportInquiryRequestType",
    "CreateSupportInquiryResponse",
    "CronConfigurationError",
    "CronConfigurationErrorError",
    "CronUnauthorized",
    "CurrentUserCalendarSettings",
    "CurrentUserCalendarSettingsError",
    "CurrentUserCalendarSettingsFirstDayOfWeek",
    "CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek",
    "CurrentUserCalendarSettingsPatchRequestTimeFormat",
    "CurrentUserCalendarSettingsTimeFormat",
    "CurrentUserCalendarSettingsValidationError",
    "CurrentUserCalendarSettingsValidationErrorDetailsItem",
    "CurrentUserDefaultWorkspace",
    "CurrentUserDefaultWorkspaceError",
    "CurrentUserDefaultWorkspaceErrorErrorsItem",
    "CurrentUserDefaultWorkspacePatchResponse",
    "CurrentUserDefaultWorkspaceResponse",
    "CurrentUserFullNamePatchMessage",
    "CurrentUserFullNameUnauthorized",
    "CurrentUserFullNameValidationError",
    "CurrentUserFullNameValidationErrorErrorsItem",
    "CurrentUserProfile",
    "DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse",
    "DevboxCacheListResponse",
    "DevboxCachePruneResponse",
    "DevboxForbidden",
    "DisabledGroupCheckEmail",
    "DisabledGroupCheckEmailMessage",
    "DiscordCronInvalidJson",
    "DiscordCronInvalidJsonError",
    "DiscordCronRequestFailed",
    "DiscordCronRequestFailedError",
    "EducationCourseModuleListResponse",
    "EducationCourseModuleListResponseDataItem",
    "EducationCourseModuleMessage",
    "FinanceBudgetStatusMessage",
    "FinanceBudgetStatusResponse",
    "FinanceChartBalanceMessage",
    "FinanceChartBalanceResponse",
    "FinanceDebtSummaryMessage",
    "FinanceDebtSummaryResponse",
    "FinanceFilterUsersMessage",
    "FinanceFilterUsersResponse",
    "FinanceRecurringTransactionsMessage",
    "FinanceSubscriptionInvoiceContextMessage",
    "FinanceSubscriptionInvoiceContextResponse",
    "FinanceSubscriptionInvoiceContextResponseLatestInvoicesItem",
    "FinanceUpcomingRecurringTransactionsResponse",
    "ForbiddenErrorBody",
    "GetApiV1AuthOtpSettingsRequestClient",
    "GetApiV1AuthOtpSettingsRequestPlatform",
    "GetApiV1HiveAiModelsRequestEnabled",
    "GetApiV1InfrastructureAbuseEventsResponse",
    "GetApiV1InfrastructureAbuseIntelligenceResponse",
    "GetApiV1InfrastructureAbuseIntelligenceResponseSummary",
    "GetApiV1InfrastructureAiModelsRequestEnabled",
    "GetApiV1InfrastructureAiModelsRequestFormat",
    "GetApiV1InfrastructureAiModelsResponse",
    "GetApiV1InfrastructureBlockedIpsResponse",
    "GetApiV1InfrastructurePostEmailQueueResponse",
    "GetApiV1InventoryOrdersPublicTokenResponse",
    "GetApiV1InventoryStorefrontsSlugResponse",
    "GetApiV1MobileVersionCheckRequestPlatform",
    "GetApiV1StorageListRequestSortBy",
    "GetApiV1StorageListRequestSortOrder",
    "GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse",
    "GetApiV1WorkspacesWsIdChatConversationsRequestArchived",
    "GetApiV1WorkspacesWsIdChatConversationsRequestScope",
    "GetApiV1WorkspacesWsIdChatConversationsResponse",
    "GetApiV1WorkspacesWsIdCrawlersStatusResponse",
    "GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType",
    "GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential",
    "GetApiWsIdCrawlersDomainsResponse",
    "GetApiWsIdCrawlersListResponse",
    "GetApiWsIdCrawlersUncrawledResponse",
    "GetApiWsIdCrawlersUncrawledResponsePagination",
    "GetSerwistPathRequestPath",
    "GroupedScoreNamesMigrationDisabled",
    "GroupedScoreNamesMigrationDisabledError",
    "HiveAccessError",
    "HiveAccessRequired",
    "HiveAccessResponse",
    "HiveAccessUnauthorized",
    "HiveAiModel",
    "HiveAiModelsError",
    "HiveAiModelsResponse",
    "HolidayBulkImportItem",
    "HolidayBulkImportResponse",
    "HolidayDeleteResponse",
    "HolidayInputError",
    "HolidayMutationError",
    "HolidayUpdateBadRequest",
    "HolidaysError",
    "InfrastructureMigrationForbidden",
    "InfrastructureMigrationForbiddenError",
    "InfrastructurePaginatedRowsMessage",
    "InfrastructurePaginatedRowsResponse",
    "InternalAuthorizationError",
    "InternalAuthorizationErrorError",
    "InternalConfigurationError",
    "InternalConfigurationErrorError",
    "InternalServerErrorBody",
    "LegacyHealth",
    "LegacyHealthStatus",
    "MigrationCutoverGates",
    "MigrationCutoverGatesCounts",
    "MigrationCutoverGatesGatesItem",
    "MigrationCutoverGatesGatesItemStatus",
    "MigrationProgress",
    "MigrationStatus",
    "MigrationStatusBackend",
    "MigrationStatusFrontendTargetsItem",
    "MigrationStatusRouteOwnership",
    "MiraAchievement",
    "MiraAchievementStats",
    "MiraAchievementsError",
    "MiraAchievementsResponse",
    "MobilePlatformVersionPolicy",
    "MobilePlatformVersionPolicyUpdate",
    "MobileVersionCheck",
    "MobileVersionCheckError",
    "MobileVersionCheckPlatform",
    "MobileVersionCheckStatus",
    "MobileVersionPolicies",
    "MobileVersionPoliciesMessage",
    "MobileVersionPoliciesUpdateResponse",
    "MobileVersionPoliciesUpdateResponseMessage",
    "MobileVersionPoliciesValidationMessage",
    "NotFoundErrorBody",
    "NotImplemented",
    "NotImplementedMessage",
    "NotificationUnreadCountError",
    "NotificationUnreadCountResponse",
    "NovaCurrentTeamError",
    "NovaCurrentTeamResponse",
    "NovaUnauthorized",
    "ObsoleteInfrastructureMigrationDisabled",
    "ObsoleteInfrastructureMigrationDisabledError",
    "ObsoleteWorkspaceMigrationDisabled",
    "ObsoleteWorkspaceMigrationDisabledError",
    "OnboardingProgress",
    "OnboardingProgressMessage",
    "OtpSettingsResponse",
    "OtpSettingsServerError",
    "OtpSettingsServerErrorError",
    "OtpSettingsValidationError",
    "PostApiV1InfrastructureEmailBlacklistRequestEntryType",
    "PostApiV1InfrastructureLanguagesRequestLocale",
    "PreferenceSuccess",
    "PreferenceSuccessMessage",
    "PreferenceValidationError",
    "ProfileUpdateResponse",
    "ProfileUpdateResponseMessage",
    "RequestBodyLengthRequiredError",
    "RequestBodyLengthRequiredErrorError",
    "RequestBodyTooLargeError",
    "RequestBodyTooLargeErrorError",
    "RetiredLegacyApiRoute",
    "RetiredLegacyApiRouteError",
    "RetiredWorkspaceEncryptionMigrationDisabled",
    "RetiredWorkspaceEncryptionMigrationDisabledError",
    "RetiredWorkspaceExportMigrationDisabled",
    "RetiredWorkspaceExportMigrationDisabledError",
    "RetiredWorkspaceStorageMigrationDisabled",
    "RetiredWorkspaceStorageMigrationDisabledError",
    "RouteManifestProgress",
    "RouteManifestProgressBucket",
    "RouteManifestProgressRoute",
    "RouteManifestProgressRouteMethod",
    "RouteManifestProgressRouteMethodsItem",
    "RouteManifestProgressRouteStatus",
    "RouteManifestProgressRouteTargetOwner",
    "RouteManifestSummary",
    "RouteManifestSummaryMethodCounts",
    "RouteMigrationManifest",
    "RouteMigrationManifestRoutesItem",
    "RouteMigrationManifestRoutesItemMethod",
    "RouteMigrationManifestRoutesItemMethodsItem",
    "RouteMigrationManifestRoutesItemStatus",
    "RouteMigrationManifestRoutesItemTargetOwner",
    "ServiceUnavailableErrorBody",
    "StorageListError",
    "StorageListErrorCode",
    "StorageListPagination",
    "StorageListResponse",
    "StorageObject",
    "SupabaseAuthUser",
    "SupportInquiryAdminUnauthorized",
    "SupportInquiryUpdateError",
    "SupportInquiryUpdateValidationError",
    "SupportInquiryUpdateValidationErrorDetailsItem",
    "TaskBoardStatusDefinition",
    "TaskBoardStatusDefinitionStatus",
    "TaskBoardStatusTemplate",
    "TaskBoardStatusTemplatesError",
    "TaskBoardStatusTemplatesResponse",
    "TaskBoardStatusTemplatesUnauthorized",
    "TimeTrackingExportError",
    "TimeTrackingExportPagination",
    "TimeTrackingExportResponse",
    "TimezoneCreateRequestUtc",
    "TimezoneRow",
    "TimezoneWriteRequestUtc",
    "TimezonesMessage",
    "UnauthorizedErrorBody",
    "UpdateSupportInquiryResponse",
    "UpdateSupportInquiryResponseData",
    "UserFieldType",
    "UserFieldTypeId",
    "UserFieldTypes",
    "UserIdentitiesMessage",
    "UserIdentitiesResponse",
    "UserIdentitiesUnauthorized",
    "UserProfilePatchMessage",
    "UserProfilePatchResponse",
    "UserProfilePatchValidationError",
    "UserStatusChangesMessage",
    "UserStatusChangesResponse",
    "VietnameseHoliday",
    "WorkspaceAiCreditsError",
    "WorkspaceAiCreditsIncluded",
    "WorkspaceAiCreditsPayg",
    "WorkspaceAiCreditsResponse",
    "WorkspaceAiCreditsResponseBalanceScope",
    "WorkspaceBillingCreditPack",
    "WorkspaceBillingError",
    "WorkspaceBillingJsonValue",
    "WorkspaceBillingOrder",
    "WorkspaceBillingProduct",
    "WorkspaceBillingResponse",
    "WorkspaceBillingSeatStatus",
    "WorkspaceBillingSubscription",
    "WorkspaceEducationAccessResponse",
    "WorkspaceHabitsAccessMessage",
    "WorkspaceHabitsAccessResponse",
    "WorkspaceLimitError",
    "WorkspaceLimitResponse",
    "WorkspaceLimitUnauthorized",
    "WorkspaceMentionEmailsResponse",
    "WorkspaceMentionError",
    "WorkspaceMobileModuleFlagsError",
    "WorkspaceMobileModuleFlagsResponse",
    "WorkspacePermissionCheckError",
    "WorkspacePermissionCheckResponse",
    "WorkspacePostPermissionsResponse",
    "WorkspaceSettingsPermissionsResponse",
    "WorkspaceUserRow",
    "WorkspaceUserStatusChangeRow",
    "WorkspaceUsersMessage",
    "WorkspaceUsersResponse",
]
