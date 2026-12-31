

import datetime as dt
import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.admin_task_embedding_stats import AdminTaskEmbeddingStats
from .types.ai_whitelist_created_response import AiWhitelistCreatedResponse
from .types.ai_whitelist_me_response import AiWhitelistMeResponse
from .types.ai_whitelist_success import AiWhitelistSuccess
from .types.aurora_forecast_response import AuroraForecastResponse
from .types.aurora_health_response import AuroraHealthResponse
from .types.aurora_ingest_response import AuroraIngestResponse
from .types.aurora_metric_row import AuroraMetricRow
from .types.auth_me_response import AuthMeResponse
from .types.auth_mfa_assurance_level_response import AuthMfaAssuranceLevelResponse
from .types.auth_mfa_enroll_totp_response import AuthMfaEnrollTotpResponse
from .types.auth_mfa_factor import AuthMfaFactor
from .types.auth_mfa_factors_response import AuthMfaFactorsResponse
from .types.auth_mfa_unenroll_response import AuthMfaUnenrollResponse
from .types.calendar_mock_response import CalendarMockResponse
from .types.changelog_delete_response import ChangelogDeleteResponse
from .types.changelog_editor_document import ChangelogEditorDocument
from .types.changelog_entry import ChangelogEntry
from .types.changelog_entry_category import ChangelogEntryCategory
from .types.changelog_entry_list_response import ChangelogEntryListResponse
from .types.cms_workspaces_response import CmsWorkspacesResponse
from .types.create_support_inquiry_request_product import CreateSupportInquiryRequestProduct
from .types.create_support_inquiry_request_type import CreateSupportInquiryRequestType
from .types.create_support_inquiry_response import CreateSupportInquiryResponse
from .types.current_user_calendar_settings import CurrentUserCalendarSettings
from .types.current_user_calendar_settings_patch_request_first_day_of_week import (
    CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek,
)
from .types.current_user_calendar_settings_patch_request_time_format import (
    CurrentUserCalendarSettingsPatchRequestTimeFormat,
)
from .types.current_user_default_workspace_patch_response import CurrentUserDefaultWorkspacePatchResponse
from .types.current_user_default_workspace_response import CurrentUserDefaultWorkspaceResponse
from .types.current_user_full_name_patch_message import CurrentUserFullNamePatchMessage
from .types.current_user_profile import CurrentUserProfile
from .types.delete_api_v1infrastructure_email_blacklist_entry_id_response import (
    DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse,
)
from .types.devbox_cache_list_response import DevboxCacheListResponse
from .types.devbox_cache_prune_response import DevboxCachePruneResponse
from .types.education_course_module_list_response import EducationCourseModuleListResponse
from .types.finance_budget_status_response import FinanceBudgetStatusResponse
from .types.finance_chart_balance_response import FinanceChartBalanceResponse
from .types.finance_debt_summary_response import FinanceDebtSummaryResponse
from .types.finance_filter_users_response import FinanceFilterUsersResponse
from .types.finance_subscription_invoice_context_response import FinanceSubscriptionInvoiceContextResponse
from .types.finance_upcoming_recurring_transactions_response import FinanceUpcomingRecurringTransactionsResponse
from .types.get_api_v1auth_otp_settings_request_client import GetApiV1AuthOtpSettingsRequestClient
from .types.get_api_v1auth_otp_settings_request_platform import GetApiV1AuthOtpSettingsRequestPlatform
from .types.get_api_v1hive_ai_models_request_enabled import GetApiV1HiveAiModelsRequestEnabled
from .types.get_api_v1infrastructure_abuse_events_response import GetApiV1InfrastructureAbuseEventsResponse
from .types.get_api_v1infrastructure_abuse_intelligence_response import GetApiV1InfrastructureAbuseIntelligenceResponse
from .types.get_api_v1infrastructure_ai_models_request_enabled import GetApiV1InfrastructureAiModelsRequestEnabled
from .types.get_api_v1infrastructure_ai_models_request_format import GetApiV1InfrastructureAiModelsRequestFormat
from .types.get_api_v1infrastructure_ai_models_response import GetApiV1InfrastructureAiModelsResponse
from .types.get_api_v1infrastructure_blocked_ips_response import GetApiV1InfrastructureBlockedIpsResponse
from .types.get_api_v1infrastructure_post_email_queue_response import GetApiV1InfrastructurePostEmailQueueResponse
from .types.get_api_v1inventory_orders_public_token_response import GetApiV1InventoryOrdersPublicTokenResponse
from .types.get_api_v1inventory_storefronts_slug_response import GetApiV1InventoryStorefrontsSlugResponse
from .types.get_api_v1mobile_version_check_request_platform import GetApiV1MobileVersionCheckRequestPlatform
from .types.get_api_v1storage_list_request_sort_by import GetApiV1StorageListRequestSortBy
from .types.get_api_v1storage_list_request_sort_order import GetApiV1StorageListRequestSortOrder
from .types.get_api_v1workspaces_ws_id_chat_conversations_conversation_id_messages_response import (
    GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse,
)
from .types.get_api_v1workspaces_ws_id_chat_conversations_request_archived import (
    GetApiV1WorkspacesWsIdChatConversationsRequestArchived,
)
from .types.get_api_v1workspaces_ws_id_chat_conversations_request_scope import (
    GetApiV1WorkspacesWsIdChatConversationsRequestScope,
)
from .types.get_api_v1workspaces_ws_id_chat_conversations_response import (
    GetApiV1WorkspacesWsIdChatConversationsResponse,
)
from .types.get_api_v1workspaces_ws_id_crawlers_status_response import GetApiV1WorkspacesWsIdCrawlersStatusResponse
from .types.get_api_v1workspaces_ws_id_finance_filter_users_request_type import (
    GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType,
)
from .types.get_api_workspaces_ws_id_finance_charts_balance_request_include_confidential import (
    GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential,
)
from .types.get_api_ws_id_crawlers_domains_response import GetApiWsIdCrawlersDomainsResponse
from .types.get_api_ws_id_crawlers_list_response import GetApiWsIdCrawlersListResponse
from .types.get_api_ws_id_crawlers_uncrawled_response import GetApiWsIdCrawlersUncrawledResponse
from .types.get_serwist_path_request_path import GetSerwistPathRequestPath
from .types.hive_access_response import HiveAccessResponse
from .types.hive_ai_models_response import HiveAiModelsResponse
from .types.holiday_bulk_import_item import HolidayBulkImportItem
from .types.holiday_bulk_import_response import HolidayBulkImportResponse
from .types.holiday_delete_response import HolidayDeleteResponse
from .types.infrastructure_paginated_rows_response import InfrastructurePaginatedRowsResponse
from .types.legacy_health import LegacyHealth
from .types.migration_cutover_gates import MigrationCutoverGates
from .types.migration_progress import MigrationProgress
from .types.migration_status import MigrationStatus
from .types.mira_achievements_response import MiraAchievementsResponse
from .types.mobile_platform_version_policy_update import MobilePlatformVersionPolicyUpdate
from .types.mobile_version_check import MobileVersionCheck
from .types.mobile_version_policies import MobileVersionPolicies
from .types.mobile_version_policies_update_response import MobileVersionPoliciesUpdateResponse
from .types.notification_unread_count_response import NotificationUnreadCountResponse
from .types.nova_current_team_response import NovaCurrentTeamResponse
from .types.onboarding_progress import OnboardingProgress
from .types.otp_settings_response import OtpSettingsResponse
from .types.post_api_v1infrastructure_email_blacklist_request_entry_type import (
    PostApiV1InfrastructureEmailBlacklistRequestEntryType,
)
from .types.post_api_v1infrastructure_languages_request_locale import PostApiV1InfrastructureLanguagesRequestLocale
from .types.preference_success import PreferenceSuccess
from .types.profile_update_response import ProfileUpdateResponse
from .types.route_migration_manifest import RouteMigrationManifest
from .types.storage_list_response import StorageListResponse
from .types.task_board_status_templates_response import TaskBoardStatusTemplatesResponse
from .types.time_tracking_export_response import TimeTrackingExportResponse
from .types.timezone_create_request_utc import TimezoneCreateRequestUtc
from .types.timezone_row import TimezoneRow
from .types.timezone_write_request_utc import TimezoneWriteRequestUtc
from .types.timezones_message import TimezonesMessage
from .types.update_support_inquiry_response import UpdateSupportInquiryResponse
from .types.user_field_types import UserFieldTypes
from .types.user_identities_response import UserIdentitiesResponse
from .types.user_profile_patch_response import UserProfilePatchResponse
from .types.user_status_changes_response import UserStatusChangesResponse
from .types.vietnamese_holiday import VietnameseHoliday
from .types.workspace_ai_credits_response import WorkspaceAiCreditsResponse
from .types.workspace_billing_response import WorkspaceBillingResponse
from .types.workspace_education_access_response import WorkspaceEducationAccessResponse
from .types.workspace_habits_access_response import WorkspaceHabitsAccessResponse
from .types.workspace_limit_response import WorkspaceLimitResponse
from .types.workspace_mention_emails_response import WorkspaceMentionEmailsResponse
from .types.workspace_mobile_module_flags_response import WorkspaceMobileModuleFlagsResponse
from .types.workspace_permission_check_response import WorkspacePermissionCheckResponse
from .types.workspace_post_permissions_response import WorkspacePostPermissionsResponse
from .types.workspace_settings_permissions_response import WorkspaceSettingsPermissionsResponse
from .types.workspace_users_response import WorkspaceUsersResponse


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def list_workspace_chat_conversations(
        self,
        ws_id: str,
        *,
        scope: typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestScope] = None,
        archived: typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestArchived] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1WorkspacesWsIdChatConversationsResponse:
        """
        Migrated read path for native workspace conversations. Passing scope=external uses the dedicated bounded connected-site inbox RPC; POST remains on the live Next.js route and falls through from Rust.

        Parameters
        ----------
        ws_id : str

        scope : typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestScope]

        archived : typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestArchived]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1WorkspacesWsIdChatConversationsResponse
            Workspace conversations and the next numeric offset when another page exists.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_workspace_chat_conversations(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.list_workspace_chat_conversations(
            ws_id, scope=scope, archived=archived, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def list_chat_conversation_messages(
        self,
        ws_id: str,
        conversation_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse:
        """
        Migrated read path for native conversations, AI chats, and external AI-agent threads. POST remains on the live Next.js route and falls through from Rust.

        Parameters
        ----------
        ws_id : str

        conversation_id : str

        limit : typing.Optional[int]

        before : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse
            Conversation messages in legacy-compatible order and shape.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_chat_conversation_messages(
            ws_id="wsId",
            conversation_id="conversationId",
        )
        """
        _response = self._raw_client.list_chat_conversation_messages(
            ws_id, conversation_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    def legacy_compatible_current_supabase_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMeResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/me/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then returns the raw legacy `{ user }` payload. Tuturuuu app-session tokens are intentionally ignored for this Supabase browser-session route.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMeResponse
            Current Supabase Auth user wrapped in the legacy response shape.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_current_supabase_user()
        """
        _response = self._raw_client.legacy_compatible_current_supabase_user(request_options=request_options)
        return _response.data

    def legacy_compatible_supabase_mfa_assurance_level(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaAssuranceLevelResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/assurance-level/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then derives the no-argument Supabase Auth MFA assurance-level response from the JWT `aal` and `amr` claims plus verified factors on the revalidated user JSON. Tuturuuu app-session tokens are intentionally ignored for this Supabase browser-session route.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaAssuranceLevelResponse
            Authenticator assurance level for the current Supabase session.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_supabase_mfa_assurance_level()
        """
        _response = self._raw_client.legacy_compatible_supabase_mfa_assurance_level(request_options=request_options)
        return _response.data

    def legacy_compatible_supabase_mfa_factor_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaFactorsResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then mirrors Auth JS listFactors by grouping factors from the revalidated user JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaFactorsResponse
            Auth JS-compatible MFA factor groups for the current Supabase user.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_supabase_mfa_factor_list()
        """
        _response = self._raw_client.legacy_compatible_supabase_mfa_factor_list(request_options=request_options)
        return _response.data

    def legacy_compatible_supabase_totp_factor_enrollment(
        self, *, friendly_name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaEnrollTotpResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/route.ts POST. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then enrolls a TOTP factor through Supabase Auth REST and preserves Auth JS QR-code normalization.

        Parameters
        ----------
        friendly_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaEnrollTotpResponse
            Supabase Auth TOTP enrollment payload.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_supabase_totp_factor_enrollment()
        """
        _response = self._raw_client.legacy_compatible_supabase_totp_factor_enrollment(
            friendly_name=friendly_name, request_options=request_options
        )
        return _response.data

    def legacy_compatible_supabase_totp_factor_detail(
        self, factor_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaFactor:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/[factorId]/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token, derives the Auth JS factor list from the user JSON, and returns the matching verified TOTP factor.

        Parameters
        ----------
        factor_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaFactor
            Matching verified TOTP factor.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_supabase_totp_factor_detail(
            factor_id="factorId",
        )
        """
        _response = self._raw_client.legacy_compatible_supabase_totp_factor_detail(
            factor_id, request_options=request_options
        )
        return _response.data

    def legacy_compatible_supabase_totp_factor_unenrollment(
        self, factor_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaUnenrollResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/[factorId]/route.ts DELETE. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then unenrolls the factor through Supabase Auth REST and returns the legacy success wrapper.

        Parameters
        ----------
        factor_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaUnenrollResponse
            Factor was unenrolled.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_supabase_totp_factor_unenrollment(
            factor_id="factorId",
        )
        """
        _response = self._raw_client.legacy_compatible_supabase_totp_factor_unenrollment(
            factor_id, request_options=request_options
        )
        return _response.data

    def legacy_compatible_supabase_browser_session_profile_update(
        self,
        *,
        display_name: typing.Optional[str] = OMIT,
        bio: typing.Optional[str] = OMIT,
        avatar_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserProfilePatchResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/user/profile/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, validates the legacy display_name, bio, and avatar_url payload, and updates only the authenticated user's users row through the server-owned Supabase REST adapter.

        Parameters
        ----------
        display_name : typing.Optional[str]

        bio : typing.Optional[str]

        avatar_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfilePatchResponse
            Profile updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_supabase_browser_session_profile_update()
        """
        _response = self._raw_client.legacy_compatible_supabase_browser_session_profile_update(
            display_name=display_name, bio=bio, avatar_url=avatar_url, request_options=request_options
        )
        return _response.data

    def legacy_compatible_admin_task_embedding_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminTaskEmbeddingStats:
        """
        Migrated replacement for apps/web/src/app/api/admin/tasks/embeddings/stats/route.ts GET. The Rust backend validates the browser Supabase auth cookie with Supabase Auth, requires a Tuturuuu admin email domain, then reads only exact task counts through the server-owned Supabase REST adapter. It returns the derived legacy statistics payload without exposing raw task rows or service-role access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminTaskEmbeddingStats
            System-wide task embedding coverage statistics.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_admin_task_embedding_statistics()
        """
        _response = self._raw_client.legacy_compatible_admin_task_embedding_statistics(request_options=request_options)
        return _response.data

    def legacy_compatible_workspace_creation_limit_check(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceLimitResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/limits/route.ts GET. The Rust backend validates the browser Supabase auth cookie with Supabase Auth, treats `tuturuuu.com` and `xwf.tuturuuu.com` users as unlimited, and otherwise reads only an exact count of non-deleted workspaces created by the authenticated user through the server-owned Supabase REST adapter. Browser callers receive the derived legacy limit payload without raw workspace rows or service-role access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceLimitResponse
            Workspace creation limit result for the authenticated user.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_workspace_creation_limit_check()
        """
        _response = self._raw_client.legacy_compatible_workspace_creation_limit_check(request_options=request_options)
        return _response.data

    def workspace_billing_summary(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceBillingResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/billing/route.ts GET. The Rust backend revalidates the caller's Supabase browser session or non-app-session Bearer token, requires the workspace manage_subscription permission, reads subscription, credit-pack, order, and seat-limit data through server-owned Supabase REST, and fetches Polar seat/catalog data best-effort when native runtime credentials are available.

        Parameters
        ----------
        ws_id : str
            Workspace ID or supported workspace alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceBillingResponse
            Billing snapshot for the workspace.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_billing_summary(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_billing_summary(ws_id, request_options=request_options)
        return _response.data

    def workspace_ai_credit_status(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceAiCreditsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/ai/credits/route.ts GET. The Rust backend accepts Supabase browser/Bearer credentials or allowed chat, mind, and tasks app-session credentials, resolves personal/internal workspace aliases, verifies workspace membership, reads current credit balances and allocation policy through server-owned Supabase REST/RPC calls, and returns the legacy AI-credit status shape without browser-side Supabase access.

        Parameters
        ----------
        ws_id : str
            Workspace ID, `personal`, or `internal`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceAiCreditsResponse
            AI credit allocation and usage snapshot.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_ai_credit_status(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_ai_credit_status(ws_id, request_options=request_options)
        return _response.data

    def current_user_onboarding_progress(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[OnboardingProgress]:
        """
        Migrated replacement for apps/web/src/app/api/v1/user/onboarding-progress/route.ts GET. The Rust backend validates the browser Supabase session with Supabase Auth, reads only the authenticated user's onboarding_progress row through the server-owned Supabase REST adapter, and preserves the legacy null response when no row exists.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[OnboardingProgress]
            Current user's onboarding progress row, or null when no row exists.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_onboarding_progress()
        """
        _response = self._raw_client.current_user_onboarding_progress(request_options=request_options)
        return _response.data

    def update_current_user_onboarding_progress(
        self,
        *,
        completed_steps: typing.Optional[typing.Sequence[str]] = OMIT,
        current_step: typing.Optional[str] = OMIT,
        workspace_name: typing.Optional[str] = OMIT,
        workspace_description: typing.Optional[str] = OMIT,
        workspace_avatar_url: typing.Optional[str] = OMIT,
        profile_completed: typing.Optional[bool] = OMIT,
        tour_completed: typing.Optional[bool] = OMIT,
        completed_at: typing.Optional[dt.datetime] = OMIT,
        use_case: typing.Optional[str] = OMIT,
        flow_type: typing.Optional[str] = OMIT,
        invited_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        theme_preference: typing.Optional[str] = OMIT,
        language_preference: typing.Optional[str] = OMIT,
        notifications_enabled: typing.Optional[bool] = OMIT,
        team_workspace_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OnboardingProgress:
        """
        Migrated replacement for apps/web/src/app/api/v1/user/onboarding-progress/route.ts PATCH. The Rust backend validates the browser Supabase session with Supabase Auth, filters the JSON body to the legacy allowed onboarding fields, fixes user_id to the authenticated user, and upserts through the server-owned Supabase REST adapter.

        Parameters
        ----------
        completed_steps : typing.Optional[typing.Sequence[str]]

        current_step : typing.Optional[str]

        workspace_name : typing.Optional[str]

        workspace_description : typing.Optional[str]

        workspace_avatar_url : typing.Optional[str]

        profile_completed : typing.Optional[bool]

        tour_completed : typing.Optional[bool]

        completed_at : typing.Optional[dt.datetime]

        use_case : typing.Optional[str]

        flow_type : typing.Optional[str]

        invited_emails : typing.Optional[typing.Sequence[str]]

        theme_preference : typing.Optional[str]

        language_preference : typing.Optional[str]

        notifications_enabled : typing.Optional[bool]

        team_workspace_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnboardingProgress
            Upserted onboarding progress row.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_current_user_onboarding_progress()
        """
        _response = self._raw_client.update_current_user_onboarding_progress(
            completed_steps=completed_steps,
            current_step=current_step,
            workspace_name=workspace_name,
            workspace_description=workspace_description,
            workspace_avatar_url=workspace_avatar_url,
            profile_completed=profile_completed,
            tour_completed=tour_completed,
            completed_at=completed_at,
            use_case=use_case,
            flow_type=flow_type,
            invited_emails=invited_emails,
            theme_preference=theme_preference,
            language_preference=language_preference,
            notifications_enabled=notifications_enabled,
            team_workspace_id=team_workspace_id,
            request_options=request_options,
        )
        return _response.data

    def current_user_ai_whitelist_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiWhitelistMeResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/ai/whitelist/me/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for satellite app-session targets, falls back to browser Supabase auth cookies only when no app-session token is present, reads only the `enabled` flag for the authenticated user's email from `private.ai_whitelisted_emails`, and returns the derived `{ email, enabled }` payload without exposing private whitelist rows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistMeResponse
            Current user's AI whitelist status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_ai_whitelist_status()
        """
        _response = self._raw_client.current_user_ai_whitelist_status(request_options=request_options)
        return _response.data

    def legacy_compatible_ai_whitelist_domain_list(
        self,
        *,
        page: typing.Optional[str] = None,
        page_size: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domains/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, reads private.ai_whitelisted_domains through the server-owned private-schema REST adapter, and preserves the legacy page/pageSize/q query behavior, created_at descending order, exact-count pagination, raw row list response, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        page : typing.Optional[str]
            Positive integer page number. Defaults to 1.

        page_size : typing.Optional[str]
            Positive integer page size. Defaults to 10.

        q : typing.Optional[str]
            Optional trimmed domain substring search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Whitelisted domain rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_domain_list()
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_domain_list(
            page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_domain_creation(
        self,
        *,
        domain: str,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistCreatedResponse:
        """
        Migrated replacement for the POST method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domains/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, preserves the legacy invalid-payload validation body, trims the domain and optional description fields, defaults `enabled` to true, inserts private.ai_whitelisted_domains through the service-role private-schema REST adapter, and returns the legacy 201 `{ data }` wrapper or plain-text 500 body.

        Parameters
        ----------
        domain : str
            Domain to add to the AI whitelist. The Rust route trims strings before validation and insert.

        description : typing.Optional[str]
            Optional domain description. The Rust route trims strings before insert.

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistCreatedResponse
            Whitelist domain created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_domain_creation(
            domain="domain",
        )
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_domain_creation(
            domain=domain, description=description, enabled=enabled, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_domain_update(
        self,
        domain: str,
        *,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the PUT method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domain/[domain]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the domain path segment, applies the legacy Boolean(enabled) truthiness rule, patches private.ai_whitelisted_domains through the service-role private-schema REST adapter, and preserves the legacy success body, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        domain : str
            URL-encoded whitelist domain to update.

        enabled : typing.Optional[typing.Any]
            Legacy Boolean(enabled) truthiness is applied by the Rust route.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist domain updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_domain_update(
            domain="domain",
        )
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_domain_update(
            domain, enabled=enabled, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_domain_deletion(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the DELETE method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domain/[domain]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the domain path segment, deletes the matching row from private.ai_whitelisted_domains through the service-role private-schema REST adapter, and preserves the legacy success body, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        domain : str
            URL-encoded whitelist domain to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist domain deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_domain_deletion(
            domain="domain",
        )
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_domain_deletion(
            domain, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_email_list(
        self,
        *,
        page: typing.Optional[str] = None,
        page_size: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/emails/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, reads private.ai_whitelisted_emails through the server-owned private-schema REST adapter, and preserves the legacy page/pageSize/q query behavior, created_at descending order, exact-count pagination, raw row list response, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        page : typing.Optional[str]
            Positive integer page number. Defaults to 1.

        page_size : typing.Optional[str]
            Positive integer page size. Defaults to 10.

        q : typing.Optional[str]
            Optional trimmed email substring search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Whitelisted email rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_email_list()
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_email_list(
            page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_email_creation(
        self,
        *,
        email: str,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistCreatedResponse:
        """
        Migrated replacement for the POST method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/emails/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, preserves the legacy invalid-payload validation body, defaults `enabled` to true, inserts private.ai_whitelisted_emails through the service-role private-schema REST adapter, and returns the legacy 201 `{ data }` wrapper or plain-text 500 body.

        Parameters
        ----------
        email : str

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistCreatedResponse
            Whitelist email created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_email_creation(
            email="email",
        )
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_email_creation(
            email=email, enabled=enabled, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_email_update(
        self,
        email: str,
        *,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the PUT method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/[email]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the email path segment, applies the legacy Boolean(enabled) truthiness rule, patches private.ai_whitelisted_emails through the service-role private-schema REST adapter, and preserves the legacy success body, empty-email validation body, 403 denial body, and JSON 500 body.

        Parameters
        ----------
        email : str
            URL-encoded whitelist email address to update.

        enabled : typing.Optional[typing.Any]
            Legacy Boolean(enabled) truthiness is applied by the Rust route.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist email updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_email_update(
            email="email",
        )
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_email_update(
            email, enabled=enabled, request_options=request_options
        )
        return _response.data

    def legacy_compatible_ai_whitelist_email_deletion(
        self, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the DELETE method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/[email]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the email path segment, deletes the matching row from private.ai_whitelisted_emails through the service-role private-schema REST adapter, and preserves the legacy success body, empty-email validation body, 403 denial body, and JSON 500 body.

        Parameters
        ----------
        email : str
            URL-encoded whitelist email address to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist email deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_ai_whitelist_email_deletion(
            email="email",
        )
        """
        _response = self._raw_client.legacy_compatible_ai_whitelist_email_deletion(
            email, request_options=request_options
        )
        return _response.data

    def legacy_compatible_post_email_queue_infrastructure_summary(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1InfrastructurePostEmailQueueResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/post-email-queue/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires root workspace membership, reads post_email_queue through the service-role Supabase REST adapter, preserves the legacy queue status, workspace, and recent batch aggregation shape, keeps workspace and batch breakdown read failures non-fatal, and returns the legacy summary error body when the primary queue status read fails.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructurePostEmailQueueResponse
            Queue status summary, workspace breakdown, and recent batch summary.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_post_email_queue_infrastructure_summary()
        """
        _response = self._raw_client.legacy_compatible_post_email_queue_infrastructure_summary(
            request_options=request_options
        )
        return _response.data

    def current_user_nova_team(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NovaCurrentTeamResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/nova/me/team/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for the Nova app-session target, falls back to browser Supabase auth cookies only when no app-session token is present, reads only `team_id` from `private.nova_team_members` for the authenticated user through the server-owned private-schema REST adapter, and returns the derived `{ teamId }` payload without exposing private membership rows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NovaCurrentTeamResponse
            Current user's Nova team id, if any.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_nova_team()
        """
        _response = self._raw_client.current_user_nova_team(request_options=request_options)
        return _response.data

    def task_board_status_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskBoardStatusTemplatesResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/task-board-status-templates/route.ts GET. The Rust backend preserves authenticated Supabase session access for browser cookies and non-app-session Bearer tokens, rejects Tuturuuu app-session tokens without falling back to stale cookies, reads the global `task_board_status_templates` catalog through the server-owned Supabase REST adapter, preserves the legacy `is_default.desc,name.asc` ordering, and returns the raw template row payload behind `{ templates }`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskBoardStatusTemplatesResponse
            Ordered task-board status template catalog.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_board_status_templates()
        """
        _response = self._raw_client.task_board_status_templates(request_options=request_options)
        return _response.data

    def current_user_hive_access_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HiveAccessResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/hive-access/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for current-user app-session targets, falls back to browser Supabase auth cookies only when no app-session token is present, reads only `hive_members.enabled` and `platform_user_roles.enabled,allow_role_management` for the authenticated user through the server-owned Supabase REST adapter, and returns the derived `{ hasAccess, isAdmin, isMember }` payload without exposing private membership rows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HiveAccessResponse
            Current user's Hive access status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_hive_access_status()
        """
        _response = self._raw_client.current_user_hive_access_status(request_options=request_options)
        return _response.data

    def cms_accessible_workspace_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CmsWorkspacesResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/cms/workspaces/route.ts GET. The Rust backend preserves the legacy app-session and browser Supabase auth boundary, reads the caller's admin-visible workspaces through the server-owned Supabase REST adapter, applies root-admin and per-workspace external-project permission checks, resolves active external-project bindings, and returns the legacy workspace array with subscription tier metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CmsWorkspacesResponse
            Workspaces visible to the authenticated CMS caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cms_accessible_workspace_list()
        """
        _response = self._raw_client.cms_accessible_workspace_list(request_options=request_options)
        return _response.data

    def current_user_unread_notification_count(
        self, *, ws_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationUnreadCountResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/notifications/unread-count/route.ts GET. The Rust backend preserves the legacy app-session and browser Supabase auth behavior, validates the optional workspace query filter, verifies workspace membership before scoped counts, builds the legacy notification access filter, and reads the exact unread count through the service-role Supabase REST adapter.

        Parameters
        ----------
        ws_id : typing.Optional[str]
            Optional workspace UUID used to scope the unread count.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationUnreadCountResponse
            Unread notification count for the authenticated caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_unread_notification_count()
        """
        _response = self._raw_client.current_user_unread_notification_count(
            ws_id=ws_id, request_options=request_options
        )
        return _response.data

    def mira_achievement_catalog_with_caller_unlock_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MiraAchievementsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/mira/achievements/route.ts GET. The Rust backend revalidates the browser Supabase session or non-app-session Bearer token, reads the private Mira achievement catalog through the service-role private-schema Supabase REST adapter, reads the caller's unlocked achievements through the caller-token Supabase REST adapter, and preserves the legacy unlocked-status merge, category grouping, XP/stat calculation, and empty-unlocked fallback when the user-achievement read fails.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MiraAchievementsResponse
            Mira achievements merged with current-user unlock status and derived stats.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mira_achievement_catalog_with_caller_unlock_status()
        """
        _response = self._raw_client.mira_achievement_catalog_with_caller_unlock_status(request_options=request_options)
        return _response.data

    def workspace_drive_storage_list(
        self,
        *,
        path: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_by: typing.Optional[GetApiV1StorageListRequestSortBy] = None,
        sort_order: typing.Optional[GetApiV1StorageListRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/storage/list/route.ts GET. The Rust backend validates legacy `ttr_` workspace API keys, resolves the union of role and default workspace permissions, requires `manage_drive` or `admin`, preserves query coercion and storage path sanitization, blocks the reserved mobile-deployment vault path, lists Supabase Storage objects through the server-owned storage REST adapter, filters placeholder and reserved entries, recursively counts matching files for pagination totals, and returns the legacy `{ data, pagination }` envelope.

        Parameters
        ----------
        path : typing.Optional[str]
            Workspace-relative storage path. Backslashes, repeated separators, and leading/trailing slashes are normalized; traversal segments are rejected.

        search : typing.Optional[str]
            Optional case-insensitive file-name search term used for the legacy recursive total count.

        limit : typing.Optional[int]
            Page size parsed with legacy Zod number coercion.

        offset : typing.Optional[int]
            Zero-based storage list offset parsed with legacy Zod number coercion.

        sort_by : typing.Optional[GetApiV1StorageListRequestSortBy]

        sort_order : typing.Optional[GetApiV1StorageListRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageListResponse
            Supabase Storage objects for the requested page plus recursive file count pagination.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_drive_storage_list()
        """
        _response = self._raw_client.workspace_drive_storage_list(
            path=path,
            search=search,
            limit=limit,
            offset=offset,
            sort_by=sort_by,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    def hive_ai_model_catalog(
        self,
        *,
        enabled: typing.Optional[GetApiV1HiveAiModelsRequestEnabled] = None,
        type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HiveAiModelsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/hive/ai/models/route.ts GET. The Rust backend preserves Hive-only app-session auth and browser Supabase cookie fallback, requires Hive member or admin access before private reads, reads only the UI-safe model columns from `private.ai_gateway_models`, applies legacy `enabled` and `type` filters, orders by provider then name, and returns the derived `{ models }` UI payload without exposing private rows or service-role access to the browser.

        Parameters
        ----------
        enabled : typing.Optional[GetApiV1HiveAiModelsRequestEnabled]
            When set to `false`, disabled models are included. Any other value preserves the legacy default enabled-only filter.

        type : typing.Optional[str]
            Model type filter. The `all` sentinel disables type filtering.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HiveAiModelsResponse
            Hive-visible AI models mapped to the shared UI model shape.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hive_ai_model_catalog()
        """
        _response = self._raw_client.hive_ai_model_catalog(enabled=enabled, type=type, request_options=request_options)
        return _response.data

    def public_inventory_storefront(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1InventoryStorefrontsSlugResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inventory/storefronts/[slug]/route.ts GET. The Rust backend reads the storefront payload through the server-owned private.get_public_inventory_storefront RPC. Public storefronts receive short CDN cache headers. Private storefronts require a valid storefront/inventory app-session token or browser Supabase session plus workspace membership, and never expose private inventory tables directly to browser code.

        Parameters
        ----------
        slug : str
            Public storefront slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InventoryStorefrontsSlugResponse
            Public storefront payload, including storefront metadata and commerce content.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.public_inventory_storefront(
            slug="slug",
        )
        """
        _response = self._raw_client.public_inventory_storefront(slug, request_options=request_options)
        return _response.data

    def public_inventory_order_lookup(
        self, public_token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1InventoryOrdersPublicTokenResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inventory/orders/[publicToken]/route.ts GET. The Rust backend verifies simulated HMAC order tokens locally, reads persisted orders through private.get_inventory_checkout_by_public_token, and checks private storefront order access with server-owned private-schema metadata reads. Public orders preserve the legacy no explicit cache header, while private storefront orders return private no-store.

        Parameters
        ----------
        public_token : str
            Public checkout token, including signed simulated-order tokens.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InventoryOrdersPublicTokenResponse
            Public order payload.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.public_inventory_order_lookup(
            public_token="publicToken",
        )
        """
        _response = self._raw_client.public_inventory_order_lookup(public_token, request_options=request_options)
        return _response.data

    def retired_legacy_shared_course_api(
        self, course_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/share/course/[courseId]/route.ts. The maintained shared-course reader remains GET /api/v1/course?courseId=..., so the legacy alias returns 410 instead of preserving duplicate route ownership.

        Parameters
        ----------
        course_id : str
            Legacy shared-course identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_legacy_shared_course_api(
            course_id="courseId",
        )
        """
        _response = self._raw_client.retired_legacy_shared_course_api(course_id, request_options=request_options)
        return _response.data

    def retired_legacy_all_workspace_sync_logs_api(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/sync-logs/route.ts. Calendar sync monitoring now uses workspace-scoped server-owned data fetching, so the broad legacy API returns 410.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_legacy_all_workspace_sync_logs_api()
        """
        _response = self._raw_client.retired_legacy_all_workspace_sync_logs_api(request_options=request_options)
        return _response.data

    def retired_legacy_user_search_api(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/users/search/route.ts. The legacy unauthenticated RPC wrapper is not preserved for the Rust backend cutover; future people search must use a maintained server-owned API.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_legacy_user_search_api()
        """
        _response = self._raw_client.retired_legacy_user_search_api(request_options=request_options)
        return _response.data

    def retired_development_tuturuuu_api_proxy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/proxy/tuturuuu/route.ts. The legacy route was a development-only Next.js/Undici proxy for arbitrary allowlisted Tuturuuu API paths; the Cloudflare cutover uses maintained internal API clients or direct backend routes instead of preserving the SSRF-sensitive proxy surface.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_development_tuturuuu_api_proxy()
        """
        _response = self._raw_client.retired_development_tuturuuu_api_proxy(request_options=request_options)
        return _response.data

    def legacy_compatible_aurora_forecast_response(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraForecastResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/forecast/route.ts GET. The Rust backend reads the public Aurora statistical and ML forecast tables through the server-owned Supabase REST adapter, preserves date-ascending ordering, normalizes forecast date fields to the legacy YYYY-MM-DD response shape, and returns the legacy combined object.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraForecastResponse
            Aurora statistical and ML forecast rows.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_aurora_forecast_response()
        """
        _response = self._raw_client.legacy_compatible_aurora_forecast_response(request_options=request_options)
        return _response.data

    def legacy_compatible_protected_aurora_forecast_ingestion(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraIngestResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/forecast/route.ts POST. The Rust backend preserves the legacy `AURORA_EXTERNAL_URL` and `AURORA_EXTERNAL_WSID` config checks, revalidates the caller's Supabase session, keeps the exact `@tuturuuu.com` email-domain gate, fetches `AURORA_EXTERNAL_URL/forecast`, inserts statistical and ML forecast rows into Supabase with the caller token, and returns the legacy `{ message, data }` success body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraIngestResponse
            Aurora external forecast data was fetched and stored.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_aurora_forecast_ingestion()
        """
        _response = self._raw_client.legacy_compatible_protected_aurora_forecast_ingestion(
            request_options=request_options
        )
        return _response.data

    def legacy_compatible_protected_aurora_health_probe(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraHealthResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/health/route.ts POST. The Rust backend revalidates the caller's Supabase session through Supabase Auth, preserves the legacy exact `@tuturuuu.com` email-domain gate, then checks `AURORA_EXTERNAL_URL/health` through the shared outbound HTTP adapter. It returns the legacy JSON bodies for missing auth, unauthorized email domains, upstream failure, and success.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraHealthResponse
            Aurora upstream health endpoint returned a 2xx status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_aurora_health_probe()
        """
        _response = self._raw_client.legacy_compatible_protected_aurora_health_probe(request_options=request_options)
        return _response.data

    def legacy_compatible_aurora_ml_metrics_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AuroraMetricRow]:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/ml-metrics/route.ts GET. The Rust backend reads public Aurora ML metric rows through the server-owned Supabase REST adapter and returns the raw legacy row array.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AuroraMetricRow]
            Aurora ML metric rows.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_aurora_ml_metrics_list()
        """
        _response = self._raw_client.legacy_compatible_aurora_ml_metrics_list(request_options=request_options)
        return _response.data

    def legacy_compatible_protected_aurora_ml_metrics_ingestion(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraIngestResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/ml-metrics/route.ts POST. The Rust backend preserves the legacy Aurora config checks, Supabase session auth, exact `@tuturuuu.com` email-domain gate, external `AURORA_EXTERNAL_URL/ml_metrics` fetch, normalized metric-row inserts into Supabase with the caller token, and the legacy `{ message, data }` success body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraIngestResponse
            Aurora external ML metric data was fetched and stored.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_aurora_ml_metrics_ingestion()
        """
        _response = self._raw_client.legacy_compatible_protected_aurora_ml_metrics_ingestion(
            request_options=request_options
        )
        return _response.data

    def legacy_compatible_aurora_statistical_metrics_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AuroraMetricRow]:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/statistical-metrics/route.ts GET. The Rust backend reads public Aurora statistical metric rows through the server-owned Supabase REST adapter and returns the raw legacy row array.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AuroraMetricRow]
            Aurora statistical metric rows.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_aurora_statistical_metrics_list()
        """
        _response = self._raw_client.legacy_compatible_aurora_statistical_metrics_list(request_options=request_options)
        return _response.data

    def legacy_compatible_protected_aurora_statistical_metrics_ingestion(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraIngestResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/statistical-metrics/route.ts POST. The Rust backend preserves the legacy Aurora config checks, Supabase session auth, exact `@tuturuuu.com` email-domain gate, external `AURORA_EXTERNAL_URL/statistical_metrics` fetch, normalized scaled/unscaled metric-row inserts into Supabase with the caller token, and the legacy `{ message, data }` success body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraIngestResponse
            Aurora external statistical metric data was fetched and stored.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_aurora_statistical_metrics_ingestion()
        """
        _response = self._raw_client.legacy_compatible_protected_aurora_statistical_metrics_ingestion(
            request_options=request_options
        )
        return _response.data

    def legacy_compatible_public_ai_model_catalog(
        self,
        *,
        format: typing.Optional[GetApiV1InfrastructureAiModelsRequestFormat] = None,
        page: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        provider: typing.Optional[str] = None,
        enabled: typing.Optional[GetApiV1InfrastructureAiModelsRequestEnabled] = None,
        type: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureAiModelsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/ai/models/route.ts GET. The Rust backend reads private.ai_gateway_models through the server-owned Supabase REST adapter with the fixed public column list, private-schema PostgREST headers, legacy filters, optional exact-count pagination, sanitized ILIKE search, capped ID filtering, and the legacy error body. No browser-visible service-role or private-schema access is exposed.

        Parameters
        ----------
        format : typing.Optional[GetApiV1InfrastructureAiModelsRequestFormat]
            Enables the legacy paginated response shape when set to paginated.

        page : typing.Optional[str]
            Positive numeric page value. Presence also enables pagination.

        limit : typing.Optional[str]
            Positive numeric page size capped at 100. Presence also enables pagination.

        provider : typing.Optional[str]
            Optional exact provider filter.

        enabled : typing.Optional[GetApiV1InfrastructureAiModelsRequestEnabled]
            Optional enabled/disabled filter.

        type : typing.Optional[str]
            Optional model type filter. Defaults to language; all disables the type filter.

        q : typing.Optional[str]
            Optional sanitized search term. Alias of search.

        search : typing.Optional[str]
            Optional sanitized search term applied to id, name, provider, and description.

        tag : typing.Optional[str]
            Optional tag contained in the model tags array.

        ids : typing.Optional[str]
            Optional comma-separated model IDs, deduplicated and capped at 100.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureAiModelsResponse
            AI model rows or an exact-count paginated response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_public_ai_model_catalog(
            type="language",
        )
        """
        _response = self._raw_client.legacy_compatible_public_ai_model_catalog(
            format=format,
            page=page,
            limit=limit,
            provider=provider,
            enabled=enabled,
            type=type,
            q=q,
            search=search,
            tag=tag,
            ids=ids,
            request_options=request_options,
        )
        return _response.data

    def legacy_compatible_changelog_list(
        self,
        *,
        published: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        page: typing.Optional[str] = None,
        page_size: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogEntryListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, validates browser Supabase auth cookies with Supabase Auth before checking root workspace manage_changelog through has_workspace_permission, falls back to published-only public reads for anonymous or unauthorized callers, preserves published/category filters, published_at/created_at ordering, exact-count pagination, and the legacy 500 JSON body.

        Parameters
        ----------
        published : typing.Optional[str]
            Admin-only draft filter. Public callers always receive published entries with non-null published_at.

        category : typing.Optional[str]
            Optional raw changelog category filter.

        page : typing.Optional[str]
            Legacy parseInt-style page value.

        page_size : typing.Optional[str]
            Legacy parseInt-style page size value.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntryListResponse
            Changelog entries with exact-count pagination.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_changelog_list(
            published="true",
            page="1",
            page_size="20",
        )
        """
        _response = self._raw_client.legacy_compatible_changelog_list(
            published=published, category=category, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def legacy_compatible_changelog_creation(
        self,
        *,
        title: str,
        slug: str,
        content: ChangelogEditorDocument,
        category: ChangelogEntryCategory,
        summary: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        cover_image_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/route.ts POST. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, normalizes the slug, inserts with the caller's Supabase token so changelog_entries RLS remains active, maps duplicate slugs to the legacy 409 body, and preserves the legacy validation and error response bodies.

        Parameters
        ----------
        title : str

        slug : str

        content : ChangelogEditorDocument

        category : ChangelogEntryCategory

        summary : typing.Optional[str]

        version : typing.Optional[str]

        cover_image_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog entry created.

        Examples
        --------
        from fern import (
            ChangelogEditorDocument,
            ChangelogEditorDocumentType,
            ChangelogEntryCategory,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_changelog_creation(
            title="title",
            slug="slug",
            content=ChangelogEditorDocument(
                type=ChangelogEditorDocumentType.DOC,
            ),
            category=ChangelogEntryCategory.FEATURE,
        )
        """
        _response = self._raw_client.legacy_compatible_changelog_creation(
            title=title,
            slug=slug,
            content=content,
            category=category,
            summary=summary,
            version=version,
            cover_image_url=cover_image_url,
            request_options=request_options,
        )
        return _response.data

    def legacy_compatible_changelog_lookup_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, validates browser Supabase auth cookies with Supabase Auth before checking root workspace manage_changelog through has_workspace_permission, falls back to published-only public reads for anonymous or unauthorized callers, requests the PostgREST singular object response used by the legacy Supabase single() call, and maps PGRST116 to the legacy 404 JSON body.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog entry row.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_changelog_lookup_by_id(
            id="id",
        )
        """
        _response = self._raw_client.legacy_compatible_changelog_lookup_by_id(id, request_options=request_options)
        return _response.data

    def legacy_compatible_changelog_update(
        self,
        id: str,
        *,
        title: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        content: typing.Optional[ChangelogEditorDocument] = OMIT,
        summary: typing.Optional[str] = OMIT,
        category: typing.Optional[ChangelogEntryCategory] = OMIT,
        version: typing.Optional[str] = OMIT,
        cover_image_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts PUT. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before updating, normalizes an updated slug, writes with the caller's Supabase token so changelog_entries RLS remains active, maps duplicate slugs to the legacy 409 body, and preserves legacy validation, not-found, and error bodies.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        title : typing.Optional[str]

        slug : typing.Optional[str]

        content : typing.Optional[ChangelogEditorDocument]

        summary : typing.Optional[str]

        category : typing.Optional[ChangelogEntryCategory]

        version : typing.Optional[str]

        cover_image_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog entry updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_changelog_update(
            id="id",
        )
        """
        _response = self._raw_client.legacy_compatible_changelog_update(
            id,
            title=title,
            slug=slug,
            content=content,
            summary=summary,
            category=category,
            version=version,
            cover_image_url=cover_image_url,
            request_options=request_options,
        )
        return _response.data

    def legacy_compatible_changelog_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogDeleteResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts DELETE. The Rust backend revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before deleting, deletes with the caller's Supabase token so changelog_entries RLS remains active, and preserves the legacy success, not-found, and error bodies.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogDeleteResponse
            Changelog entry deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_changelog_delete(
            id="id",
        )
        """
        _response = self._raw_client.legacy_compatible_changelog_delete(id, request_options=request_options)
        return _response.data

    def legacy_compatible_changelog_publish_toggle(
        self, id: str, *, is_published: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/publish/route.ts POST. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before updating, preserves the existing published_at timestamp when publishing an already-published entry, sets published_at to the current UTC timestamp for first publish, nulls it when unpublishing, and writes with the caller's Supabase token so changelog_entries RLS remains active.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        is_published : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog publish state updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_changelog_publish_toggle(
            id="id",
            is_published=True,
        )
        """
        _response = self._raw_client.legacy_compatible_changelog_publish_toggle(
            id, is_published=is_published, request_options=request_options
        )
        return _response.data

    def legacy_compatible_published_changelog_lookup_by_slug(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/slug/[slug]/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, preserves the published-only filters, requires a non-null published_at value, requests the PostgREST singular object response used by the legacy Supabase single() call, and maps PGRST116 to the legacy 404 JSON body.

        Parameters
        ----------
        slug : str
            Public changelog slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Published changelog entry row.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_published_changelog_lookup_by_slug(
            slug="slug",
        )
        """
        _response = self._raw_client.legacy_compatible_published_changelog_lookup_by_slug(
            slug, request_options=request_options
        )
        return _response.data

    def verify_a_topic_announcements_contact_email(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Migrated replacement for apps/web/src/app/api/v1/topic-announcement-verifications/[token]/route.ts GET. The Rust backend decodes the path token, hashes it with SHA-256, reads and updates `private.topic_announcement_contact_verifications` through the server-owned Supabase REST adapter, preserves the legacy public HTML response texts/statuses, and keeps the service-role/private-schema access on the server side for Cloudflare Workers deployment.

        Parameters
        ----------
        token : str
            URL-encoded public email verification token generated for a Topic Announcements contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Email address verified.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.verify_a_topic_announcements_contact_email(
            token="token",
        )
        """
        _response = self._raw_client.verify_a_topic_announcements_contact_email(token, request_options=request_options)
        return _response.data

    def list_crawler_domains(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiWsIdCrawlersDomainsResponse:
        """
        Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/domains/route.ts. Reads `crawled_urls.url` and non-skipped `crawled_url_next_urls.url` through the server-owned Supabase REST adapter, extracts valid URL hostnames, deduplicates them, and returns the sorted legacy domain list with `cached: false`.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiWsIdCrawlersDomainsResponse
            Sorted unique crawler domains.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_crawler_domains(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.list_crawler_domains(ws_id, request_options=request_options)
        return _response.data

    def list_crawled_ur_ls(
        self,
        ws_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        domain: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiWsIdCrawlersListResponse:
        """
        Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/list/route.ts. Revalidates the browser Supabase session, requires a `@tuturuuu.com` user email before server-owned admin reads, queries raw `crawled_urls` rows with the legacy domain/search filters, `created_at.desc` ordering, exact-count pagination, and returns the legacy `{ data, count }` shape without exposing service-role access to the browser. Unauthorized callers now receive an explicit 401 instead of the legacy catch-all 500.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        domain : typing.Optional[str]
            Optional crawler URL domain filter. The `all` sentinel disables this filter.

        search : typing.Optional[str]
            Optional search applied to crawler URL, markdown, and HTML fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiWsIdCrawlersListResponse
            Paginated crawled URL rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_crawled_ur_ls(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.list_crawled_ur_ls(
            ws_id, page=page, page_size=page_size, domain=domain, search=search, request_options=request_options
        )
        return _response.data

    def list_uncrawled_crawler_ur_ls(
        self,
        ws_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        domain: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiWsIdCrawlersUncrawledResponse:
        """
        Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/uncrawled/route.ts. Reads non-skipped `crawled_url_next_urls` through the server-owned Supabase REST adapter, preserves the legacy domain/search URL filters and pagination shape, removes URLs that already exist in `crawled_urls`, groups the remaining rows by `origin_id`, and returns the legacy `uncrawledUrls`, `groupedUrls`, and `pagination` payload.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        domain : typing.Optional[str]
            Optional URL substring filter. The `all` sentinel disables this filter.

        search : typing.Optional[str]
            Optional URL substring search filter.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiWsIdCrawlersUncrawledResponse
            Paginated uncrawled crawler URLs.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_uncrawled_crawler_ur_ls(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.list_uncrawled_crawler_ur_ls(
            ws_id, page=page, page_size=page_size, domain=domain, search=search, request_options=request_options
        )
        return _response.data

    def get_crawled_url_status(
        self, ws_id: str, *, url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1WorkspacesWsIdCrawlersStatusResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/crawlers/status/route.ts. Validates the required `url` query parameter, reads the exact `crawled_urls.url` row through the server-owned Supabase REST adapter, and returns the raw `crawledUrl` plus raw `crawled_url_next_urls` rows ordered by `created_at.desc`. Missing crawled URLs return `crawledUrl: null` and `relatedUrls: []`.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        url : str
            Exact crawled URL to look up.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1WorkspacesWsIdCrawlersStatusResponse
            Crawled URL status and related next URLs.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_crawled_url_status(
            ws_id="wsId",
            url="url",
        )
        """
        _response = self._raw_client.get_crawled_url_status(ws_id, url=url, request_options=request_options)
        return _response.data

    def blocked_well_known_probe_path(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/.well-known/[...slug]/route.ts. Returns the same cacheable empty 404 response used to suppress unsupported browser/tooling probes.

        Parameters
        ----------
        slug : str
            Well-known path segment or catch-all slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blocked_well_known_probe_path(
            slug="slug",
        )
        """
        _response = self._raw_client.blocked_well_known_probe_path(slug, request_options=request_options)
        return _response.data

    def blocked_well_known_probe_path_headers(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Header-only variant of the migrated cacheable empty 404 well-known response.

        Parameters
        ----------
        slug : str
            Well-known path segment or catch-all slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.blocked_well_known_probe_path_headers(
            slug="slug",
        )
        """
        _response = self._raw_client.blocked_well_known_probe_path_headers(slug, request_options=request_options)
        return _response.headers

    def legacy_browser_state_recovery_confirmation_page(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Migrated replacement for apps/web/src/app/~recover-browser-state/route.ts. Returns the same no-store HTML form used to clear cached browser state and recover from broken client sessions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Browser-state recovery confirmation HTML.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_browser_state_recovery_confirmation_page()
        """
        _response = self._raw_client.legacy_browser_state_recovery_confirmation_page(request_options=request_options)
        return _response.data

    def legacy_browser_state_recovery_reset_action(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Requires same-origin confirmation through Origin or Referer, clears browser/site data and Supabase auth cookies, then redirects to login with browserStateReset=1.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_browser_state_recovery_reset_action()
        """
        _response = self._raw_client.legacy_browser_state_recovery_reset_action(request_options=request_options)
        return _response.data

    def legacy_serwist_service_worker_decommission_route(
        self, path: GetSerwistPathRequestPath, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for apps/web/src/app/serwist/[path]/route.ts. The Rust backend owns the Cloudflare cutover route by serving a no-store service worker that unregisters the legacy Serwist registration; sw.js.map returns deterministic source-map metadata and unknown artifacts return an empty 404.

        Parameters
        ----------
        path : GetSerwistPathRequestPath
            Single Serwist artifact path segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Decommission service worker or source-map metadata.

        Examples
        --------
        from fern import FernApi, GetSerwistPathRequestPath

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_serwist_service_worker_decommission_route(
            path=GetSerwistPathRequestPath.SW_JS,
        )
        """
        _response = self._raw_client.legacy_serwist_service_worker_decommission_route(
            path, request_options=request_options
        )
        return _response.data

    def legacy_compatible_platform_health_probe(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegacyHealth:
        """
        Migrated replacement for apps/web/src/app/api/health/route.ts. Returns the same body and no-store cache behavior through the Rust backend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegacyHealth
            Legacy-compatible health response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_platform_health_probe()
        """
        _response = self._raw_client.legacy_compatible_platform_health_probe(request_options=request_options)
        return _response.data

    def root_time_tracking_grouped_session_export(
        self,
        *,
        ws_id: typing.Optional[str] = None,
        period: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeTrackingExportResponse:
        """
        Migrated replacement for apps/web/src/app/api/time-tracking/export/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token, requires a Tuturuuu root email and the root workspace, verifies workspace membership through the service-role Supabase REST adapter, preserves legacy query parsing and the 1000-row limit cap, forwards get_grouped_sessions_paginated through the caller Supabase token, and returns the legacy `{ data, pagination }` envelope. If the RPC path and JS-style recovery cannot produce rows, the backend returns the legacy empty-result shape.

        Parameters
        ----------
        ws_id : typing.Optional[str]
            Workspace UUID. The migrated route preserves the legacy root-workspace-only gate.

        period : typing.Optional[str]
            Grouping period forwarded to get_grouped_sessions_paginated.

        page : typing.Optional[int]
            Page number parsed with legacy parseInt-style coercion.

        limit : typing.Optional[int]
            Page size parsed with legacy parseInt-style coercion and capped at 1000.

        search : typing.Optional[str]
            Optional search term forwarded to the grouped sessions RPC when non-empty.

        start_date : typing.Optional[str]
            Optional start date filter forwarded to the grouped sessions RPC when non-empty.

        end_date : typing.Optional[str]
            Optional end date filter forwarded to the grouped sessions RPC when non-empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeTrackingExportResponse
            Grouped time tracking sessions and pagination metadata.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.root_time_tracking_grouped_session_export(
            period="day",
        )
        """
        _response = self._raw_client.root_time_tracking_grouped_session_export(
            ws_id=ws_id,
            period=period,
            page=page,
            limit=limit,
            search=search,
            start_date=start_date,
            end_date=end_date,
            request_options=request_options,
        )
        return _response.data

    def discord_daily_report_cron_proxy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for apps/web/src/app/api/cron/discord/daily-report/route.ts. Requires the cron bearer token, then proxies a POST request to DISCORD_APP_DEPLOYMENT_URL/daily-report with Content-Type application/json and the same bearer token. The Rust backend preserves upstream JSON body and status passthrough, and returns the legacy invalid-JSON fallback when the Discord app response is not JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Discord app JSON response passthrough.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.discord_daily_report_cron_proxy()
        """
        _response = self._raw_client.discord_daily_report_cron_proxy(request_options=request_options)
        return _response.data

    def discord_wol_daily_reminder_cron_proxy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for apps/web/src/app/api/cron/discord/wol/daily/remind/route.ts. Requires the cron bearer token, then proxies a POST request to DISCORD_APP_DEPLOYMENT_URL/wol-reminder with Content-Type application/json and the same bearer token. The Rust backend preserves upstream JSON body and status passthrough, and returns the legacy invalid-JSON fallback when the Discord app response is not JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Discord app JSON response passthrough.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.discord_wol_daily_reminder_cron_proxy()
        """
        _response = self._raw_client.discord_wol_daily_reminder_cron_proxy(request_options=request_options)
        return _response.data

    def legacy_compatible_mock_calendar_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CalendarMockResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/calendar/mock/route.ts. Returns the same deterministic mock calendar payload through the Rust backend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalendarMockResponse
            Deterministic mock calendar events.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_mock_calendar_events()
        """
        _response = self._raw_client.legacy_compatible_mock_calendar_events(request_options=request_options)
        return _response.data

    def public_otp_availability_settings(
        self,
        *,
        client: GetApiV1AuthOtpSettingsRequestClient,
        platform: typing.Optional[GetApiV1AuthOtpSettingsRequestPlatform] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OtpSettingsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/auth/otp/settings/route.ts. Validates the public client/platform query, reads WEB_OTP_ENABLED for web and tulearn clients, reads mobile OTP policy for mobile clients, preserves legacy wildcard CORS headers, fails open for non-mobile config failures, and fails closed for mobile policy failures.

        Parameters
        ----------
        client : GetApiV1AuthOtpSettingsRequestClient

        platform : typing.Optional[GetApiV1AuthOtpSettingsRequestPlatform]
            Required when client is mobile.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OtpSettingsResponse
            OTP availability for the requested public client.

        Examples
        --------
        from fern import FernApi, GetApiV1AuthOtpSettingsRequestClient

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.public_otp_availability_settings(
            client=GetApiV1AuthOtpSettingsRequestClient.WEB,
        )
        """
        _response = self._raw_client.public_otp_availability_settings(
            client=client, platform=platform, request_options=request_options
        )
        return _response.data

    def legacy_compatible_abuse_intelligence_snapshot(
        self,
        *,
        limit: typing.Optional[int] = None,
        signal_limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureAbuseIntelligenceResponse:
        """
        Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/abuse-intelligence/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires root workspace view_infrastructure through the shared workspace permission helper, reads reputation subjects, activity signals, and step-up challenges through caller-token Supabase REST, reads active trust overrides through the service-role Supabase REST adapter, and preserves the legacy summary, topRiskySubjects sorting, limit/signalLimit parseInt-style caps, and auth/error bodies. POST remains legacy-owned until trust override mutations move behind Rust.

        Parameters
        ----------
        limit : typing.Optional[int]
            Legacy parseInt-style reputation subject limit; values below 1 fall back to 100 and values above 250 cap at 250.

        signal_limit : typing.Optional[int]
            Legacy parseInt-style activity signal limit; values below 1 fall back to 100 and values above 250 cap at 250.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureAbuseIntelligenceResponse
            Abuse reputation subjects, activity signals, step-up challenges, active trust overrides, and derived summary data.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_abuse_intelligence_snapshot()
        """
        _response = self._raw_client.legacy_compatible_abuse_intelligence_snapshot(
            limit=limit, signal_limit=signal_limit, request_options=request_options
        )
        return _response.data

    def legacy_compatible_abuse_event_list(
        self,
        *,
        ip: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        success: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureAbuseEventsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/abuse-events/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, queries abuse_events with the caller token so RLS remains active, and preserves the legacy ip/type/success filters, page/pageSize parseInt-style range behavior, exact-count pagination, raw row list response shape, and auth/error bodies.

        Parameters
        ----------
        ip : typing.Optional[str]
            Optional substring filter for `ip_address`.

        type : typing.Optional[str]
            Optional exact filter for `event_type`.

        success : typing.Optional[str]
            Optional legacy boolean string filter; only `true` maps to true, every other present value maps to false.

        page : typing.Optional[int]
            Legacy parseInt-style one-based page number.

        page_size : typing.Optional[int]
            Legacy parseInt-style page size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureAbuseEventsResponse
            Raw abuse event rows plus the legacy pagination envelope.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_abuse_event_list()
        """
        _response = self._raw_client.legacy_compatible_abuse_event_list(
            ip=ip, type=type, success=success, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def legacy_compatible_blocked_ip_list(
        self,
        *,
        status: typing.Optional[str] = None,
        ip: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureBlockedIpsResponse:
        """
        Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/blocked-ips/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, queries blocked_ips with the legacy unblocked_by_user embed and caller token so RLS remains active, and preserves the legacy status/ip filters, page/pageSize parseInt-style range behavior, exact-count pagination, raw row list response shape, and auth/error bodies. POST and DELETE remain legacy-owned until Redis cache mutation parity moves to Rust.

        Parameters
        ----------
        status : typing.Optional[str]
            Optional blocked IP status filter; `all` disables the status filter.

        ip : typing.Optional[str]
            Optional substring filter for `ip_address`.

        page : typing.Optional[int]
            Legacy parseInt-style one-based page number.

        page_size : typing.Optional[int]
            Legacy parseInt-style page size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureBlockedIpsResponse
            Raw blocked IP rows plus the legacy pagination envelope.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_blocked_ip_list()
        """
        _response = self._raw_client.legacy_compatible_blocked_ip_list(
            status=status, ip=ip, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def legacy_compatible_active_suspension_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/suspensions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires the root workspace manage_workspace_roles permission through has_workspace_permission with the caller token, reads active user_suspensions rows through the service-role Supabase REST adapter, and returns the legacy raw row array. POST remains legacy-owned until suspension mutations move to Rust.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Raw active suspension rows ordered by suspended_at descending.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_active_suspension_list()
        """
        _response = self._raw_client.legacy_compatible_active_suspension_list(request_options=request_options)
        return _response.data

    def legacy_compatible_email_blacklist_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/email-blacklist/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, and returns the raw email_blacklist rows ordered by created_at descending.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Raw email blacklist rows ordered by newest first.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_email_blacklist_list()
        """
        _response = self._raw_client.legacy_compatible_email_blacklist_list(request_options=request_options)
        return _response.data

    def legacy_compatible_email_blacklist_creation(
        self,
        *,
        entry_type: PostApiV1InfrastructureEmailBlacklistRequestEntryType,
        value: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for the POST export in apps/web/src/app/api/v1/infrastructure/email-blacklist/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Forbidden body, validates the legacy Zod-shaped entry_type/value/reason payload, preserves the shared email/domain blacklist regex behavior, inserts email_blacklist rows with added_by_user_id from the revalidated caller, writes with the caller token so RLS remains active, maps PostgREST 23505 duplicates to 409, and returns the inserted row with status 201.

        Parameters
        ----------
        entry_type : PostApiV1InfrastructureEmailBlacklistRequestEntryType

        value : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Raw inserted email blacklist row.

        Examples
        --------
        from fern import FernApi, PostApiV1InfrastructureEmailBlacklistRequestEntryType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_email_blacklist_creation(
            entry_type=PostApiV1InfrastructureEmailBlacklistRequestEntryType.EMAIL,
            value="value",
        )
        """
        _response = self._raw_client.legacy_compatible_email_blacklist_creation(
            entry_type=entry_type, value=value, reason=reason, request_options=request_options
        )
        return _response.data

    def legacy_compatible_email_blacklist_detail(
        self, entry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy detail-route root workspace gate quirk where non-root authenticated callers receive 401, reads the singular email_blacklist row with caller-token Supabase REST, and maps PostgREST PGRST116 to the legacy 404 body.

        Parameters
        ----------
        entry_id : str
            Email blacklist row identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Raw email blacklist row.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_email_blacklist_detail(
            entry_id="entryId",
        )
        """
        _response = self._raw_client.legacy_compatible_email_blacklist_detail(entry_id, request_options=request_options)
        return _response.data

    def legacy_compatible_email_blacklist_detail_update(
        self,
        entry_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy detail-route root workspace gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Unauthorized body, validates the legacy Zod-shaped optional reason payload, prefetches the singular email_blacklist row before updating, maps prefetch misses and errors to the legacy not-found body, updates with the caller token so RLS remains active, and returns the updated raw row.

        Parameters
        ----------
        entry_id : str
            Email blacklist row identifier.

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Raw updated email blacklist row.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_email_blacklist_detail_update(
            entry_id="entryId",
        )
        """
        _response = self._raw_client.legacy_compatible_email_blacklist_detail_update(
            entry_id, reason=reason, request_options=request_options
        )
        return _response.data

    def legacy_compatible_email_blacklist_detail_deletion(
        self, entry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse:
        """
        Migrated replacement for the DELETE export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Unauthorized body, prefetches the singular email_blacklist row with caller-token Supabase REST, maps prefetch misses and errors to the legacy not-found body, and deletes the row with the caller token.

        Parameters
        ----------
        entry_id : str
            Email blacklist row identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse
            Email blacklist row was deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_email_blacklist_detail_deletion(
            entry_id="entryId",
        )
        """
        _response = self._raw_client.legacy_compatible_email_blacklist_detail_deletion(
            entry_id, request_options=request_options
        )
        return _response.data

    def legacy_compatible_invoice_promotion_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bill-coupons/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy finance_invoices inner select and finance_invoices.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Finance invoice promotion rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_invoice_promotion_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_invoice_promotion_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_invoice_product_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bill-packages/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy finance_invoices inner select and finance_invoices.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Finance invoice product rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_invoice_product_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_invoice_product_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_class_attendance_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-attendance/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups!user_group_attendance_group_id_fkey inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group attendance rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_class_attendance_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_class_attendance_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_class_member_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-members/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups!workspace_user_roles_users_role_id_fkey inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace user group membership rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_class_member_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_class_member_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_class_package_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-packages/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group linked product rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_class_package_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_class_package_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_class_score_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-scores/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_users!user_indicators_user_id_fkey inner select and workspace_users.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User indicator rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_class_score_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_class_score_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_package_stock_change_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/package-stock-changes/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_products!product_id inner select and workspace_products.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Product stock change rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_package_stock_change_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_package_stock_change_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_student_feedback_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/student-feedbacks/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_users!user_feedbacks_user_id_fkey inner select and workspace_users.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User feedback rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_student_feedback_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_student_feedback_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_user_monthly_report_log_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-monthly-report-logs/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.external_user_monthly_report_logs_workspace_view through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User monthly report log rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_user_monthly_report_log_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_user_monthly_report_log_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_workspace_promotion_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/coupons/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.workspace_promotions through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace promotion rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_workspace_promotion_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_workspace_promotion_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_user_promotion_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-coupons/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.workspace_promotions to scope promotion ids, returns an empty `{ data, count }` page when the workspace has no promotions, reads private.user_linked_promotions through the server-owned Supabase REST adapter, reattaches the legacy `workspace_promotions: { ws_id }` relation object to each linked row, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User linked promotion rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_user_promotion_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_user_promotion_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_user_monthly_report_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-monthly-reports/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.external_user_monthly_reports_workspace_view through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User monthly report rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_user_monthly_report_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_user_monthly_report_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_finance_invoice_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bills/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so finance_invoices row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Finance invoice rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_finance_invoice_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_finance_invoice_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_class_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/classes/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so workspace_user_groups row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace user group rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_class_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_class_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_lesson_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/lessons/route.ts. The Rust backend preserves the legacy no-auth service-role export contract, reads private.user_group_posts with the workspace_user_groups inner ws_id filter, and preserves the required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group post rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_lesson_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_lesson_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_protected_mobile_version_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MobileVersionPolicies:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/mobile-versions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, reads the fixed root workspace mobile policy config IDs through the server-owned Supabase REST adapter, validates the same policy invariants as the legacy helper, and returns the legacy admin policy snapshot. PUT is also Rust-owned for policy writes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MobileVersionPolicies
            Current mobile version policy snapshot.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_mobile_version_policies()
        """
        _response = self._raw_client.legacy_compatible_protected_mobile_version_policies(
            request_options=request_options
        )
        return _response.data

    def legacy_compatible_protected_mobile_version_policy_write(
        self,
        *,
        ios: MobilePlatformVersionPolicyUpdate,
        android: MobilePlatformVersionPolicyUpdate,
        web_otp_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MobileVersionPoliciesUpdateResponse:
        """
        Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/mobile-versions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, validates and normalizes the legacy mobile policy payload, upserts the nine root workspace policy config rows through the server-owned Supabase REST adapter, and returns the legacy success, invalid body, invalid policy, and save failure bodies.

        Parameters
        ----------
        ios : MobilePlatformVersionPolicyUpdate

        android : MobilePlatformVersionPolicyUpdate

        web_otp_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MobileVersionPoliciesUpdateResponse
            Mobile version policies were saved.

        Examples
        --------
        from fern import FernApi, MobilePlatformVersionPolicyUpdate

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_mobile_version_policy_write(
            ios=MobilePlatformVersionPolicyUpdate(),
            android=MobilePlatformVersionPolicyUpdate(),
        )
        """
        _response = self._raw_client.legacy_compatible_protected_mobile_version_policy_write(
            ios=ios, android=android, web_otp_enabled=web_otp_enabled, request_options=request_options
        )
        return _response.data

    def legacy_compatible_package_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/packages/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_inventory workspace permission through the shared workspace permission resolver, reads workspace_products through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace product rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_package_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_package_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_inventory_product_price_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-prices/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_products through the service-role Supabase REST adapter with the workspace_products inner workspace filter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Inventory product rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_inventory_product_price_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_inventory_product_price_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_inventory_unit_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-units/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_units through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Inventory unit rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_inventory_unit_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_inventory_unit_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_warehouse_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/warehouses/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_warehouses through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Warehouse rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_warehouse_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_warehouse_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_product_category_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-categories/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so product_categories row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Product category rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_product_category_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_product_category_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_role_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/roles/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so workspace_user_groups row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace user group rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_role_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_role_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_score_name_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/score-names/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so user_group_metrics row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group metric rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_score_name_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_score_name_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_transaction_category_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/transaction-categories/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so transaction_categories row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Transaction category rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_transaction_category_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_transaction_category_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_protected_timezone_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TimezoneRow]:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/timezones/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, reads private.timezones through the server-owned private-schema Supabase REST adapter, preserves value ordering, and returns the legacy raw timezone row array.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TimezoneRow]
            Timezone rows ordered by value.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_timezone_list()
        """
        _response = self._raw_client.legacy_compatible_protected_timezone_list(request_options=request_options)
        return _response.data

    def legacy_compatible_protected_timezone_creation(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        abbr: typing.Optional[str] = OMIT,
        offset: typing.Optional[float] = OMIT,
        isdst: typing.Optional[bool] = OMIT,
        text: typing.Optional[str] = OMIT,
        utc: typing.Optional[TimezoneCreateRequestUtc] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimezonesMessage:
        """
        Migrated replacement for the POST export in apps/web/src/app/api/v1/infrastructure/timezones/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, normalizes the legacy writable timezone fields, omits missing or null IDs so the database default generates a UUID, inserts private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and create failure bodies.

        Parameters
        ----------
        id : typing.Optional[str]
            Optional timezone UUID. Missing or null values use the database UUID default.

        value : typing.Optional[str]

        abbr : typing.Optional[str]

        offset : typing.Optional[float]

        isdst : typing.Optional[bool]

        text : typing.Optional[str]

        utc : typing.Optional[TimezoneCreateRequestUtc]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimezonesMessage
            Timezone was created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_timezone_creation()
        """
        _response = self._raw_client.legacy_compatible_protected_timezone_creation(
            id=id,
            value=value,
            abbr=abbr,
            offset=offset,
            isdst=isdst,
            text=text,
            utc=utc,
            request_options=request_options,
        )
        return _response.data

    def legacy_compatible_protected_timezone_update(
        self,
        timezone_id: str,
        *,
        value: typing.Optional[str] = OMIT,
        abbr: typing.Optional[str] = OMIT,
        offset: typing.Optional[float] = OMIT,
        isdst: typing.Optional[bool] = OMIT,
        text: typing.Optional[str] = OMIT,
        utc: typing.Optional[TimezoneWriteRequestUtc] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimezonesMessage:
        """
        Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/timezones/[timezoneId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, normalizes the legacy writable timezone fields, patches private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and update failure bodies.

        Parameters
        ----------
        timezone_id : str

        value : typing.Optional[str]

        abbr : typing.Optional[str]

        offset : typing.Optional[float]

        isdst : typing.Optional[bool]

        text : typing.Optional[str]

        utc : typing.Optional[TimezoneWriteRequestUtc]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimezonesMessage
            Timezone was updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_timezone_update(
            timezone_id="timezoneId",
        )
        """
        _response = self._raw_client.legacy_compatible_protected_timezone_update(
            timezone_id,
            value=value,
            abbr=abbr,
            offset=offset,
            isdst=isdst,
            text=text,
            utc=utc,
            request_options=request_options,
        )
        return _response.data

    def legacy_compatible_protected_timezone_deletion(
        self, timezone_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TimezonesMessage:
        """
        Migrated replacement for the DELETE export in apps/web/src/app/api/v1/infrastructure/timezones/[timezoneId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, deletes private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and delete failure bodies.

        Parameters
        ----------
        timezone_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimezonesMessage
            Timezone was deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_protected_timezone_deletion(
            timezone_id="timezoneId",
        )
        """
        _response = self._raw_client.legacy_compatible_protected_timezone_deletion(
            timezone_id, request_options=request_options
        )
        return _response.data

    def legacy_compatible_payment_method_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/payment-methods/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_transactions workspace permission through the shared workspace permission resolver, reads private.workspace_wallets through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace wallet rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_payment_method_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_payment_method_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_wallet_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/wallets/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_transactions workspace permission through the shared workspace permission resolver, reads private.workspace_wallets through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace wallet rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_wallet_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_wallet_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_wallet_transaction_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/wallet-transactions/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to the get_wallet_transactions_with_permissions RPC with the legacy p_ws_id, p_limit, p_offset, p_order_by=taken_at, p_order_direction=DESC, and p_include_count=true payload, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset behavior, raw RPC row list, first-row total_count extraction, and legacy error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Wallet transaction RPC rows plus total count from the first row total_count field.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_wallet_transaction_export_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_wallet_transaction_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_workspace_user_status_change_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserStatusChangesResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-status-changes/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to Supabase REST so workspace_user_status_changes row-level security remains active, preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body. The server-owned service-role credential is used only as the PostgREST apikey and is never exposed to browsers.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter workspace_user_status_changes rows.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserStatusChangesResponse
            Workspace user status change rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_workspace_user_status_change_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_workspace_user_status_change_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def legacy_compatible_workspace_users_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceUsersResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/users/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to Supabase REST so workspace_users row-level security remains active, preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body. The server-owned service-role credential is used only as the PostgREST apikey and is never exposed to browsers.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter workspace_users rows.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceUsersResponse
            Workspace user rows and exact total count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_workspace_users_list(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.legacy_compatible_workspace_users_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def mobile_version_policy_check(
        self,
        *,
        platform: GetApiV1MobileVersionCheckRequestPlatform,
        version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MobileVersionCheck:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/mobile/version-check/route.ts. This public endpoint validates platform/version query parameters, reads the fixed root workspace mobile policy config IDs through the server-owned Supabase REST adapter, and returns the legacy mobile update recommendation payload with wildcard CORS headers.

        Parameters
        ----------
        platform : GetApiV1MobileVersionCheckRequestPlatform

        version : str
            Strict x.y.z semantic version without prerelease or build metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MobileVersionCheck
            Mobile version policy evaluation.

        Examples
        --------
        from fern import FernApi, GetApiV1MobileVersionCheckRequestPlatform

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobile_version_policy_check(
            platform=GetApiV1MobileVersionCheckRequestPlatform.IOS,
            version="version",
        )
        """
        _response = self._raw_client.mobile_version_policy_check(
            platform=platform, version=version, request_options=request_options
        )
        return _response.data

    def legacy_compatible_vietnamese_holiday_list(
        self, *, year: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VietnameseHoliday]:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/route.ts GET. The Rust backend reads Vietnamese holiday rows through the server-owned Supabase REST adapter, preserves the optional parseInt-style year filter, and orders rows by date ascending.

        Parameters
        ----------
        year : typing.Optional[str]
            Optional calendar year filter. The legacy route used JavaScript parseInt behavior, so numeric prefixes such as 2026abc still filter year 2026.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VietnameseHoliday]
            Ordered holiday rows.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_vietnamese_holiday_list()
        """
        _response = self._raw_client.legacy_compatible_vietnamese_holiday_list(
            year=year, request_options=request_options
        )
        return _response.data

    def legacy_compatible_vietnamese_holiday_create(
        self, *, date: str, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VietnameseHoliday:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/route.ts POST. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, preserves the holiday date/name validation and duplicate-date response, and inserts with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.

        Parameters
        ----------
        date : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VietnameseHoliday
            Holiday row created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_vietnamese_holiday_create(
            date="2026-01-01",
            name="New Year",
        )
        """
        _response = self._raw_client.legacy_compatible_vietnamese_holiday_create(
            date=date, name=name, request_options=request_options
        )
        return _response.data

    def legacy_compatible_vietnamese_holiday_bulk_import(
        self,
        *,
        holidays: typing.Sequence[HolidayBulkImportItem],
        replace_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HolidayBulkImportResponse:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/bulk/route.ts POST. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, validates 1-100 holiday date/name rows and the optional replaceExisting flag, deletes existing holidays for affected years when requested, then upserts with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.

        Parameters
        ----------
        holidays : typing.Sequence[HolidayBulkImportItem]

        replace_existing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayBulkImportResponse
            Holiday rows were imported.

        Examples
        --------
        from fern import FernApi, HolidayBulkImportItem

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_vietnamese_holiday_bulk_import(
            holidays=[
                HolidayBulkImportItem(
                    date="2026-01-01",
                    name="New Year",
                )
            ],
        )
        """
        _response = self._raw_client.legacy_compatible_vietnamese_holiday_bulk_import(
            holidays=holidays, replace_existing=replace_existing, request_options=request_options
        )
        return _response.data

    def legacy_compatible_vietnamese_holiday_update(
        self,
        holiday_id: str,
        *,
        date: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VietnameseHoliday:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/[holidayId]/route.ts PUT. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, validates optional date/name updates, checks row existence and duplicate-date conflicts, and updates with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.

        Parameters
        ----------
        holiday_id : str
            Vietnamese holiday row id.

        date : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VietnameseHoliday
            Holiday row updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_vietnamese_holiday_update(
            holiday_id="holidayId",
        )
        """
        _response = self._raw_client.legacy_compatible_vietnamese_holiday_update(
            holiday_id, date=date, name=name, request_options=request_options
        )
        return _response.data

    def legacy_compatible_vietnamese_holiday_delete(
        self, holiday_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HolidayDeleteResponse:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/[holidayId]/route.ts DELETE. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, and deletes with the caller's Supabase token so vietnamese_holidays RLS stays active. A successful Supabase delete preserves the satellite response even when no row matched.

        Parameters
        ----------
        holiday_id : str
            Vietnamese holiday row id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayDeleteResponse
            Holiday delete request succeeded.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_vietnamese_holiday_delete(
            holiday_id="holidayId",
        )
        """
        _response = self._raw_client.legacy_compatible_vietnamese_holiday_delete(
            holiday_id, request_options=request_options
        )
        return _response.data

    def disabled_grouped_score_names_infrastructure_migration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/migrate/grouped-score-names/route.ts. The legacy migration is no longer available because the backing user_group_indicators table was removed; the Rust route preserves the development-only guard and disabled 410 response.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_grouped_score_names_infrastructure_migration()
        """
        _response = self._raw_client.disabled_grouped_score_names_infrastructure_migration(
            request_options=request_options
        )
        return _response.data

    def disabled_infrastructure_batch_migration_read(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported GET. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-fetch behavior.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_infrastructure_batch_migration_read(
            migration="migration",
        )
        """
        _response = self._raw_client.disabled_infrastructure_batch_migration_read(
            migration, request_options=request_options
        )
        return _response.data

    def disabled_infrastructure_batch_migration_action(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported POST. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving one-off admin migration actions.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_infrastructure_batch_migration_action(
            migration="migration",
        )
        """
        _response = self._raw_client.disabled_infrastructure_batch_migration_action(
            migration, request_options=request_options
        )
        return _response.data

    def disabled_infrastructure_batch_migration_write(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported PUT. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-upsert behavior.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_infrastructure_batch_migration_write(
            migration="migration",
        )
        """
        _response = self._raw_client.disabled_infrastructure_batch_migration_write(
            migration, request_options=request_options
        )
        return _response.data

    def disabled_infrastructure_batch_migration_patch(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported PATCH. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-update behavior.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_infrastructure_batch_migration_patch(
            migration="migration",
        )
        """
        _response = self._raw_client.disabled_infrastructure_batch_migration_patch(
            migration, request_options=request_options
        )
        return _response.data

    def disabled_workspace_product_category_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/products/categories/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_product_category_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_product_category_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    def disabled_workspace_product_unit_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/products/units/migrate/route.ts. The legacy private inventory write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_product_unit_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_product_unit_migration(ws_id, request_options=request_options)
        return _response.data

    def disabled_workspace_transaction_category_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/transactions/categories/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_transaction_category_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_transaction_category_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    def disabled_workspace_user_indicator_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/users/indicators/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_user_indicator_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_user_indicator_migration(ws_id, request_options=request_options)
        return _response.data

    def disabled_workspace_user_indicator_group_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/users/indicators/groups/migrate/route.ts. The legacy private RPC write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_user_indicator_group_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_user_indicator_group_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    def disabled_workspace_wallet_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/wallets/migrate/route.ts. The legacy private wallet write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_wallet_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_wallet_migration(ws_id, request_options=request_options)
        return _response.data

    def disabled_workspace_wallet_transaction_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/wallets/transactions/migrate/route.ts. The legacy finance write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disabled_workspace_wallet_transaction_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.disabled_workspace_wallet_transaction_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    def retired_workspace_encryption_migration_status(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/encryption/migrate/route.ts. The legacy admin calendar-event encryption status reader is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_workspace_encryption_migration_status(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.retired_workspace_encryption_migration_status(
            ws_id, request_options=request_options
        )
        return _response.data

    def retired_workspace_encryption_event_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/encryption/migrate/route.ts. The legacy admin calendar-event encryption mutation is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_workspace_encryption_event_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.retired_workspace_encryption_event_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    def retired_workspace_storage_provider_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/storage/migrate/route.ts. The legacy provider-to-provider storage migration mutation is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_workspace_storage_provider_migration(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.retired_workspace_storage_provider_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    def retired_workspace_api_key_migration_export(
        self, ws_id: str, module: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v2/workspaces/[wsId]/migrate/[module]/route.ts. The legacy broad Supabase admin export reader is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier.

        module : str
            Legacy migration export module slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retired_workspace_api_key_migration_export(
            ws_id="wsId",
            module="module",
        )
        """
        _response = self._raw_client.retired_workspace_api_key_migration_export(
            ws_id, module, request_options=request_options
        )
        return _response.data

    def legacy_compatible_user_field_type_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserFieldTypes:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/users/fields/types/route.ts. The effective legacy behavior is a deterministic static list, so the Rust route returns the same ordered payload without opening a Supabase admin client.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserFieldTypes
            Ordered user field type identifiers.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_user_field_type_list()
        """
        _response = self._raw_client.legacy_compatible_user_field_type_list(request_options=request_options)
        return _response.data

    def legacy_compatible_devbox_cache_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevboxCacheListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/devboxes/cache/route.ts GET. The Rust backend accepts Tuturuuu CLI app-session Bearer tokens targeting platform with both internal-app:session and cli:access scopes, or browser/non-app-session Supabase credentials revalidated with Supabase Auth. Callers must be root workspace MEMBERs. The route currently preserves the legacy empty cache list body while other devbox mutation routes remain legacy-owned.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevboxCacheListResponse
            Devbox cache entries visible to the caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_devbox_cache_list()
        """
        _response = self._raw_client.legacy_compatible_devbox_cache_list(request_options=request_options)
        return _response.data

    def legacy_compatible_devbox_cache_prune_request(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevboxCachePruneResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/devboxes/cache/prune/route.ts POST. The Rust backend uses the same auth boundary as the cache list route: platform CLI app-session Bearer tokens with cli:access, or browser/non-app-session Supabase credentials revalidated with Supabase Auth, followed by a root workspace MEMBER check. The current legacy behavior only acknowledges the prune request and does not mutate private devbox tables.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevboxCachePruneResponse
            Devbox cache prune request was accepted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.legacy_compatible_devbox_cache_prune_request()
        """
        _response = self._raw_client.legacy_compatible_devbox_cache_prune_request(request_options=request_options)
        return _response.data

    def current_user_default_workspace(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[CurrentUserDefaultWorkspaceResponse]:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/default-workspace/route.ts GET. The Rust backend accepts current-user app-session tokens or revalidated browser Supabase sessions, reads the authenticated user's default workspace through Supabase REST, falls back to the personal workspace when the saved default is missing or inaccessible, and preserves the legacy read-side fallback that returns null when workspace data cannot be resolved.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[CurrentUserDefaultWorkspaceResponse]
            The current user's default or personal workspace, or null when none can be resolved.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_default_workspace()
        """
        _response = self._raw_client.current_user_default_workspace(request_options=request_options)
        return _response.data

    def update_current_user_default_workspace(
        self, *, workspace_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserDefaultWorkspacePatchResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/default-workspace/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, accepts `{ workspaceId: uuid | null }`, verifies workspace membership before setting a UUID, clears the default workspace when the value is null, and writes user_private_details with the caller token so RLS stays active.

        Parameters
        ----------
        workspace_id : typing.Optional[str]
            Set a workspace UUID that the caller belongs to, or null to clear the saved default workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserDefaultWorkspacePatchResponse
            Default workspace updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_current_user_default_workspace()
        """
        _response = self._raw_client.update_current_user_default_workspace(
            workspace_id=workspace_id, request_options=request_options
        )
        return _response.data

    def current_user_calendar_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserCalendarSettings:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/calendar-settings/route.ts GET. The Rust backend accepts calendar app-session tokens or revalidated browser Supabase sessions, reads timezone, first_day_of_week, and time_format from user_private_details, defaults missing values to `auto`, and preserves the legacy private success cache directive.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserCalendarSettings
            Calendar settings for the authenticated caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_calendar_settings()
        """
        _response = self._raw_client.current_user_calendar_settings(request_options=request_options)
        return _response.data

    def update_current_user_calendar_settings(
        self,
        *,
        timezone: typing.Optional[str] = OMIT,
        first_day_of_week: typing.Optional[CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek] = OMIT,
        time_format: typing.Optional[CurrentUserCalendarSettingsPatchRequestTimeFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CurrentUserCalendarSettings:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/calendar-settings/route.ts PATCH. The Rust backend accepts calendar app-session tokens or revalidated browser Supabase sessions, validates the legacy timezone, first_day_of_week, and time_format payload fields, ignores unknown fields, updates only the authenticated user's user_private_details row, and returns the selected calendar settings with missing values defaulted to `auto`.

        Parameters
        ----------
        timezone : typing.Optional[str]

        first_day_of_week : typing.Optional[CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek]

        time_format : typing.Optional[CurrentUserCalendarSettingsPatchRequestTimeFormat]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserCalendarSettings
            Updated calendar settings for the authenticated caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_current_user_calendar_settings()
        """
        _response = self._raw_client.update_current_user_calendar_settings(
            timezone=timezone,
            first_day_of_week=first_day_of_week,
            time_format=time_format,
            request_options=request_options,
        )
        return _response.data

    def current_user_linked_identities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserIdentitiesResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/identities/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, intentionally ignores Tuturuuu app-session tokens, extracts the Auth JS-compatible `identities` array from the revalidated Supabase user JSON, and returns the legacy `{ identities, canUnlink }` payload with the private cache directive.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserIdentitiesResponse
            Linked Supabase Auth identities for the current user.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_linked_identities()
        """
        _response = self._raw_client.current_user_linked_identities(request_options=request_options)
        return _response.data

    def update_current_user_full_name(
        self, *, full_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserFullNamePatchMessage:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/full-name/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, requires a JSON full_name string whose trimmed length is 1 to 100 UTF-16 code units, and upserts user_private_details with user_id fixed to the authenticated user through Supabase REST using the caller token.

        Parameters
        ----------
        full_name : str
            The Rust route trims this value before validating and persisting it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserFullNamePatchMessage
            Full name updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_current_user_full_name(
            full_name="Ada Lovelace",
        )
        """
        _response = self._raw_client.update_current_user_full_name(full_name=full_name, request_options=request_options)
        return _response.data

    def current_user_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> CurrentUserProfile:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/profile/route.ts. The Rust backend verifies Tuturuuu app-session JWTs in native and Cloudflare Worker runtimes, then reads users and user_private_details through the server-owned Supabase REST adapter with the service-role key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserProfile
            Token-derived current user profile preview.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.current_user_profile()
        """
        _response = self._raw_client.current_user_profile(request_options=request_options)
        return _response.data

    def update_current_user_profile(
        self,
        *,
        display_name: typing.Optional[str] = OMIT,
        bio: typing.Optional[str] = OMIT,
        avatar_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileUpdateResponse:
        """
        Migrated profile mutation. Authenticates the same app-session sources as GET, enforces same-origin confirmation for cookie-authenticated mutations, validates the legacy display_name/bio/avatar_url JSON shape, and updates the users row through the server-owned Supabase REST adapter.

        Parameters
        ----------
        display_name : typing.Optional[str]

        bio : typing.Optional[str]

        avatar_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileUpdateResponse
            Profile updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_current_user_profile()
        """
        _response = self._raw_client.update_current_user_profile(
            display_name=display_name, bio=bio, avatar_url=avatar_url, request_options=request_options
        )
        return _response.data

    def create_support_inquiry(
        self,
        *,
        name: str,
        email: str,
        type: CreateSupportInquiryRequestType,
        product: CreateSupportInquiryRequestProduct,
        subject: str,
        message: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSupportInquiryResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inquiries/route.ts. The Rust backend verifies Tuturuuu app-session JWTs, enforces same-origin confirmation for cookie-authenticated mutations, validates the legacy inquiry JSON shape and field limits, then inserts support_inquiries with creator_id from the resolved app-session user through the server-owned Supabase REST adapter.

        Parameters
        ----------
        name : str

        email : str

        type : CreateSupportInquiryRequestType

        product : CreateSupportInquiryRequestProduct

        subject : str

        message : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSupportInquiryResponse
            Support inquiry created.

        Examples
        --------
        from fern import (
            CreateSupportInquiryRequestProduct,
            CreateSupportInquiryRequestType,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.create_support_inquiry(
            name="name",
            email="email",
            type=CreateSupportInquiryRequestType.BUG,
            product=CreateSupportInquiryRequestProduct.WEB,
            subject="subject",
            message="message",
        )
        """
        _response = self._raw_client.create_support_inquiry(
            name=name,
            email=email,
            type=type,
            product=product,
            subject=subject,
            message=message,
            request_options=request_options,
        )
        return _response.data

    def update_support_inquiry_flags(
        self,
        id: str,
        *,
        is_read: typing.Optional[bool] = OMIT,
        is_resolved: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSupportInquiryResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inquiries/[id]/route.ts. The Rust backend validates the legacy `is_read` and `is_resolved` boolean update payload, revalidates the browser Supabase session, requires a Tuturuuu or XWF email domain, and updates support_inquiries through the server-owned Supabase REST adapter with service-role authority.

        Parameters
        ----------
        id : str
            Support inquiry identifier.

        is_read : typing.Optional[bool]

        is_resolved : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSupportInquiryResponse
            Support inquiry updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_support_inquiry_flags(
            id="id",
        )
        """
        _response = self._raw_client.update_support_inquiry_flags(
            id, is_read=is_read, is_resolved=is_resolved, request_options=request_options
        )
        return _response.data

    def set_locale_preference_cookie(
        self,
        *,
        locale: PostApiV1InfrastructureLanguagesRequestLocale,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreferenceSuccess:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/languages/route.ts. Preserves legacy validation responses and sets NEXT_LOCALE for supported locales.

        Parameters
        ----------
        locale : PostApiV1InfrastructureLanguagesRequestLocale

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Locale cookie was set.

        Examples
        --------
        from fern import FernApi, PostApiV1InfrastructureLanguagesRequestLocale

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.set_locale_preference_cookie(
            locale=PostApiV1InfrastructureLanguagesRequestLocale.EN,
        )
        """
        _response = self._raw_client.set_locale_preference_cookie(locale=locale, request_options=request_options)
        return _response.data

    def clear_locale_preference_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Locale cookie was cleared.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clear_locale_preference_cookie()
        """
        _response = self._raw_client.clear_locale_preference_cookie(request_options=request_options)
        return _response.data

    def set_sidebar_collapsed_preference_cookie(
        self, *, collapsed: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/sidebar/route.ts. Preserves the legacy permissive JSON value behavior for sidebar-collapsed.

        Parameters
        ----------
        collapsed : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar collapsed cookie was set.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.set_sidebar_collapsed_preference_cookie(
            collapsed={"key": "value"},
        )
        """
        _response = self._raw_client.set_sidebar_collapsed_preference_cookie(
            collapsed=collapsed, request_options=request_options
        )
        return _response.data

    def clear_sidebar_collapsed_preference_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar collapsed cookie was cleared.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clear_sidebar_collapsed_preference_cookie()
        """
        _response = self._raw_client.clear_sidebar_collapsed_preference_cookie(request_options=request_options)
        return _response.data

    def set_sidebar_size_preference_cookies(
        self, *, sidebar: typing.Any, main: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/sidebar/sizes/route.ts. Preserves legacy validation and writes sidebar-size plus main-content-size cookies.

        Parameters
        ----------
        sidebar : typing.Any

        main : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar size cookies were set.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.set_sidebar_size_preference_cookies(
            sidebar={"key": "value"},
            main={"key": "value"},
        )
        """
        _response = self._raw_client.set_sidebar_size_preference_cookies(
            sidebar=sidebar, main=main, request_options=request_options
        )
        return _response.data

    def clear_sidebar_size_preference_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Preserves the legacy DELETE behavior, which clears sidebar-size only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar size cookie was cleared.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clear_sidebar_size_preference_cookie()
        """
        _response = self._raw_client.clear_sidebar_size_preference_cookie(request_options=request_options)
        return _response.data

    def workspace_mention_emails(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceMentionEmailsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/Mention/route.ts GET. The Rust backend preserves the legacy path casing, revalidates a normal Supabase browser session or non-app-session Bearer token, requires the caller to be a `MEMBER` in the exact requested workspace, reads `workspace_users.email` with the caller token, and keeps the legacy `{ error }` response bodies for auth, membership, and Supabase failures.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceMentionEmailsResponse
            Workspace user email addresses for mention suggestions.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_mention_emails(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_mention_emails(ws_id, request_options=request_options)
        return _response.data

    def workspace_habits_feature_access(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceHabitsAccessResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/habits/access/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves `internal`, `personal`, UUID, and direct handle workspace identifiers, requires exact `MEMBER` workspace membership through the service-role Supabase REST adapter, reads `ENABLE_HABITS` from `workspace_secrets`, and preserves the legacy exact `value === "true"` enabled contract.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceHabitsAccessResponse
            Whether the habits feature is enabled for the workspace.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_habits_feature_access(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_habits_feature_access(ws_id, request_options=request_options)
        return _response.data

    def workspace_mobile_module_flags(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceMobileModuleFlagsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/mobile/module-flags/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves the legacy `internal` workspace slug, requires workspace membership through a caller-token `workspace_members` read, reads `MOBILE_HIDE_EXPERIMENTAL_MODULES` and `MOBILE_HIDDEN_MODULES` from `workspace_secrets` through the server-owned Supabase REST adapter, preserves JSON-array and comma-separated hidden-module parsing, and returns the sorted legacy `hiddenModuleIds` payload with the private cache directive.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceMobileModuleFlagsResponse
            Sorted mobile module IDs hidden for the workspace caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_mobile_module_flags(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_mobile_module_flags(ws_id, request_options=request_options)
        return _response.data

    def workspace_post_permissions(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspacePostPermissionsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/posts/permissions/route.ts GET. The Rust backend keeps the legacy quiet-failure contract by returning `{ canApprovePosts: false, canForceSendPosts: false }` for missing auth, inaccessible workspaces, permission RPC failures, or missing permissions. When a Supabase browser session or non-app-session Bearer token resolves, it calls the server-owned `has_workspace_permission` RPC for the workspace `approve_posts` permission and the root workspace `manage_workspace_roles` permission.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspacePostPermissionsResponse
            Workspace post permission flags. Failures are represented as false flags for legacy compatibility.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_post_permissions(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_post_permissions(ws_id, request_options=request_options)
        return _response.data

    def workspace_course_modules(
        self,
        ws_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EducationCourseModuleListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/course-modules/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves the workspace with the shared permission helper, requires the `ai_lab` permission and enabled `ENABLE_EDUCATION` workspace secret, then reads workspace course modules through the server-owned Supabase REST adapter with legacy page, pageSize, and q query parsing.

        Parameters
        ----------
        ws_id : str

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        q : typing.Optional[str]
            Optional case-insensitive module-name search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EducationCourseModuleListResponse
            Paginated workspace course module rows.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_course_modules(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_course_modules(
            ws_id, page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    def quiz_set_linked_course_modules(
        self,
        ws_id: str,
        set_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EducationCourseModuleListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/quiz-sets/[setId]/linked-modules/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves `ai_lab` workspace access, requires the enabled `ENABLE_EDUCATION` secret, verifies the quiz set belongs to the resolved workspace before reading links, and returns the legacy paginated linked-module envelope.

        Parameters
        ----------
        ws_id : str

        set_id : str

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        q : typing.Optional[str]
            Optional case-insensitive linked-module name search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EducationCourseModuleListResponse
            Paginated course modules linked to the quiz set.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.quiz_set_linked_course_modules(
            ws_id="wsId",
            set_id="setId",
        )
        """
        _response = self._raw_client.quiz_set_linked_course_modules(
            ws_id, set_id, page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    def workspace_education_access(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceEducationAccessResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/education/access/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, mirrors getPermissions-compatible workspace permission resolution for `ai_lab`, reads the `ENABLE_EDUCATION` workspace secret through the server-owned Supabase REST adapter, and preserves the legacy access-probe contract: invalid workspaces, missing workspace access, disabled education secrets, missing permission, permission lookup failures, and secret lookup failures all return `{ enabled: false }` with HTTP 200.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceEducationAccessResponse
            Education feature access result for the authenticated workspace caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_education_access(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_education_access(ws_id, request_options=request_options)
        return _response.data

    def workspace_finance_budget_status(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FinanceBudgetStatusResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/budgets/status/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `manage_finance` through `has_workspace_permission`, calls `get_budget_status` with the server-owned service-role credential, returns the raw legacy RPC payload, and preserves the legacy Unauthorized, Insufficient permissions, and Error fetching budget status bodies.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceBudgetStatusResponse
            Raw budget status rows returned by the legacy get_budget_status RPC.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_finance_budget_status(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_finance_budget_status(ws_id, request_options=request_options)
        return _response.data

    def workspace_finance_balance_chart_point(
        self,
        ws_id: str,
        *,
        date: str,
        include_confidential: typing.Optional[
            GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceChartBalanceResponse:
        """
        Migrated replacement for apps/web/src/app/api/workspaces/[wsId]/finance/charts/balance/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_finance_stats` through `has_workspace_permission`, preserves the legacy required `date` query and `includeConfidential` boolean parsing, calls `get_wallet_balance_at_date`, returns the legacy `{ balance, date }` shape, and preserves the legacy Unauthorized, Forbidden, invalid query, and balance lookup error bodies.

        Parameters
        ----------
        ws_id : str

        date : str
            Date passed through to `get_wallet_balance_at_date`.

        include_confidential : typing.Optional[GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceChartBalanceResponse
            Balance value at the requested date.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_finance_balance_chart_point(
            ws_id="wsId",
            date="date",
        )
        """
        _response = self._raw_client.workspace_finance_balance_chart_point(
            ws_id, date=date, include_confidential=include_confidential, request_options=request_options
        )
        return _response.data

    def workspace_finance_debt_and_loan_summary(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FinanceDebtSummaryResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/debts/summary/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `manage_finance` through `has_workspace_permission`, calls private-schema `get_debt_loan_summary` with `_actor_id` and `_ws_id` using the server-owned service-role credential, returns the first legacy RPC row or the legacy zero summary, and preserves the legacy Unauthorized, Insufficient permissions, and Error fetching debt/loan summary bodies.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceDebtSummaryResponse
            Debt and loan summary for the workspace caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_finance_debt_and_loan_summary(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_finance_debt_and_loan_summary(ws_id, request_options=request_options)
        return _response.data

    def workspace_finance_filter_users(
        self,
        ws_id: str,
        *,
        type: typing.Optional[GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceFilterUsersResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/filter-users/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_transactions` through `has_workspace_permission`, preserves the legacy `type` query branch behavior, reads transaction and invoice creator filters with the server-owned service-role credential, keeps normal workspace user reads on the caller token when present, and preserves the legacy Unauthorized and branch-specific failure bodies.

        Parameters
        ----------
        ws_id : str

        type : typing.Optional[GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType]
            Filter source. Unknown values fall back to workspace users.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceFilterUsersResponse
            User rows for workspace user, transaction creator, or invoice creator filters.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_finance_filter_users(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_finance_filter_users(ws_id, type=type, request_options=request_options)
        return _response.data

    def workspace_finance_subscription_invoice_context(
        self,
        ws_id: str,
        *,
        user_id: typing.Optional[str] = None,
        month: typing.Optional[str] = None,
        group_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceSubscriptionInvoiceContextResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/invoices/subscription/context/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `create_invoices` through `has_workspace_permission`, preserves the legacy query short-circuit for missing `userId`, `month`, or `groupIds`, validates requested student groups inside the workspace, reads month-scoped attendance and completed subscription invoice coverage with the server-owned service-role credential, returns the legacy attendance and latest paid invoice context shape, and preserves the legacy Unauthorized and Error fetching subscription invoice context bodies.

        Parameters
        ----------
        ws_id : str

        user_id : typing.Optional[str]

        month : typing.Optional[str]
            Month identifier used to build the attendance date range.

        group_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Repeated group IDs to validate and inspect for subscription context.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceSubscriptionInvoiceContextResponse
            Month attendance rows and latest completed invoice coverage per valid group.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_finance_subscription_invoice_context(
            ws_id="wsId",
            month="2026-06",
        )
        """
        _response = self._raw_client.workspace_finance_subscription_invoice_context(
            ws_id, user_id=user_id, month=month, group_ids=group_ids, request_options=request_options
        )
        return _response.data

    def workspace_upcoming_recurring_finance_transactions(
        self,
        ws_id: str,
        *,
        days_ahead: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceUpcomingRecurringTransactionsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/recurring-transactions/upcoming/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_transactions` through `has_workspace_permission`, preserves JavaScript `Number.parseInt(..., 10)` handling for `daysAhead` with a fallback of 30, calls `get_upcoming_recurring_transactions`, and preserves the legacy `{ upcomingTransactions }`, Unauthorized, and Failed to fetch upcoming recurring transactions bodies. This migrates only the upcoming transactions route; recurring transaction collection and detail mutations remain legacy-owned.

        Parameters
        ----------
        ws_id : str

        days_ahead : typing.Optional[int]
            Number of days ahead parsed with JavaScript Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceUpcomingRecurringTransactionsResponse
            Upcoming recurring transactions visible to the workspace caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_upcoming_recurring_finance_transactions(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_upcoming_recurring_finance_transactions(
            ws_id, days_ahead=days_ahead, request_options=request_options
        )
        return _response.data

    def workspace_settings_permission_flags(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceSettingsPermissionsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/settings/permissions/route.ts GET. The Rust backend accepts current-user satellite app sessions or revalidates a normal Supabase browser session with Supabase Auth, resolves personal and workspace handles, verifies workspace access, mirrors getPermissions-style role/default/creator/admin behavior, and returns the four shared settings permission flags.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSettingsPermissionsResponse
            Workspace settings permission flags for the authenticated caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_settings_permission_flags(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_settings_permission_flags(ws_id, request_options=request_options)
        return _response.data

    def workspace_setting_permission_check(
        self, ws_id: str, *, permission: str, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspacePermissionCheckResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/settings/permissions/check/route.ts GET. The Rust backend accepts current-user satellite app sessions or revalidates a normal Supabase browser session with Supabase Auth, ignores the legacy userId query parameter, resolves personal and workspace handles, verifies workspace access, and mirrors getPermissions-style role/default/creator/admin behavior before returning `{ hasPermission }`.

        Parameters
        ----------
        ws_id : str

        permission : str
            Workspace permission identifier to check.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspacePermissionCheckResponse
            Permission check result for the authenticated workspace caller.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_setting_permission_check(
            ws_id="wsId",
            permission="permission",
        )
        """
        _response = self._raw_client.workspace_setting_permission_check(
            ws_id, permission=permission, request_options=request_options
        )
        return _response.data

    def removed_direct_group_check_email_sender(
        self, ws_id: str, group_id: str, post_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/user-groups/[groupId]/group-checks/[postId]/email/route.ts. Direct post email sending was removed; emails are sent by the system queue after approval.

        Parameters
        ----------
        ws_id : str

        group_id : str

        post_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.removed_direct_group_check_email_sender(
            ws_id="wsId",
            group_id="groupId",
            post_id="postId",
        )
        """
        _response = self._raw_client.removed_direct_group_check_email_sender(
            ws_id, group_id, post_id, request_options=request_options
        )
        return _response.data

    def workspace_slides_collection_placeholder(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/slides/route.ts. Preserves the current placeholder contract while protected slide data access remains unimplemented.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_slides_collection_placeholder(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_slides_collection_placeholder(ws_id, request_options=request_options)
        return _response.data

    def workspace_slides_create_placeholder(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_slides_create_placeholder(
            ws_id="wsId",
        )
        """
        _response = self._raw_client.workspace_slides_create_placeholder(ws_id, request_options=request_options)
        return _response.data

    def workspace_slide_update_placeholder(
        self, ws_id: str, slide_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/slides/[slideId]/route.ts. Preserves the current placeholder contract while protected slide data access remains unimplemented.

        Parameters
        ----------
        ws_id : str

        slide_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_slide_update_placeholder(
            ws_id="wsId",
            slide_id="slideId",
        )
        """
        _response = self._raw_client.workspace_slide_update_placeholder(
            ws_id, slide_id, request_options=request_options
        )
        return _response.data

    def workspace_slide_delete_placeholder(
        self, ws_id: str, slide_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str

        slide_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_slide_delete_placeholder(
            ws_id="wsId",
            slide_id="slideId",
        )
        """
        _response = self._raw_client.workspace_slide_delete_placeholder(
            ws_id, slide_id, request_options=request_options
        )
        return _response.data

    def backend_liveness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.backend_liveness_probe()
        """
        _response = self._raw_client.backend_liveness_probe(request_options=request_options)
        return _response.data

    def backend_readiness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.backend_readiness_probe()
        """
        _response = self._raw_client.backend_readiness_probe(request_options=request_options)
        return _response.data

    def tan_stack_migration_backend_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MigrationStatus:
        """
        Returns the Rust-owned status contract consumed by apps/tanstack-web. Requires the internal backend bearer token because the response discloses deployment and route-ownership metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MigrationStatus
            Migration backend status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tan_stack_migration_backend_status()
        """
        _response = self._raw_client.tan_stack_migration_backend_status(request_options=request_options)
        return _response.data

    def checked_tan_stack_route_migration_manifest(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RouteMigrationManifest:
        """
        Returns the checked route inventory from apps/tanstack-web/migration/route-manifest.json. Requires the internal backend bearer token because entries include legacy source file paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RouteMigrationManifest
            Route migration manifest.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.checked_tan_stack_route_migration_manifest()
        """
        _response = self._raw_client.checked_tan_stack_route_migration_manifest(request_options=request_options)
        return _response.data

    def tan_stack_and_rust_cutover_gates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MigrationCutoverGates:
        """
        Returns backend-owned cutover gates derived from the route migration manifest plus required external evidence placeholders. Requires the internal backend bearer token.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MigrationCutoverGates
            Cutover gate status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tan_stack_and_rust_cutover_gates()
        """
        _response = self._raw_client.tan_stack_and_rust_cutover_gates(request_options=request_options)
        return _response.data

    def tan_stack_and_rust_route_ownership_progress(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MigrationProgress:
        """
        Returns migration progress grouped by target owner and route kind, with representative remaining legacy artifacts. Requires the internal backend bearer token because entries include legacy source file paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MigrationProgress
            Route ownership migration progress.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tan_stack_and_rust_route_ownership_progress()
        """
        _response = self._raw_client.tan_stack_and_rust_route_ownership_progress(request_options=request_options)
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def list_workspace_chat_conversations(
        self,
        ws_id: str,
        *,
        scope: typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestScope] = None,
        archived: typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestArchived] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1WorkspacesWsIdChatConversationsResponse:
        """
        Migrated read path for native workspace conversations. Passing scope=external uses the dedicated bounded connected-site inbox RPC; POST remains on the live Next.js route and falls through from Rust.

        Parameters
        ----------
        ws_id : str

        scope : typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestScope]

        archived : typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestArchived]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1WorkspacesWsIdChatConversationsResponse
            Workspace conversations and the next numeric offset when another page exists.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_workspace_chat_conversations(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workspace_chat_conversations(
            ws_id, scope=scope, archived=archived, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def list_chat_conversation_messages(
        self,
        ws_id: str,
        conversation_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse:
        """
        Migrated read path for native conversations, AI chats, and external AI-agent threads. POST remains on the live Next.js route and falls through from Rust.

        Parameters
        ----------
        ws_id : str

        conversation_id : str

        limit : typing.Optional[int]

        before : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse
            Conversation messages in legacy-compatible order and shape.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_chat_conversation_messages(
                ws_id="wsId",
                conversation_id="conversationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_chat_conversation_messages(
            ws_id, conversation_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_current_supabase_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMeResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/me/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then returns the raw legacy `{ user }` payload. Tuturuuu app-session tokens are intentionally ignored for this Supabase browser-session route.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMeResponse
            Current Supabase Auth user wrapped in the legacy response shape.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_current_supabase_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_current_supabase_user(request_options=request_options)
        return _response.data

    async def legacy_compatible_supabase_mfa_assurance_level(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaAssuranceLevelResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/assurance-level/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then derives the no-argument Supabase Auth MFA assurance-level response from the JWT `aal` and `amr` claims plus verified factors on the revalidated user JSON. Tuturuuu app-session tokens are intentionally ignored for this Supabase browser-session route.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaAssuranceLevelResponse
            Authenticator assurance level for the current Supabase session.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_supabase_mfa_assurance_level()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_supabase_mfa_assurance_level(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_supabase_mfa_factor_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaFactorsResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then mirrors Auth JS listFactors by grouping factors from the revalidated user JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaFactorsResponse
            Auth JS-compatible MFA factor groups for the current Supabase user.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_supabase_mfa_factor_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_supabase_mfa_factor_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_supabase_totp_factor_enrollment(
        self, *, friendly_name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaEnrollTotpResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/route.ts POST. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then enrolls a TOTP factor through Supabase Auth REST and preserves Auth JS QR-code normalization.

        Parameters
        ----------
        friendly_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaEnrollTotpResponse
            Supabase Auth TOTP enrollment payload.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_supabase_totp_factor_enrollment()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_supabase_totp_factor_enrollment(
            friendly_name=friendly_name, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_supabase_totp_factor_detail(
        self, factor_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaFactor:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/[factorId]/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token, derives the Auth JS factor list from the user JSON, and returns the matching verified TOTP factor.

        Parameters
        ----------
        factor_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaFactor
            Matching verified TOTP factor.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_supabase_totp_factor_detail(
                factor_id="factorId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_supabase_totp_factor_detail(
            factor_id, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_supabase_totp_factor_unenrollment(
        self, factor_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthMfaUnenrollResponse:
        """
        Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/[factorId]/route.ts DELETE. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then unenrolls the factor through Supabase Auth REST and returns the legacy success wrapper.

        Parameters
        ----------
        factor_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthMfaUnenrollResponse
            Factor was unenrolled.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_supabase_totp_factor_unenrollment(
                factor_id="factorId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_supabase_totp_factor_unenrollment(
            factor_id, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_supabase_browser_session_profile_update(
        self,
        *,
        display_name: typing.Optional[str] = OMIT,
        bio: typing.Optional[str] = OMIT,
        avatar_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserProfilePatchResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/user/profile/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, validates the legacy display_name, bio, and avatar_url payload, and updates only the authenticated user's users row through the server-owned Supabase REST adapter.

        Parameters
        ----------
        display_name : typing.Optional[str]

        bio : typing.Optional[str]

        avatar_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfilePatchResponse
            Profile updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_supabase_browser_session_profile_update()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_supabase_browser_session_profile_update(
            display_name=display_name, bio=bio, avatar_url=avatar_url, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_admin_task_embedding_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminTaskEmbeddingStats:
        """
        Migrated replacement for apps/web/src/app/api/admin/tasks/embeddings/stats/route.ts GET. The Rust backend validates the browser Supabase auth cookie with Supabase Auth, requires a Tuturuuu admin email domain, then reads only exact task counts through the server-owned Supabase REST adapter. It returns the derived legacy statistics payload without exposing raw task rows or service-role access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminTaskEmbeddingStats
            System-wide task embedding coverage statistics.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_admin_task_embedding_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_admin_task_embedding_statistics(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_workspace_creation_limit_check(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceLimitResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/limits/route.ts GET. The Rust backend validates the browser Supabase auth cookie with Supabase Auth, treats `tuturuuu.com` and `xwf.tuturuuu.com` users as unlimited, and otherwise reads only an exact count of non-deleted workspaces created by the authenticated user through the server-owned Supabase REST adapter. Browser callers receive the derived legacy limit payload without raw workspace rows or service-role access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceLimitResponse
            Workspace creation limit result for the authenticated user.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_workspace_creation_limit_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_workspace_creation_limit_check(
            request_options=request_options
        )
        return _response.data

    async def workspace_billing_summary(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceBillingResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/billing/route.ts GET. The Rust backend revalidates the caller's Supabase browser session or non-app-session Bearer token, requires the workspace manage_subscription permission, reads subscription, credit-pack, order, and seat-limit data through server-owned Supabase REST, and fetches Polar seat/catalog data best-effort when native runtime credentials are available.

        Parameters
        ----------
        ws_id : str
            Workspace ID or supported workspace alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceBillingResponse
            Billing snapshot for the workspace.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_billing_summary(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_billing_summary(ws_id, request_options=request_options)
        return _response.data

    async def workspace_ai_credit_status(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceAiCreditsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/ai/credits/route.ts GET. The Rust backend accepts Supabase browser/Bearer credentials or allowed chat, mind, and tasks app-session credentials, resolves personal/internal workspace aliases, verifies workspace membership, reads current credit balances and allocation policy through server-owned Supabase REST/RPC calls, and returns the legacy AI-credit status shape without browser-side Supabase access.

        Parameters
        ----------
        ws_id : str
            Workspace ID, `personal`, or `internal`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceAiCreditsResponse
            AI credit allocation and usage snapshot.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_ai_credit_status(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_ai_credit_status(ws_id, request_options=request_options)
        return _response.data

    async def current_user_onboarding_progress(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[OnboardingProgress]:
        """
        Migrated replacement for apps/web/src/app/api/v1/user/onboarding-progress/route.ts GET. The Rust backend validates the browser Supabase session with Supabase Auth, reads only the authenticated user's onboarding_progress row through the server-owned Supabase REST adapter, and preserves the legacy null response when no row exists.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[OnboardingProgress]
            Current user's onboarding progress row, or null when no row exists.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_onboarding_progress()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_onboarding_progress(request_options=request_options)
        return _response.data

    async def update_current_user_onboarding_progress(
        self,
        *,
        completed_steps: typing.Optional[typing.Sequence[str]] = OMIT,
        current_step: typing.Optional[str] = OMIT,
        workspace_name: typing.Optional[str] = OMIT,
        workspace_description: typing.Optional[str] = OMIT,
        workspace_avatar_url: typing.Optional[str] = OMIT,
        profile_completed: typing.Optional[bool] = OMIT,
        tour_completed: typing.Optional[bool] = OMIT,
        completed_at: typing.Optional[dt.datetime] = OMIT,
        use_case: typing.Optional[str] = OMIT,
        flow_type: typing.Optional[str] = OMIT,
        invited_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        theme_preference: typing.Optional[str] = OMIT,
        language_preference: typing.Optional[str] = OMIT,
        notifications_enabled: typing.Optional[bool] = OMIT,
        team_workspace_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OnboardingProgress:
        """
        Migrated replacement for apps/web/src/app/api/v1/user/onboarding-progress/route.ts PATCH. The Rust backend validates the browser Supabase session with Supabase Auth, filters the JSON body to the legacy allowed onboarding fields, fixes user_id to the authenticated user, and upserts through the server-owned Supabase REST adapter.

        Parameters
        ----------
        completed_steps : typing.Optional[typing.Sequence[str]]

        current_step : typing.Optional[str]

        workspace_name : typing.Optional[str]

        workspace_description : typing.Optional[str]

        workspace_avatar_url : typing.Optional[str]

        profile_completed : typing.Optional[bool]

        tour_completed : typing.Optional[bool]

        completed_at : typing.Optional[dt.datetime]

        use_case : typing.Optional[str]

        flow_type : typing.Optional[str]

        invited_emails : typing.Optional[typing.Sequence[str]]

        theme_preference : typing.Optional[str]

        language_preference : typing.Optional[str]

        notifications_enabled : typing.Optional[bool]

        team_workspace_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnboardingProgress
            Upserted onboarding progress row.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_current_user_onboarding_progress()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_current_user_onboarding_progress(
            completed_steps=completed_steps,
            current_step=current_step,
            workspace_name=workspace_name,
            workspace_description=workspace_description,
            workspace_avatar_url=workspace_avatar_url,
            profile_completed=profile_completed,
            tour_completed=tour_completed,
            completed_at=completed_at,
            use_case=use_case,
            flow_type=flow_type,
            invited_emails=invited_emails,
            theme_preference=theme_preference,
            language_preference=language_preference,
            notifications_enabled=notifications_enabled,
            team_workspace_id=team_workspace_id,
            request_options=request_options,
        )
        return _response.data

    async def current_user_ai_whitelist_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiWhitelistMeResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/ai/whitelist/me/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for satellite app-session targets, falls back to browser Supabase auth cookies only when no app-session token is present, reads only the `enabled` flag for the authenticated user's email from `private.ai_whitelisted_emails`, and returns the derived `{ email, enabled }` payload without exposing private whitelist rows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistMeResponse
            Current user's AI whitelist status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_ai_whitelist_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_ai_whitelist_status(request_options=request_options)
        return _response.data

    async def legacy_compatible_ai_whitelist_domain_list(
        self,
        *,
        page: typing.Optional[str] = None,
        page_size: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domains/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, reads private.ai_whitelisted_domains through the server-owned private-schema REST adapter, and preserves the legacy page/pageSize/q query behavior, created_at descending order, exact-count pagination, raw row list response, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        page : typing.Optional[str]
            Positive integer page number. Defaults to 1.

        page_size : typing.Optional[str]
            Positive integer page size. Defaults to 10.

        q : typing.Optional[str]
            Optional trimmed domain substring search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Whitelisted domain rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_domain_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_domain_list(
            page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_domain_creation(
        self,
        *,
        domain: str,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistCreatedResponse:
        """
        Migrated replacement for the POST method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domains/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, preserves the legacy invalid-payload validation body, trims the domain and optional description fields, defaults `enabled` to true, inserts private.ai_whitelisted_domains through the service-role private-schema REST adapter, and returns the legacy 201 `{ data }` wrapper or plain-text 500 body.

        Parameters
        ----------
        domain : str
            Domain to add to the AI whitelist. The Rust route trims strings before validation and insert.

        description : typing.Optional[str]
            Optional domain description. The Rust route trims strings before insert.

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistCreatedResponse
            Whitelist domain created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_domain_creation(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_domain_creation(
            domain=domain, description=description, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_domain_update(
        self,
        domain: str,
        *,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the PUT method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domain/[domain]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the domain path segment, applies the legacy Boolean(enabled) truthiness rule, patches private.ai_whitelisted_domains through the service-role private-schema REST adapter, and preserves the legacy success body, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        domain : str
            URL-encoded whitelist domain to update.

        enabled : typing.Optional[typing.Any]
            Legacy Boolean(enabled) truthiness is applied by the Rust route.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist domain updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_domain_update(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_domain_update(
            domain, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_domain_deletion(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the DELETE method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domain/[domain]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the domain path segment, deletes the matching row from private.ai_whitelisted_domains through the service-role private-schema REST adapter, and preserves the legacy success body, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        domain : str
            URL-encoded whitelist domain to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist domain deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_domain_deletion(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_domain_deletion(
            domain, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_email_list(
        self,
        *,
        page: typing.Optional[str] = None,
        page_size: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/emails/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, reads private.ai_whitelisted_emails through the server-owned private-schema REST adapter, and preserves the legacy page/pageSize/q query behavior, created_at descending order, exact-count pagination, raw row list response, 403 denial body, and plain-text 500 body.

        Parameters
        ----------
        page : typing.Optional[str]
            Positive integer page number. Defaults to 1.

        page_size : typing.Optional[str]
            Positive integer page size. Defaults to 10.

        q : typing.Optional[str]
            Optional trimmed email substring search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Whitelisted email rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_email_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_email_list(
            page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_email_creation(
        self,
        *,
        email: str,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistCreatedResponse:
        """
        Migrated replacement for the POST method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/emails/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, preserves the legacy invalid-payload validation body, defaults `enabled` to true, inserts private.ai_whitelisted_emails through the service-role private-schema REST adapter, and returns the legacy 201 `{ data }` wrapper or plain-text 500 body.

        Parameters
        ----------
        email : str

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistCreatedResponse
            Whitelist email created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_email_creation(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_email_creation(
            email=email, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_email_update(
        self,
        email: str,
        *,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the PUT method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/[email]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the email path segment, applies the legacy Boolean(enabled) truthiness rule, patches private.ai_whitelisted_emails through the service-role private-schema REST adapter, and preserves the legacy success body, empty-email validation body, 403 denial body, and JSON 500 body.

        Parameters
        ----------
        email : str
            URL-encoded whitelist email address to update.

        enabled : typing.Optional[typing.Any]
            Legacy Boolean(enabled) truthiness is applied by the Rust route.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist email updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_email_update(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_email_update(
            email, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_ai_whitelist_email_deletion(
        self, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiWhitelistSuccess:
        """
        Migrated replacement for the DELETE method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/[email]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the email path segment, deletes the matching row from private.ai_whitelisted_emails through the service-role private-schema REST adapter, and preserves the legacy success body, empty-email validation body, 403 denial body, and JSON 500 body.

        Parameters
        ----------
        email : str
            URL-encoded whitelist email address to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiWhitelistSuccess
            Whitelist email deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_ai_whitelist_email_deletion(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_ai_whitelist_email_deletion(
            email, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_post_email_queue_infrastructure_summary(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1InfrastructurePostEmailQueueResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/post-email-queue/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires root workspace membership, reads post_email_queue through the service-role Supabase REST adapter, preserves the legacy queue status, workspace, and recent batch aggregation shape, keeps workspace and batch breakdown read failures non-fatal, and returns the legacy summary error body when the primary queue status read fails.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructurePostEmailQueueResponse
            Queue status summary, workspace breakdown, and recent batch summary.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_post_email_queue_infrastructure_summary()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_post_email_queue_infrastructure_summary(
            request_options=request_options
        )
        return _response.data

    async def current_user_nova_team(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NovaCurrentTeamResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/nova/me/team/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for the Nova app-session target, falls back to browser Supabase auth cookies only when no app-session token is present, reads only `team_id` from `private.nova_team_members` for the authenticated user through the server-owned private-schema REST adapter, and returns the derived `{ teamId }` payload without exposing private membership rows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NovaCurrentTeamResponse
            Current user's Nova team id, if any.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_nova_team()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_nova_team(request_options=request_options)
        return _response.data

    async def task_board_status_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskBoardStatusTemplatesResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/task-board-status-templates/route.ts GET. The Rust backend preserves authenticated Supabase session access for browser cookies and non-app-session Bearer tokens, rejects Tuturuuu app-session tokens without falling back to stale cookies, reads the global `task_board_status_templates` catalog through the server-owned Supabase REST adapter, preserves the legacy `is_default.desc,name.asc` ordering, and returns the raw template row payload behind `{ templates }`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskBoardStatusTemplatesResponse
            Ordered task-board status template catalog.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_board_status_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.task_board_status_templates(request_options=request_options)
        return _response.data

    async def current_user_hive_access_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HiveAccessResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/hive-access/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for current-user app-session targets, falls back to browser Supabase auth cookies only when no app-session token is present, reads only `hive_members.enabled` and `platform_user_roles.enabled,allow_role_management` for the authenticated user through the server-owned Supabase REST adapter, and returns the derived `{ hasAccess, isAdmin, isMember }` payload without exposing private membership rows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HiveAccessResponse
            Current user's Hive access status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_hive_access_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_hive_access_status(request_options=request_options)
        return _response.data

    async def cms_accessible_workspace_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CmsWorkspacesResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/cms/workspaces/route.ts GET. The Rust backend preserves the legacy app-session and browser Supabase auth boundary, reads the caller's admin-visible workspaces through the server-owned Supabase REST adapter, applies root-admin and per-workspace external-project permission checks, resolves active external-project bindings, and returns the legacy workspace array with subscription tier metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CmsWorkspacesResponse
            Workspaces visible to the authenticated CMS caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cms_accessible_workspace_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.cms_accessible_workspace_list(request_options=request_options)
        return _response.data

    async def current_user_unread_notification_count(
        self, *, ws_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationUnreadCountResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/notifications/unread-count/route.ts GET. The Rust backend preserves the legacy app-session and browser Supabase auth behavior, validates the optional workspace query filter, verifies workspace membership before scoped counts, builds the legacy notification access filter, and reads the exact unread count through the service-role Supabase REST adapter.

        Parameters
        ----------
        ws_id : typing.Optional[str]
            Optional workspace UUID used to scope the unread count.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationUnreadCountResponse
            Unread notification count for the authenticated caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_unread_notification_count()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_unread_notification_count(
            ws_id=ws_id, request_options=request_options
        )
        return _response.data

    async def mira_achievement_catalog_with_caller_unlock_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MiraAchievementsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/mira/achievements/route.ts GET. The Rust backend revalidates the browser Supabase session or non-app-session Bearer token, reads the private Mira achievement catalog through the service-role private-schema Supabase REST adapter, reads the caller's unlocked achievements through the caller-token Supabase REST adapter, and preserves the legacy unlocked-status merge, category grouping, XP/stat calculation, and empty-unlocked fallback when the user-achievement read fails.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MiraAchievementsResponse
            Mira achievements merged with current-user unlock status and derived stats.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mira_achievement_catalog_with_caller_unlock_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.mira_achievement_catalog_with_caller_unlock_status(
            request_options=request_options
        )
        return _response.data

    async def workspace_drive_storage_list(
        self,
        *,
        path: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_by: typing.Optional[GetApiV1StorageListRequestSortBy] = None,
        sort_order: typing.Optional[GetApiV1StorageListRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/storage/list/route.ts GET. The Rust backend validates legacy `ttr_` workspace API keys, resolves the union of role and default workspace permissions, requires `manage_drive` or `admin`, preserves query coercion and storage path sanitization, blocks the reserved mobile-deployment vault path, lists Supabase Storage objects through the server-owned storage REST adapter, filters placeholder and reserved entries, recursively counts matching files for pagination totals, and returns the legacy `{ data, pagination }` envelope.

        Parameters
        ----------
        path : typing.Optional[str]
            Workspace-relative storage path. Backslashes, repeated separators, and leading/trailing slashes are normalized; traversal segments are rejected.

        search : typing.Optional[str]
            Optional case-insensitive file-name search term used for the legacy recursive total count.

        limit : typing.Optional[int]
            Page size parsed with legacy Zod number coercion.

        offset : typing.Optional[int]
            Zero-based storage list offset parsed with legacy Zod number coercion.

        sort_by : typing.Optional[GetApiV1StorageListRequestSortBy]

        sort_order : typing.Optional[GetApiV1StorageListRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageListResponse
            Supabase Storage objects for the requested page plus recursive file count pagination.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_drive_storage_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_drive_storage_list(
            path=path,
            search=search,
            limit=limit,
            offset=offset,
            sort_by=sort_by,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    async def hive_ai_model_catalog(
        self,
        *,
        enabled: typing.Optional[GetApiV1HiveAiModelsRequestEnabled] = None,
        type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HiveAiModelsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/hive/ai/models/route.ts GET. The Rust backend preserves Hive-only app-session auth and browser Supabase cookie fallback, requires Hive member or admin access before private reads, reads only the UI-safe model columns from `private.ai_gateway_models`, applies legacy `enabled` and `type` filters, orders by provider then name, and returns the derived `{ models }` UI payload without exposing private rows or service-role access to the browser.

        Parameters
        ----------
        enabled : typing.Optional[GetApiV1HiveAiModelsRequestEnabled]
            When set to `false`, disabled models are included. Any other value preserves the legacy default enabled-only filter.

        type : typing.Optional[str]
            Model type filter. The `all` sentinel disables type filtering.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HiveAiModelsResponse
            Hive-visible AI models mapped to the shared UI model shape.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hive_ai_model_catalog()


        asyncio.run(main())
        """
        _response = await self._raw_client.hive_ai_model_catalog(
            enabled=enabled, type=type, request_options=request_options
        )
        return _response.data

    async def public_inventory_storefront(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1InventoryStorefrontsSlugResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inventory/storefronts/[slug]/route.ts GET. The Rust backend reads the storefront payload through the server-owned private.get_public_inventory_storefront RPC. Public storefronts receive short CDN cache headers. Private storefronts require a valid storefront/inventory app-session token or browser Supabase session plus workspace membership, and never expose private inventory tables directly to browser code.

        Parameters
        ----------
        slug : str
            Public storefront slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InventoryStorefrontsSlugResponse
            Public storefront payload, including storefront metadata and commerce content.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_inventory_storefront(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.public_inventory_storefront(slug, request_options=request_options)
        return _response.data

    async def public_inventory_order_lookup(
        self, public_token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1InventoryOrdersPublicTokenResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inventory/orders/[publicToken]/route.ts GET. The Rust backend verifies simulated HMAC order tokens locally, reads persisted orders through private.get_inventory_checkout_by_public_token, and checks private storefront order access with server-owned private-schema metadata reads. Public orders preserve the legacy no explicit cache header, while private storefront orders return private no-store.

        Parameters
        ----------
        public_token : str
            Public checkout token, including signed simulated-order tokens.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InventoryOrdersPublicTokenResponse
            Public order payload.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_inventory_order_lookup(
                public_token="publicToken",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.public_inventory_order_lookup(public_token, request_options=request_options)
        return _response.data

    async def retired_legacy_shared_course_api(
        self, course_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/share/course/[courseId]/route.ts. The maintained shared-course reader remains GET /api/v1/course?courseId=..., so the legacy alias returns 410 instead of preserving duplicate route ownership.

        Parameters
        ----------
        course_id : str
            Legacy shared-course identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_legacy_shared_course_api(
                course_id="courseId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_legacy_shared_course_api(course_id, request_options=request_options)
        return _response.data

    async def retired_legacy_all_workspace_sync_logs_api(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/sync-logs/route.ts. Calendar sync monitoring now uses workspace-scoped server-owned data fetching, so the broad legacy API returns 410.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_legacy_all_workspace_sync_logs_api()


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_legacy_all_workspace_sync_logs_api(request_options=request_options)
        return _response.data

    async def retired_legacy_user_search_api(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/users/search/route.ts. The legacy unauthenticated RPC wrapper is not preserved for the Rust backend cutover; future people search must use a maintained server-owned API.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_legacy_user_search_api()


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_legacy_user_search_api(request_options=request_options)
        return _response.data

    async def retired_development_tuturuuu_api_proxy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/proxy/tuturuuu/route.ts. The legacy route was a development-only Next.js/Undici proxy for arbitrary allowlisted Tuturuuu API paths; the Cloudflare cutover uses maintained internal API clients or direct backend routes instead of preserving the SSRF-sensitive proxy surface.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_development_tuturuuu_api_proxy()


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_development_tuturuuu_api_proxy(request_options=request_options)
        return _response.data

    async def legacy_compatible_aurora_forecast_response(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraForecastResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/forecast/route.ts GET. The Rust backend reads the public Aurora statistical and ML forecast tables through the server-owned Supabase REST adapter, preserves date-ascending ordering, normalizes forecast date fields to the legacy YYYY-MM-DD response shape, and returns the legacy combined object.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraForecastResponse
            Aurora statistical and ML forecast rows.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_aurora_forecast_response()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_aurora_forecast_response(request_options=request_options)
        return _response.data

    async def legacy_compatible_protected_aurora_forecast_ingestion(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraIngestResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/forecast/route.ts POST. The Rust backend preserves the legacy `AURORA_EXTERNAL_URL` and `AURORA_EXTERNAL_WSID` config checks, revalidates the caller's Supabase session, keeps the exact `@tuturuuu.com` email-domain gate, fetches `AURORA_EXTERNAL_URL/forecast`, inserts statistical and ML forecast rows into Supabase with the caller token, and returns the legacy `{ message, data }` success body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraIngestResponse
            Aurora external forecast data was fetched and stored.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_aurora_forecast_ingestion()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_aurora_forecast_ingestion(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_protected_aurora_health_probe(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraHealthResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/health/route.ts POST. The Rust backend revalidates the caller's Supabase session through Supabase Auth, preserves the legacy exact `@tuturuuu.com` email-domain gate, then checks `AURORA_EXTERNAL_URL/health` through the shared outbound HTTP adapter. It returns the legacy JSON bodies for missing auth, unauthorized email domains, upstream failure, and success.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraHealthResponse
            Aurora upstream health endpoint returned a 2xx status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_aurora_health_probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_aurora_health_probe(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_aurora_ml_metrics_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AuroraMetricRow]:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/ml-metrics/route.ts GET. The Rust backend reads public Aurora ML metric rows through the server-owned Supabase REST adapter and returns the raw legacy row array.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AuroraMetricRow]
            Aurora ML metric rows.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_aurora_ml_metrics_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_aurora_ml_metrics_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_protected_aurora_ml_metrics_ingestion(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraIngestResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/ml-metrics/route.ts POST. The Rust backend preserves the legacy Aurora config checks, Supabase session auth, exact `@tuturuuu.com` email-domain gate, external `AURORA_EXTERNAL_URL/ml_metrics` fetch, normalized metric-row inserts into Supabase with the caller token, and the legacy `{ message, data }` success body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraIngestResponse
            Aurora external ML metric data was fetched and stored.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_aurora_ml_metrics_ingestion()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_aurora_ml_metrics_ingestion(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_aurora_statistical_metrics_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AuroraMetricRow]:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/statistical-metrics/route.ts GET. The Rust backend reads public Aurora statistical metric rows through the server-owned Supabase REST adapter and returns the raw legacy row array.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AuroraMetricRow]
            Aurora statistical metric rows.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_aurora_statistical_metrics_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_aurora_statistical_metrics_list(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_protected_aurora_statistical_metrics_ingestion(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuroraIngestResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/aurora/statistical-metrics/route.ts POST. The Rust backend preserves the legacy Aurora config checks, Supabase session auth, exact `@tuturuuu.com` email-domain gate, external `AURORA_EXTERNAL_URL/statistical_metrics` fetch, normalized scaled/unscaled metric-row inserts into Supabase with the caller token, and the legacy `{ message, data }` success body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuroraIngestResponse
            Aurora external statistical metric data was fetched and stored.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_aurora_statistical_metrics_ingestion()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_aurora_statistical_metrics_ingestion(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_public_ai_model_catalog(
        self,
        *,
        format: typing.Optional[GetApiV1InfrastructureAiModelsRequestFormat] = None,
        page: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        provider: typing.Optional[str] = None,
        enabled: typing.Optional[GetApiV1InfrastructureAiModelsRequestEnabled] = None,
        type: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureAiModelsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/ai/models/route.ts GET. The Rust backend reads private.ai_gateway_models through the server-owned Supabase REST adapter with the fixed public column list, private-schema PostgREST headers, legacy filters, optional exact-count pagination, sanitized ILIKE search, capped ID filtering, and the legacy error body. No browser-visible service-role or private-schema access is exposed.

        Parameters
        ----------
        format : typing.Optional[GetApiV1InfrastructureAiModelsRequestFormat]
            Enables the legacy paginated response shape when set to paginated.

        page : typing.Optional[str]
            Positive numeric page value. Presence also enables pagination.

        limit : typing.Optional[str]
            Positive numeric page size capped at 100. Presence also enables pagination.

        provider : typing.Optional[str]
            Optional exact provider filter.

        enabled : typing.Optional[GetApiV1InfrastructureAiModelsRequestEnabled]
            Optional enabled/disabled filter.

        type : typing.Optional[str]
            Optional model type filter. Defaults to language; all disables the type filter.

        q : typing.Optional[str]
            Optional sanitized search term. Alias of search.

        search : typing.Optional[str]
            Optional sanitized search term applied to id, name, provider, and description.

        tag : typing.Optional[str]
            Optional tag contained in the model tags array.

        ids : typing.Optional[str]
            Optional comma-separated model IDs, deduplicated and capped at 100.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureAiModelsResponse
            AI model rows or an exact-count paginated response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_public_ai_model_catalog(
                type="language",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_public_ai_model_catalog(
            format=format,
            page=page,
            limit=limit,
            provider=provider,
            enabled=enabled,
            type=type,
            q=q,
            search=search,
            tag=tag,
            ids=ids,
            request_options=request_options,
        )
        return _response.data

    async def legacy_compatible_changelog_list(
        self,
        *,
        published: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        page: typing.Optional[str] = None,
        page_size: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogEntryListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, validates browser Supabase auth cookies with Supabase Auth before checking root workspace manage_changelog through has_workspace_permission, falls back to published-only public reads for anonymous or unauthorized callers, preserves published/category filters, published_at/created_at ordering, exact-count pagination, and the legacy 500 JSON body.

        Parameters
        ----------
        published : typing.Optional[str]
            Admin-only draft filter. Public callers always receive published entries with non-null published_at.

        category : typing.Optional[str]
            Optional raw changelog category filter.

        page : typing.Optional[str]
            Legacy parseInt-style page value.

        page_size : typing.Optional[str]
            Legacy parseInt-style page size value.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntryListResponse
            Changelog entries with exact-count pagination.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_changelog_list(
                published="true",
                page="1",
                page_size="20",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_changelog_list(
            published=published, category=category, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_changelog_creation(
        self,
        *,
        title: str,
        slug: str,
        content: ChangelogEditorDocument,
        category: ChangelogEntryCategory,
        summary: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        cover_image_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/route.ts POST. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, normalizes the slug, inserts with the caller's Supabase token so changelog_entries RLS remains active, maps duplicate slugs to the legacy 409 body, and preserves the legacy validation and error response bodies.

        Parameters
        ----------
        title : str

        slug : str

        content : ChangelogEditorDocument

        category : ChangelogEntryCategory

        summary : typing.Optional[str]

        version : typing.Optional[str]

        cover_image_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog entry created.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ChangelogEditorDocument,
            ChangelogEditorDocumentType,
            ChangelogEntryCategory,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_changelog_creation(
                title="title",
                slug="slug",
                content=ChangelogEditorDocument(
                    type=ChangelogEditorDocumentType.DOC,
                ),
                category=ChangelogEntryCategory.FEATURE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_changelog_creation(
            title=title,
            slug=slug,
            content=content,
            category=category,
            summary=summary,
            version=version,
            cover_image_url=cover_image_url,
            request_options=request_options,
        )
        return _response.data

    async def legacy_compatible_changelog_lookup_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, validates browser Supabase auth cookies with Supabase Auth before checking root workspace manage_changelog through has_workspace_permission, falls back to published-only public reads for anonymous or unauthorized callers, requests the PostgREST singular object response used by the legacy Supabase single() call, and maps PGRST116 to the legacy 404 JSON body.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog entry row.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_changelog_lookup_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_changelog_lookup_by_id(id, request_options=request_options)
        return _response.data

    async def legacy_compatible_changelog_update(
        self,
        id: str,
        *,
        title: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        content: typing.Optional[ChangelogEditorDocument] = OMIT,
        summary: typing.Optional[str] = OMIT,
        category: typing.Optional[ChangelogEntryCategory] = OMIT,
        version: typing.Optional[str] = OMIT,
        cover_image_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts PUT. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before updating, normalizes an updated slug, writes with the caller's Supabase token so changelog_entries RLS remains active, maps duplicate slugs to the legacy 409 body, and preserves legacy validation, not-found, and error bodies.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        title : typing.Optional[str]

        slug : typing.Optional[str]

        content : typing.Optional[ChangelogEditorDocument]

        summary : typing.Optional[str]

        category : typing.Optional[ChangelogEntryCategory]

        version : typing.Optional[str]

        cover_image_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog entry updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_changelog_update(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_changelog_update(
            id,
            title=title,
            slug=slug,
            content=content,
            summary=summary,
            category=category,
            version=version,
            cover_image_url=cover_image_url,
            request_options=request_options,
        )
        return _response.data

    async def legacy_compatible_changelog_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogDeleteResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts DELETE. The Rust backend revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before deleting, deletes with the caller's Supabase token so changelog_entries RLS remains active, and preserves the legacy success, not-found, and error bodies.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogDeleteResponse
            Changelog entry deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_changelog_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_changelog_delete(id, request_options=request_options)
        return _response.data

    async def legacy_compatible_changelog_publish_toggle(
        self, id: str, *, is_published: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/publish/route.ts POST. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before updating, preserves the existing published_at timestamp when publishing an already-published entry, sets published_at to the current UTC timestamp for first publish, nulls it when unpublishing, and writes with the caller's Supabase token so changelog_entries RLS remains active.

        Parameters
        ----------
        id : str
            Changelog entry identifier.

        is_published : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Changelog publish state updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_changelog_publish_toggle(
                id="id",
                is_published=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_changelog_publish_toggle(
            id, is_published=is_published, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_published_changelog_lookup_by_slug(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntry:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/slug/[slug]/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, preserves the published-only filters, requires a non-null published_at value, requests the PostgREST singular object response used by the legacy Supabase single() call, and maps PGRST116 to the legacy 404 JSON body.

        Parameters
        ----------
        slug : str
            Public changelog slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntry
            Published changelog entry row.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_published_changelog_lookup_by_slug(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_published_changelog_lookup_by_slug(
            slug, request_options=request_options
        )
        return _response.data

    async def verify_a_topic_announcements_contact_email(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Migrated replacement for apps/web/src/app/api/v1/topic-announcement-verifications/[token]/route.ts GET. The Rust backend decodes the path token, hashes it with SHA-256, reads and updates `private.topic_announcement_contact_verifications` through the server-owned Supabase REST adapter, preserves the legacy public HTML response texts/statuses, and keeps the service-role/private-schema access on the server side for Cloudflare Workers deployment.

        Parameters
        ----------
        token : str
            URL-encoded public email verification token generated for a Topic Announcements contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Email address verified.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.verify_a_topic_announcements_contact_email(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_a_topic_announcements_contact_email(
            token, request_options=request_options
        )
        return _response.data

    async def list_crawler_domains(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiWsIdCrawlersDomainsResponse:
        """
        Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/domains/route.ts. Reads `crawled_urls.url` and non-skipped `crawled_url_next_urls.url` through the server-owned Supabase REST adapter, extracts valid URL hostnames, deduplicates them, and returns the sorted legacy domain list with `cached: false`.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiWsIdCrawlersDomainsResponse
            Sorted unique crawler domains.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_crawler_domains(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_crawler_domains(ws_id, request_options=request_options)
        return _response.data

    async def list_crawled_ur_ls(
        self,
        ws_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        domain: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiWsIdCrawlersListResponse:
        """
        Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/list/route.ts. Revalidates the browser Supabase session, requires a `@tuturuuu.com` user email before server-owned admin reads, queries raw `crawled_urls` rows with the legacy domain/search filters, `created_at.desc` ordering, exact-count pagination, and returns the legacy `{ data, count }` shape without exposing service-role access to the browser. Unauthorized callers now receive an explicit 401 instead of the legacy catch-all 500.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        domain : typing.Optional[str]
            Optional crawler URL domain filter. The `all` sentinel disables this filter.

        search : typing.Optional[str]
            Optional search applied to crawler URL, markdown, and HTML fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiWsIdCrawlersListResponse
            Paginated crawled URL rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_crawled_ur_ls(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_crawled_ur_ls(
            ws_id, page=page, page_size=page_size, domain=domain, search=search, request_options=request_options
        )
        return _response.data

    async def list_uncrawled_crawler_ur_ls(
        self,
        ws_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        domain: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiWsIdCrawlersUncrawledResponse:
        """
        Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/uncrawled/route.ts. Reads non-skipped `crawled_url_next_urls` through the server-owned Supabase REST adapter, preserves the legacy domain/search URL filters and pagination shape, removes URLs that already exist in `crawled_urls`, groups the remaining rows by `origin_id`, and returns the legacy `uncrawledUrls`, `groupedUrls`, and `pagination` payload.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        domain : typing.Optional[str]
            Optional URL substring filter. The `all` sentinel disables this filter.

        search : typing.Optional[str]
            Optional URL substring search filter.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiWsIdCrawlersUncrawledResponse
            Paginated uncrawled crawler URLs.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_uncrawled_crawler_ur_ls(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_uncrawled_crawler_ur_ls(
            ws_id, page=page, page_size=page_size, domain=domain, search=search, request_options=request_options
        )
        return _response.data

    async def get_crawled_url_status(
        self, ws_id: str, *, url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1WorkspacesWsIdCrawlersStatusResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/crawlers/status/route.ts. Validates the required `url` query parameter, reads the exact `crawled_urls.url` row through the server-owned Supabase REST adapter, and returns the raw `crawledUrl` plus raw `crawled_url_next_urls` rows ordered by `created_at.desc`. Missing crawled URLs return `crawledUrl: null` and `relatedUrls: []`.

        Parameters
        ----------
        ws_id : str
            Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.

        url : str
            Exact crawled URL to look up.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1WorkspacesWsIdCrawlersStatusResponse
            Crawled URL status and related next URLs.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_crawled_url_status(
                ws_id="wsId",
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_crawled_url_status(ws_id, url=url, request_options=request_options)
        return _response.data

    async def blocked_well_known_probe_path(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/.well-known/[...slug]/route.ts. Returns the same cacheable empty 404 response used to suppress unsupported browser/tooling probes.

        Parameters
        ----------
        slug : str
            Well-known path segment or catch-all slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blocked_well_known_probe_path(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.blocked_well_known_probe_path(slug, request_options=request_options)
        return _response.data

    async def blocked_well_known_probe_path_headers(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Header-only variant of the migrated cacheable empty 404 well-known response.

        Parameters
        ----------
        slug : str
            Well-known path segment or catch-all slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blocked_well_known_probe_path_headers(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.blocked_well_known_probe_path_headers(slug, request_options=request_options)
        return _response.headers

    async def legacy_browser_state_recovery_confirmation_page(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Migrated replacement for apps/web/src/app/~recover-browser-state/route.ts. Returns the same no-store HTML form used to clear cached browser state and recover from broken client sessions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Browser-state recovery confirmation HTML.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_browser_state_recovery_confirmation_page()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_browser_state_recovery_confirmation_page(
            request_options=request_options
        )
        return _response.data

    async def legacy_browser_state_recovery_reset_action(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Requires same-origin confirmation through Origin or Referer, clears browser/site data and Supabase auth cookies, then redirects to login with browserStateReset=1.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_browser_state_recovery_reset_action()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_browser_state_recovery_reset_action(request_options=request_options)
        return _response.data

    async def legacy_serwist_service_worker_decommission_route(
        self, path: GetSerwistPathRequestPath, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for apps/web/src/app/serwist/[path]/route.ts. The Rust backend owns the Cloudflare cutover route by serving a no-store service worker that unregisters the legacy Serwist registration; sw.js.map returns deterministic source-map metadata and unknown artifacts return an empty 404.

        Parameters
        ----------
        path : GetSerwistPathRequestPath
            Single Serwist artifact path segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Decommission service worker or source-map metadata.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GetSerwistPathRequestPath

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_serwist_service_worker_decommission_route(
                path=GetSerwistPathRequestPath.SW_JS,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_serwist_service_worker_decommission_route(
            path, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_platform_health_probe(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegacyHealth:
        """
        Migrated replacement for apps/web/src/app/api/health/route.ts. Returns the same body and no-store cache behavior through the Rust backend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegacyHealth
            Legacy-compatible health response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_platform_health_probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_platform_health_probe(request_options=request_options)
        return _response.data

    async def root_time_tracking_grouped_session_export(
        self,
        *,
        ws_id: typing.Optional[str] = None,
        period: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeTrackingExportResponse:
        """
        Migrated replacement for apps/web/src/app/api/time-tracking/export/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token, requires a Tuturuuu root email and the root workspace, verifies workspace membership through the service-role Supabase REST adapter, preserves legacy query parsing and the 1000-row limit cap, forwards get_grouped_sessions_paginated through the caller Supabase token, and returns the legacy `{ data, pagination }` envelope. If the RPC path and JS-style recovery cannot produce rows, the backend returns the legacy empty-result shape.

        Parameters
        ----------
        ws_id : typing.Optional[str]
            Workspace UUID. The migrated route preserves the legacy root-workspace-only gate.

        period : typing.Optional[str]
            Grouping period forwarded to get_grouped_sessions_paginated.

        page : typing.Optional[int]
            Page number parsed with legacy parseInt-style coercion.

        limit : typing.Optional[int]
            Page size parsed with legacy parseInt-style coercion and capped at 1000.

        search : typing.Optional[str]
            Optional search term forwarded to the grouped sessions RPC when non-empty.

        start_date : typing.Optional[str]
            Optional start date filter forwarded to the grouped sessions RPC when non-empty.

        end_date : typing.Optional[str]
            Optional end date filter forwarded to the grouped sessions RPC when non-empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeTrackingExportResponse
            Grouped time tracking sessions and pagination metadata.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.root_time_tracking_grouped_session_export(
                period="day",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.root_time_tracking_grouped_session_export(
            ws_id=ws_id,
            period=period,
            page=page,
            limit=limit,
            search=search,
            start_date=start_date,
            end_date=end_date,
            request_options=request_options,
        )
        return _response.data

    async def discord_daily_report_cron_proxy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for apps/web/src/app/api/cron/discord/daily-report/route.ts. Requires the cron bearer token, then proxies a POST request to DISCORD_APP_DEPLOYMENT_URL/daily-report with Content-Type application/json and the same bearer token. The Rust backend preserves upstream JSON body and status passthrough, and returns the legacy invalid-JSON fallback when the Discord app response is not JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Discord app JSON response passthrough.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discord_daily_report_cron_proxy()


        asyncio.run(main())
        """
        _response = await self._raw_client.discord_daily_report_cron_proxy(request_options=request_options)
        return _response.data

    async def discord_wol_daily_reminder_cron_proxy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for apps/web/src/app/api/cron/discord/wol/daily/remind/route.ts. Requires the cron bearer token, then proxies a POST request to DISCORD_APP_DEPLOYMENT_URL/wol-reminder with Content-Type application/json and the same bearer token. The Rust backend preserves upstream JSON body and status passthrough, and returns the legacy invalid-JSON fallback when the Discord app response is not JSON.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Discord app JSON response passthrough.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discord_wol_daily_reminder_cron_proxy()


        asyncio.run(main())
        """
        _response = await self._raw_client.discord_wol_daily_reminder_cron_proxy(request_options=request_options)
        return _response.data

    async def legacy_compatible_mock_calendar_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CalendarMockResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/calendar/mock/route.ts. Returns the same deterministic mock calendar payload through the Rust backend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalendarMockResponse
            Deterministic mock calendar events.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_mock_calendar_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_mock_calendar_events(request_options=request_options)
        return _response.data

    async def public_otp_availability_settings(
        self,
        *,
        client: GetApiV1AuthOtpSettingsRequestClient,
        platform: typing.Optional[GetApiV1AuthOtpSettingsRequestPlatform] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OtpSettingsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/auth/otp/settings/route.ts. Validates the public client/platform query, reads WEB_OTP_ENABLED for web and tulearn clients, reads mobile OTP policy for mobile clients, preserves legacy wildcard CORS headers, fails open for non-mobile config failures, and fails closed for mobile policy failures.

        Parameters
        ----------
        client : GetApiV1AuthOtpSettingsRequestClient

        platform : typing.Optional[GetApiV1AuthOtpSettingsRequestPlatform]
            Required when client is mobile.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OtpSettingsResponse
            OTP availability for the requested public client.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GetApiV1AuthOtpSettingsRequestClient

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_otp_availability_settings(
                client=GetApiV1AuthOtpSettingsRequestClient.WEB,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.public_otp_availability_settings(
            client=client, platform=platform, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_abuse_intelligence_snapshot(
        self,
        *,
        limit: typing.Optional[int] = None,
        signal_limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureAbuseIntelligenceResponse:
        """
        Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/abuse-intelligence/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires root workspace view_infrastructure through the shared workspace permission helper, reads reputation subjects, activity signals, and step-up challenges through caller-token Supabase REST, reads active trust overrides through the service-role Supabase REST adapter, and preserves the legacy summary, topRiskySubjects sorting, limit/signalLimit parseInt-style caps, and auth/error bodies. POST remains legacy-owned until trust override mutations move behind Rust.

        Parameters
        ----------
        limit : typing.Optional[int]
            Legacy parseInt-style reputation subject limit; values below 1 fall back to 100 and values above 250 cap at 250.

        signal_limit : typing.Optional[int]
            Legacy parseInt-style activity signal limit; values below 1 fall back to 100 and values above 250 cap at 250.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureAbuseIntelligenceResponse
            Abuse reputation subjects, activity signals, step-up challenges, active trust overrides, and derived summary data.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_abuse_intelligence_snapshot()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_abuse_intelligence_snapshot(
            limit=limit, signal_limit=signal_limit, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_abuse_event_list(
        self,
        *,
        ip: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        success: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureAbuseEventsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/abuse-events/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, queries abuse_events with the caller token so RLS remains active, and preserves the legacy ip/type/success filters, page/pageSize parseInt-style range behavior, exact-count pagination, raw row list response shape, and auth/error bodies.

        Parameters
        ----------
        ip : typing.Optional[str]
            Optional substring filter for `ip_address`.

        type : typing.Optional[str]
            Optional exact filter for `event_type`.

        success : typing.Optional[str]
            Optional legacy boolean string filter; only `true` maps to true, every other present value maps to false.

        page : typing.Optional[int]
            Legacy parseInt-style one-based page number.

        page_size : typing.Optional[int]
            Legacy parseInt-style page size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureAbuseEventsResponse
            Raw abuse event rows plus the legacy pagination envelope.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_abuse_event_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_abuse_event_list(
            ip=ip, type=type, success=success, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_blocked_ip_list(
        self,
        *,
        status: typing.Optional[str] = None,
        ip: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1InfrastructureBlockedIpsResponse:
        """
        Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/blocked-ips/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, queries blocked_ips with the legacy unblocked_by_user embed and caller token so RLS remains active, and preserves the legacy status/ip filters, page/pageSize parseInt-style range behavior, exact-count pagination, raw row list response shape, and auth/error bodies. POST and DELETE remain legacy-owned until Redis cache mutation parity moves to Rust.

        Parameters
        ----------
        status : typing.Optional[str]
            Optional blocked IP status filter; `all` disables the status filter.

        ip : typing.Optional[str]
            Optional substring filter for `ip_address`.

        page : typing.Optional[int]
            Legacy parseInt-style one-based page number.

        page_size : typing.Optional[int]
            Legacy parseInt-style page size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1InfrastructureBlockedIpsResponse
            Raw blocked IP rows plus the legacy pagination envelope.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_blocked_ip_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_blocked_ip_list(
            status=status, ip=ip, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_active_suspension_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/suspensions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires the root workspace manage_workspace_roles permission through has_workspace_permission with the caller token, reads active user_suspensions rows through the service-role Supabase REST adapter, and returns the legacy raw row array. POST remains legacy-owned until suspension mutations move to Rust.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Raw active suspension rows ordered by suspended_at descending.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_active_suspension_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_active_suspension_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_email_blacklist_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/email-blacklist/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, and returns the raw email_blacklist rows ordered by created_at descending.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Raw email blacklist rows ordered by newest first.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_email_blacklist_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_email_blacklist_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_email_blacklist_creation(
        self,
        *,
        entry_type: PostApiV1InfrastructureEmailBlacklistRequestEntryType,
        value: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for the POST export in apps/web/src/app/api/v1/infrastructure/email-blacklist/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Forbidden body, validates the legacy Zod-shaped entry_type/value/reason payload, preserves the shared email/domain blacklist regex behavior, inserts email_blacklist rows with added_by_user_id from the revalidated caller, writes with the caller token so RLS remains active, maps PostgREST 23505 duplicates to 409, and returns the inserted row with status 201.

        Parameters
        ----------
        entry_type : PostApiV1InfrastructureEmailBlacklistRequestEntryType

        value : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Raw inserted email blacklist row.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            PostApiV1InfrastructureEmailBlacklistRequestEntryType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_email_blacklist_creation(
                entry_type=PostApiV1InfrastructureEmailBlacklistRequestEntryType.EMAIL,
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_email_blacklist_creation(
            entry_type=entry_type, value=value, reason=reason, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_email_blacklist_detail(
        self, entry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy detail-route root workspace gate quirk where non-root authenticated callers receive 401, reads the singular email_blacklist row with caller-token Supabase REST, and maps PostgREST PGRST116 to the legacy 404 body.

        Parameters
        ----------
        entry_id : str
            Email blacklist row identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Raw email blacklist row.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_email_blacklist_detail(
                entry_id="entryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_email_blacklist_detail(
            entry_id, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_email_blacklist_detail_update(
        self,
        entry_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy detail-route root workspace gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Unauthorized body, validates the legacy Zod-shaped optional reason payload, prefetches the singular email_blacklist row before updating, maps prefetch misses and errors to the legacy not-found body, updates with the caller token so RLS remains active, and returns the updated raw row.

        Parameters
        ----------
        entry_id : str
            Email blacklist row identifier.

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Raw updated email blacklist row.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_email_blacklist_detail_update(
                entry_id="entryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_email_blacklist_detail_update(
            entry_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_email_blacklist_detail_deletion(
        self, entry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse:
        """
        Migrated replacement for the DELETE export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Unauthorized body, prefetches the singular email_blacklist row with caller-token Supabase REST, maps prefetch misses and errors to the legacy not-found body, and deletes the row with the caller token.

        Parameters
        ----------
        entry_id : str
            Email blacklist row identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse
            Email blacklist row was deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_email_blacklist_detail_deletion(
                entry_id="entryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_email_blacklist_detail_deletion(
            entry_id, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_invoice_promotion_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bill-coupons/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy finance_invoices inner select and finance_invoices.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Finance invoice promotion rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_invoice_promotion_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_invoice_promotion_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_invoice_product_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bill-packages/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy finance_invoices inner select and finance_invoices.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Finance invoice product rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_invoice_product_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_invoice_product_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_class_attendance_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-attendance/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups!user_group_attendance_group_id_fkey inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group attendance rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_class_attendance_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_class_attendance_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_class_member_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-members/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups!workspace_user_roles_users_role_id_fkey inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace user group membership rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_class_member_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_class_member_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_class_package_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-packages/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group linked product rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_class_package_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_class_package_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_class_score_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-scores/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_users!user_indicators_user_id_fkey inner select and workspace_users.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User indicator rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_class_score_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_class_score_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_package_stock_change_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/package-stock-changes/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_products!product_id inner select and workspace_products.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Product stock change rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_package_stock_change_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_package_stock_change_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_student_feedback_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/student-feedbacks/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_users!user_feedbacks_user_id_fkey inner select and workspace_users.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User feedback rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_student_feedback_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_student_feedback_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_user_monthly_report_log_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-monthly-report-logs/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.external_user_monthly_report_logs_workspace_view through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User monthly report log rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_user_monthly_report_log_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_user_monthly_report_log_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_workspace_promotion_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/coupons/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.workspace_promotions through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace promotion rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_workspace_promotion_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_workspace_promotion_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_user_promotion_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-coupons/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.workspace_promotions to scope promotion ids, returns an empty `{ data, count }` page when the workspace has no promotions, reads private.user_linked_promotions through the server-owned Supabase REST adapter, reattaches the legacy `workspace_promotions: { ws_id }` relation object to each linked row, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User linked promotion rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_user_promotion_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_user_promotion_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_user_monthly_report_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-monthly-reports/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.external_user_monthly_reports_workspace_view through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User monthly report rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_user_monthly_report_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_user_monthly_report_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_finance_invoice_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bills/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so finance_invoices row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Finance invoice rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_finance_invoice_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_finance_invoice_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_class_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/classes/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so workspace_user_groups row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace user group rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_class_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_class_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_lesson_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/lessons/route.ts. The Rust backend preserves the legacy no-auth service-role export contract, reads private.user_group_posts with the workspace_user_groups inner ws_id filter, and preserves the required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group post rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_lesson_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_lesson_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_protected_mobile_version_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MobileVersionPolicies:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/mobile-versions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, reads the fixed root workspace mobile policy config IDs through the server-owned Supabase REST adapter, validates the same policy invariants as the legacy helper, and returns the legacy admin policy snapshot. PUT is also Rust-owned for policy writes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MobileVersionPolicies
            Current mobile version policy snapshot.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_mobile_version_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_mobile_version_policies(
            request_options=request_options
        )
        return _response.data

    async def legacy_compatible_protected_mobile_version_policy_write(
        self,
        *,
        ios: MobilePlatformVersionPolicyUpdate,
        android: MobilePlatformVersionPolicyUpdate,
        web_otp_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MobileVersionPoliciesUpdateResponse:
        """
        Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/mobile-versions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, validates and normalizes the legacy mobile policy payload, upserts the nine root workspace policy config rows through the server-owned Supabase REST adapter, and returns the legacy success, invalid body, invalid policy, and save failure bodies.

        Parameters
        ----------
        ios : MobilePlatformVersionPolicyUpdate

        android : MobilePlatformVersionPolicyUpdate

        web_otp_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MobileVersionPoliciesUpdateResponse
            Mobile version policies were saved.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MobilePlatformVersionPolicyUpdate

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_mobile_version_policy_write(
                ios=MobilePlatformVersionPolicyUpdate(),
                android=MobilePlatformVersionPolicyUpdate(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_mobile_version_policy_write(
            ios=ios, android=android, web_otp_enabled=web_otp_enabled, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_package_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/packages/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_inventory workspace permission through the shared workspace permission resolver, reads workspace_products through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace product rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_package_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_package_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_inventory_product_price_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-prices/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_products through the service-role Supabase REST adapter with the workspace_products inner workspace filter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Inventory product rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_inventory_product_price_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_inventory_product_price_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_inventory_unit_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-units/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_units through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Inventory unit rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_inventory_unit_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_inventory_unit_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_warehouse_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/warehouses/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_warehouses through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Warehouse rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_warehouse_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_warehouse_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_product_category_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-categories/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so product_categories row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Product category rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_product_category_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_product_category_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_role_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/roles/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so workspace_user_groups row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace user group rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_role_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_role_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_score_name_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/score-names/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so user_group_metrics row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            User group metric rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_score_name_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_score_name_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_transaction_category_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/transaction-categories/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so transaction_categories row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Transaction category rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_transaction_category_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_transaction_category_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_protected_timezone_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TimezoneRow]:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/timezones/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, reads private.timezones through the server-owned private-schema Supabase REST adapter, preserves value ordering, and returns the legacy raw timezone row array.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TimezoneRow]
            Timezone rows ordered by value.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_timezone_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_timezone_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_protected_timezone_creation(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        abbr: typing.Optional[str] = OMIT,
        offset: typing.Optional[float] = OMIT,
        isdst: typing.Optional[bool] = OMIT,
        text: typing.Optional[str] = OMIT,
        utc: typing.Optional[TimezoneCreateRequestUtc] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimezonesMessage:
        """
        Migrated replacement for the POST export in apps/web/src/app/api/v1/infrastructure/timezones/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, normalizes the legacy writable timezone fields, omits missing or null IDs so the database default generates a UUID, inserts private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and create failure bodies.

        Parameters
        ----------
        id : typing.Optional[str]
            Optional timezone UUID. Missing or null values use the database UUID default.

        value : typing.Optional[str]

        abbr : typing.Optional[str]

        offset : typing.Optional[float]

        isdst : typing.Optional[bool]

        text : typing.Optional[str]

        utc : typing.Optional[TimezoneCreateRequestUtc]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimezonesMessage
            Timezone was created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_timezone_creation()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_timezone_creation(
            id=id,
            value=value,
            abbr=abbr,
            offset=offset,
            isdst=isdst,
            text=text,
            utc=utc,
            request_options=request_options,
        )
        return _response.data

    async def legacy_compatible_protected_timezone_update(
        self,
        timezone_id: str,
        *,
        value: typing.Optional[str] = OMIT,
        abbr: typing.Optional[str] = OMIT,
        offset: typing.Optional[float] = OMIT,
        isdst: typing.Optional[bool] = OMIT,
        text: typing.Optional[str] = OMIT,
        utc: typing.Optional[TimezoneWriteRequestUtc] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimezonesMessage:
        """
        Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/timezones/[timezoneId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, normalizes the legacy writable timezone fields, patches private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and update failure bodies.

        Parameters
        ----------
        timezone_id : str

        value : typing.Optional[str]

        abbr : typing.Optional[str]

        offset : typing.Optional[float]

        isdst : typing.Optional[bool]

        text : typing.Optional[str]

        utc : typing.Optional[TimezoneWriteRequestUtc]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimezonesMessage
            Timezone was updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_timezone_update(
                timezone_id="timezoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_timezone_update(
            timezone_id,
            value=value,
            abbr=abbr,
            offset=offset,
            isdst=isdst,
            text=text,
            utc=utc,
            request_options=request_options,
        )
        return _response.data

    async def legacy_compatible_protected_timezone_deletion(
        self, timezone_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TimezonesMessage:
        """
        Migrated replacement for the DELETE export in apps/web/src/app/api/v1/infrastructure/timezones/[timezoneId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, deletes private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and delete failure bodies.

        Parameters
        ----------
        timezone_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimezonesMessage
            Timezone was deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_protected_timezone_deletion(
                timezone_id="timezoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_protected_timezone_deletion(
            timezone_id, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_payment_method_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/payment-methods/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_transactions workspace permission through the shared workspace permission resolver, reads private.workspace_wallets through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace wallet rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_payment_method_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_payment_method_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_wallet_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/wallets/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_transactions workspace permission through the shared workspace permission resolver, reads private.workspace_wallets through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Workspace wallet rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_wallet_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_wallet_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_wallet_transaction_export_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InfrastructurePaginatedRowsResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/wallet-transactions/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to the get_wallet_transactions_with_permissions RPC with the legacy p_ws_id, p_limit, p_offset, p_order_by=taken_at, p_order_direction=DESC, and p_include_count=true payload, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset behavior, raw RPC row list, first-row total_count extraction, and legacy error body.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter the legacy infrastructure export table.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructurePaginatedRowsResponse
            Wallet transaction RPC rows plus total count from the first row total_count field.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_wallet_transaction_export_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_wallet_transaction_export_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_workspace_user_status_change_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserStatusChangesResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-status-changes/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to Supabase REST so workspace_user_status_changes row-level security remains active, preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body. The server-owned service-role credential is used only as the PostgREST apikey and is never exposed to browsers.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter workspace_user_status_changes rows.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserStatusChangesResponse
            Workspace user status change rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_workspace_user_status_change_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_workspace_user_status_change_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_workspace_users_list(
        self,
        *,
        ws_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceUsersResponse:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/users/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to Supabase REST so workspace_users row-level security remains active, preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body. The server-owned service-role credential is used only as the PostgREST apikey and is never exposed to browsers.

        Parameters
        ----------
        ws_id : str
            Workspace identifier used to filter workspace_users rows.

        limit : typing.Optional[int]
            Legacy page size parsed with Number.parseInt semantics.

        offset : typing.Optional[int]
            Legacy zero-based row offset parsed with Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceUsersResponse
            Workspace user rows and exact total count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_workspace_users_list(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_workspace_users_list(
            ws_id=ws_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def mobile_version_policy_check(
        self,
        *,
        platform: GetApiV1MobileVersionCheckRequestPlatform,
        version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MobileVersionCheck:
        """
        Migrated replacement for the GET export in apps/web/src/app/api/v1/mobile/version-check/route.ts. This public endpoint validates platform/version query parameters, reads the fixed root workspace mobile policy config IDs through the server-owned Supabase REST adapter, and returns the legacy mobile update recommendation payload with wildcard CORS headers.

        Parameters
        ----------
        platform : GetApiV1MobileVersionCheckRequestPlatform

        version : str
            Strict x.y.z semantic version without prerelease or build metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MobileVersionCheck
            Mobile version policy evaluation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GetApiV1MobileVersionCheckRequestPlatform

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobile_version_policy_check(
                platform=GetApiV1MobileVersionCheckRequestPlatform.IOS,
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mobile_version_policy_check(
            platform=platform, version=version, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_vietnamese_holiday_list(
        self, *, year: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VietnameseHoliday]:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/route.ts GET. The Rust backend reads Vietnamese holiday rows through the server-owned Supabase REST adapter, preserves the optional parseInt-style year filter, and orders rows by date ascending.

        Parameters
        ----------
        year : typing.Optional[str]
            Optional calendar year filter. The legacy route used JavaScript parseInt behavior, so numeric prefixes such as 2026abc still filter year 2026.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VietnameseHoliday]
            Ordered holiday rows.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_vietnamese_holiday_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_vietnamese_holiday_list(
            year=year, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_vietnamese_holiday_create(
        self, *, date: str, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VietnameseHoliday:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/route.ts POST. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, preserves the holiday date/name validation and duplicate-date response, and inserts with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.

        Parameters
        ----------
        date : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VietnameseHoliday
            Holiday row created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_vietnamese_holiday_create(
                date="2026-01-01",
                name="New Year",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_vietnamese_holiday_create(
            date=date, name=name, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_vietnamese_holiday_bulk_import(
        self,
        *,
        holidays: typing.Sequence[HolidayBulkImportItem],
        replace_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HolidayBulkImportResponse:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/bulk/route.ts POST. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, validates 1-100 holiday date/name rows and the optional replaceExisting flag, deletes existing holidays for affected years when requested, then upserts with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.

        Parameters
        ----------
        holidays : typing.Sequence[HolidayBulkImportItem]

        replace_existing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayBulkImportResponse
            Holiday rows were imported.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HolidayBulkImportItem

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_vietnamese_holiday_bulk_import(
                holidays=[
                    HolidayBulkImportItem(
                        date="2026-01-01",
                        name="New Year",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_vietnamese_holiday_bulk_import(
            holidays=holidays, replace_existing=replace_existing, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_vietnamese_holiday_update(
        self,
        holiday_id: str,
        *,
        date: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VietnameseHoliday:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/[holidayId]/route.ts PUT. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, validates optional date/name updates, checks row existence and duplicate-date conflicts, and updates with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.

        Parameters
        ----------
        holiday_id : str
            Vietnamese holiday row id.

        date : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VietnameseHoliday
            Holiday row updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_vietnamese_holiday_update(
                holiday_id="holidayId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_vietnamese_holiday_update(
            holiday_id, date=date, name=name, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_vietnamese_holiday_delete(
        self, holiday_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HolidayDeleteResponse:
        """
        Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/[holidayId]/route.ts DELETE. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, and deletes with the caller's Supabase token so vietnamese_holidays RLS stays active. A successful Supabase delete preserves the satellite response even when no row matched.

        Parameters
        ----------
        holiday_id : str
            Vietnamese holiday row id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayDeleteResponse
            Holiday delete request succeeded.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_vietnamese_holiday_delete(
                holiday_id="holidayId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_vietnamese_holiday_delete(
            holiday_id, request_options=request_options
        )
        return _response.data

    async def disabled_grouped_score_names_infrastructure_migration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/migrate/grouped-score-names/route.ts. The legacy migration is no longer available because the backing user_group_indicators table was removed; the Rust route preserves the development-only guard and disabled 410 response.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_grouped_score_names_infrastructure_migration()


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_grouped_score_names_infrastructure_migration(
            request_options=request_options
        )
        return _response.data

    async def disabled_infrastructure_batch_migration_read(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported GET. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-fetch behavior.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_infrastructure_batch_migration_read(
                migration="migration",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_infrastructure_batch_migration_read(
            migration, request_options=request_options
        )
        return _response.data

    async def disabled_infrastructure_batch_migration_action(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported POST. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving one-off admin migration actions.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_infrastructure_batch_migration_action(
                migration="migration",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_infrastructure_batch_migration_action(
            migration, request_options=request_options
        )
        return _response.data

    async def disabled_infrastructure_batch_migration_write(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported PUT. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-upsert behavior.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_infrastructure_batch_migration_write(
                migration="migration",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_infrastructure_batch_migration_write(
            migration, request_options=request_options
        )
        return _response.data

    async def disabled_infrastructure_batch_migration_patch(
        self, migration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported PATCH. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-update behavior.

        Parameters
        ----------
        migration : str
            Legacy infrastructure batch migration slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_infrastructure_batch_migration_patch(
                migration="migration",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_infrastructure_batch_migration_patch(
            migration, request_options=request_options
        )
        return _response.data

    async def disabled_workspace_product_category_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/products/categories/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_product_category_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_product_category_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def disabled_workspace_product_unit_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/products/units/migrate/route.ts. The legacy private inventory write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_product_unit_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_product_unit_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def disabled_workspace_transaction_category_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/transactions/categories/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_transaction_category_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_transaction_category_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def disabled_workspace_user_indicator_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/users/indicators/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_user_indicator_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_user_indicator_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def disabled_workspace_user_indicator_group_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/users/indicators/groups/migrate/route.ts. The legacy private RPC write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_user_indicator_group_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_user_indicator_group_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def disabled_workspace_wallet_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/wallets/migrate/route.ts. The legacy private wallet write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_wallet_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_wallet_migration(ws_id, request_options=request_options)
        return _response.data

    async def disabled_workspace_wallet_transaction_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/wallets/transactions/migrate/route.ts. The legacy finance write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disabled_workspace_wallet_transaction_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabled_workspace_wallet_transaction_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def retired_workspace_encryption_migration_status(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/encryption/migrate/route.ts. The legacy admin calendar-event encryption status reader is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_workspace_encryption_migration_status(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_workspace_encryption_migration_status(
            ws_id, request_options=request_options
        )
        return _response.data

    async def retired_workspace_encryption_event_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/encryption/migrate/route.ts. The legacy admin calendar-event encryption mutation is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_workspace_encryption_event_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_workspace_encryption_event_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def retired_workspace_storage_provider_migration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/storage/migrate/route.ts. The legacy provider-to-provider storage migration mutation is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier or alias.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_workspace_storage_provider_migration(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_workspace_storage_provider_migration(
            ws_id, request_options=request_options
        )
        return _response.data

    async def retired_workspace_api_key_migration_export(
        self, ws_id: str, module: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Terminal decommission replacement for apps/web/src/app/api/v2/workspaces/[wsId]/migrate/[module]/route.ts. The legacy broad Supabase admin export reader is intentionally unavailable in the Rust backend and returns 410 in all environments.

        Parameters
        ----------
        ws_id : str
            Workspace identifier.

        module : str
            Legacy migration export module slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retired_workspace_api_key_migration_export(
                ws_id="wsId",
                module="module",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retired_workspace_api_key_migration_export(
            ws_id, module, request_options=request_options
        )
        return _response.data

    async def legacy_compatible_user_field_type_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserFieldTypes:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/users/fields/types/route.ts. The effective legacy behavior is a deterministic static list, so the Rust route returns the same ordered payload without opening a Supabase admin client.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserFieldTypes
            Ordered user field type identifiers.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_user_field_type_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_user_field_type_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_devbox_cache_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevboxCacheListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/devboxes/cache/route.ts GET. The Rust backend accepts Tuturuuu CLI app-session Bearer tokens targeting platform with both internal-app:session and cli:access scopes, or browser/non-app-session Supabase credentials revalidated with Supabase Auth. Callers must be root workspace MEMBERs. The route currently preserves the legacy empty cache list body while other devbox mutation routes remain legacy-owned.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevboxCacheListResponse
            Devbox cache entries visible to the caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_devbox_cache_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_devbox_cache_list(request_options=request_options)
        return _response.data

    async def legacy_compatible_devbox_cache_prune_request(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevboxCachePruneResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/devboxes/cache/prune/route.ts POST. The Rust backend uses the same auth boundary as the cache list route: platform CLI app-session Bearer tokens with cli:access, or browser/non-app-session Supabase credentials revalidated with Supabase Auth, followed by a root workspace MEMBER check. The current legacy behavior only acknowledges the prune request and does not mutate private devbox tables.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevboxCachePruneResponse
            Devbox cache prune request was accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.legacy_compatible_devbox_cache_prune_request()


        asyncio.run(main())
        """
        _response = await self._raw_client.legacy_compatible_devbox_cache_prune_request(request_options=request_options)
        return _response.data

    async def current_user_default_workspace(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[CurrentUserDefaultWorkspaceResponse]:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/default-workspace/route.ts GET. The Rust backend accepts current-user app-session tokens or revalidated browser Supabase sessions, reads the authenticated user's default workspace through Supabase REST, falls back to the personal workspace when the saved default is missing or inaccessible, and preserves the legacy read-side fallback that returns null when workspace data cannot be resolved.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[CurrentUserDefaultWorkspaceResponse]
            The current user's default or personal workspace, or null when none can be resolved.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_default_workspace()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_default_workspace(request_options=request_options)
        return _response.data

    async def update_current_user_default_workspace(
        self, *, workspace_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserDefaultWorkspacePatchResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/default-workspace/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, accepts `{ workspaceId: uuid | null }`, verifies workspace membership before setting a UUID, clears the default workspace when the value is null, and writes user_private_details with the caller token so RLS stays active.

        Parameters
        ----------
        workspace_id : typing.Optional[str]
            Set a workspace UUID that the caller belongs to, or null to clear the saved default workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserDefaultWorkspacePatchResponse
            Default workspace updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_current_user_default_workspace()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_current_user_default_workspace(
            workspace_id=workspace_id, request_options=request_options
        )
        return _response.data

    async def current_user_calendar_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserCalendarSettings:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/calendar-settings/route.ts GET. The Rust backend accepts calendar app-session tokens or revalidated browser Supabase sessions, reads timezone, first_day_of_week, and time_format from user_private_details, defaults missing values to `auto`, and preserves the legacy private success cache directive.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserCalendarSettings
            Calendar settings for the authenticated caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_calendar_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_calendar_settings(request_options=request_options)
        return _response.data

    async def update_current_user_calendar_settings(
        self,
        *,
        timezone: typing.Optional[str] = OMIT,
        first_day_of_week: typing.Optional[CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek] = OMIT,
        time_format: typing.Optional[CurrentUserCalendarSettingsPatchRequestTimeFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CurrentUserCalendarSettings:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/calendar-settings/route.ts PATCH. The Rust backend accepts calendar app-session tokens or revalidated browser Supabase sessions, validates the legacy timezone, first_day_of_week, and time_format payload fields, ignores unknown fields, updates only the authenticated user's user_private_details row, and returns the selected calendar settings with missing values defaulted to `auto`.

        Parameters
        ----------
        timezone : typing.Optional[str]

        first_day_of_week : typing.Optional[CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek]

        time_format : typing.Optional[CurrentUserCalendarSettingsPatchRequestTimeFormat]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserCalendarSettings
            Updated calendar settings for the authenticated caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_current_user_calendar_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_current_user_calendar_settings(
            timezone=timezone,
            first_day_of_week=first_day_of_week,
            time_format=time_format,
            request_options=request_options,
        )
        return _response.data

    async def current_user_linked_identities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserIdentitiesResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/identities/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, intentionally ignores Tuturuuu app-session tokens, extracts the Auth JS-compatible `identities` array from the revalidated Supabase user JSON, and returns the legacy `{ identities, canUnlink }` payload with the private cache directive.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserIdentitiesResponse
            Linked Supabase Auth identities for the current user.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_linked_identities()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_linked_identities(request_options=request_options)
        return _response.data

    async def update_current_user_full_name(
        self, *, full_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserFullNamePatchMessage:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/full-name/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, requires a JSON full_name string whose trimmed length is 1 to 100 UTF-16 code units, and upserts user_private_details with user_id fixed to the authenticated user through Supabase REST using the caller token.

        Parameters
        ----------
        full_name : str
            The Rust route trims this value before validating and persisting it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserFullNamePatchMessage
            Full name updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_current_user_full_name(
                full_name="Ada Lovelace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_current_user_full_name(
            full_name=full_name, request_options=request_options
        )
        return _response.data

    async def current_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CurrentUserProfile:
        """
        Migrated replacement for apps/web/src/app/api/v1/users/me/profile/route.ts. The Rust backend verifies Tuturuuu app-session JWTs in native and Cloudflare Worker runtimes, then reads users and user_private_details through the server-owned Supabase REST adapter with the service-role key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUserProfile
            Token-derived current user profile preview.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.current_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.current_user_profile(request_options=request_options)
        return _response.data

    async def update_current_user_profile(
        self,
        *,
        display_name: typing.Optional[str] = OMIT,
        bio: typing.Optional[str] = OMIT,
        avatar_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfileUpdateResponse:
        """
        Migrated profile mutation. Authenticates the same app-session sources as GET, enforces same-origin confirmation for cookie-authenticated mutations, validates the legacy display_name/bio/avatar_url JSON shape, and updates the users row through the server-owned Supabase REST adapter.

        Parameters
        ----------
        display_name : typing.Optional[str]

        bio : typing.Optional[str]

        avatar_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileUpdateResponse
            Profile updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_current_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_current_user_profile(
            display_name=display_name, bio=bio, avatar_url=avatar_url, request_options=request_options
        )
        return _response.data

    async def create_support_inquiry(
        self,
        *,
        name: str,
        email: str,
        type: CreateSupportInquiryRequestType,
        product: CreateSupportInquiryRequestProduct,
        subject: str,
        message: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSupportInquiryResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inquiries/route.ts. The Rust backend verifies Tuturuuu app-session JWTs, enforces same-origin confirmation for cookie-authenticated mutations, validates the legacy inquiry JSON shape and field limits, then inserts support_inquiries with creator_id from the resolved app-session user through the server-owned Supabase REST adapter.

        Parameters
        ----------
        name : str

        email : str

        type : CreateSupportInquiryRequestType

        product : CreateSupportInquiryRequestProduct

        subject : str

        message : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSupportInquiryResponse
            Support inquiry created.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            CreateSupportInquiryRequestProduct,
            CreateSupportInquiryRequestType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.create_support_inquiry(
                name="name",
                email="email",
                type=CreateSupportInquiryRequestType.BUG,
                product=CreateSupportInquiryRequestProduct.WEB,
                subject="subject",
                message="message",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_support_inquiry(
            name=name,
            email=email,
            type=type,
            product=product,
            subject=subject,
            message=message,
            request_options=request_options,
        )
        return _response.data

    async def update_support_inquiry_flags(
        self,
        id: str,
        *,
        is_read: typing.Optional[bool] = OMIT,
        is_resolved: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSupportInquiryResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/inquiries/[id]/route.ts. The Rust backend validates the legacy `is_read` and `is_resolved` boolean update payload, revalidates the browser Supabase session, requires a Tuturuuu or XWF email domain, and updates support_inquiries through the server-owned Supabase REST adapter with service-role authority.

        Parameters
        ----------
        id : str
            Support inquiry identifier.

        is_read : typing.Optional[bool]

        is_resolved : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSupportInquiryResponse
            Support inquiry updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_support_inquiry_flags(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_support_inquiry_flags(
            id, is_read=is_read, is_resolved=is_resolved, request_options=request_options
        )
        return _response.data

    async def set_locale_preference_cookie(
        self,
        *,
        locale: PostApiV1InfrastructureLanguagesRequestLocale,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreferenceSuccess:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/languages/route.ts. Preserves legacy validation responses and sets NEXT_LOCALE for supported locales.

        Parameters
        ----------
        locale : PostApiV1InfrastructureLanguagesRequestLocale

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Locale cookie was set.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PostApiV1InfrastructureLanguagesRequestLocale

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.set_locale_preference_cookie(
                locale=PostApiV1InfrastructureLanguagesRequestLocale.EN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_locale_preference_cookie(locale=locale, request_options=request_options)
        return _response.data

    async def clear_locale_preference_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Locale cookie was cleared.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clear_locale_preference_cookie()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_locale_preference_cookie(request_options=request_options)
        return _response.data

    async def set_sidebar_collapsed_preference_cookie(
        self, *, collapsed: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/sidebar/route.ts. Preserves the legacy permissive JSON value behavior for sidebar-collapsed.

        Parameters
        ----------
        collapsed : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar collapsed cookie was set.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.set_sidebar_collapsed_preference_cookie(
                collapsed={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_sidebar_collapsed_preference_cookie(
            collapsed=collapsed, request_options=request_options
        )
        return _response.data

    async def clear_sidebar_collapsed_preference_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar collapsed cookie was cleared.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clear_sidebar_collapsed_preference_cookie()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_sidebar_collapsed_preference_cookie(request_options=request_options)
        return _response.data

    async def set_sidebar_size_preference_cookies(
        self, *, sidebar: typing.Any, main: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Migrated replacement for apps/web/src/app/api/v1/infrastructure/sidebar/sizes/route.ts. Preserves legacy validation and writes sidebar-size plus main-content-size cookies.

        Parameters
        ----------
        sidebar : typing.Any

        main : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar size cookies were set.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.set_sidebar_size_preference_cookies(
                sidebar={"key": "value"},
                main={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_sidebar_size_preference_cookies(
            sidebar=sidebar, main=main, request_options=request_options
        )
        return _response.data

    async def clear_sidebar_size_preference_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PreferenceSuccess:
        """
        Preserves the legacy DELETE behavior, which clears sidebar-size only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreferenceSuccess
            Sidebar size cookie was cleared.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clear_sidebar_size_preference_cookie()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_sidebar_size_preference_cookie(request_options=request_options)
        return _response.data

    async def workspace_mention_emails(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceMentionEmailsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/Mention/route.ts GET. The Rust backend preserves the legacy path casing, revalidates a normal Supabase browser session or non-app-session Bearer token, requires the caller to be a `MEMBER` in the exact requested workspace, reads `workspace_users.email` with the caller token, and keeps the legacy `{ error }` response bodies for auth, membership, and Supabase failures.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceMentionEmailsResponse
            Workspace user email addresses for mention suggestions.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_mention_emails(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_mention_emails(ws_id, request_options=request_options)
        return _response.data

    async def workspace_habits_feature_access(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceHabitsAccessResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/habits/access/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves `internal`, `personal`, UUID, and direct handle workspace identifiers, requires exact `MEMBER` workspace membership through the service-role Supabase REST adapter, reads `ENABLE_HABITS` from `workspace_secrets`, and preserves the legacy exact `value === "true"` enabled contract.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceHabitsAccessResponse
            Whether the habits feature is enabled for the workspace.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_habits_feature_access(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_habits_feature_access(ws_id, request_options=request_options)
        return _response.data

    async def workspace_mobile_module_flags(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceMobileModuleFlagsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/mobile/module-flags/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves the legacy `internal` workspace slug, requires workspace membership through a caller-token `workspace_members` read, reads `MOBILE_HIDE_EXPERIMENTAL_MODULES` and `MOBILE_HIDDEN_MODULES` from `workspace_secrets` through the server-owned Supabase REST adapter, preserves JSON-array and comma-separated hidden-module parsing, and returns the sorted legacy `hiddenModuleIds` payload with the private cache directive.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceMobileModuleFlagsResponse
            Sorted mobile module IDs hidden for the workspace caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_mobile_module_flags(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_mobile_module_flags(ws_id, request_options=request_options)
        return _response.data

    async def workspace_post_permissions(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspacePostPermissionsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/posts/permissions/route.ts GET. The Rust backend keeps the legacy quiet-failure contract by returning `{ canApprovePosts: false, canForceSendPosts: false }` for missing auth, inaccessible workspaces, permission RPC failures, or missing permissions. When a Supabase browser session or non-app-session Bearer token resolves, it calls the server-owned `has_workspace_permission` RPC for the workspace `approve_posts` permission and the root workspace `manage_workspace_roles` permission.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspacePostPermissionsResponse
            Workspace post permission flags. Failures are represented as false flags for legacy compatibility.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_post_permissions(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_post_permissions(ws_id, request_options=request_options)
        return _response.data

    async def workspace_course_modules(
        self,
        ws_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EducationCourseModuleListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/course-modules/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves the workspace with the shared permission helper, requires the `ai_lab` permission and enabled `ENABLE_EDUCATION` workspace secret, then reads workspace course modules through the server-owned Supabase REST adapter with legacy page, pageSize, and q query parsing.

        Parameters
        ----------
        ws_id : str

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        q : typing.Optional[str]
            Optional case-insensitive module-name search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EducationCourseModuleListResponse
            Paginated workspace course module rows.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_course_modules(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_course_modules(
            ws_id, page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    async def quiz_set_linked_course_modules(
        self,
        ws_id: str,
        set_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EducationCourseModuleListResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/quiz-sets/[setId]/linked-modules/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves `ai_lab` workspace access, requires the enabled `ENABLE_EDUCATION` secret, verifies the quiz set belongs to the resolved workspace before reading links, and returns the legacy paginated linked-module envelope.

        Parameters
        ----------
        ws_id : str

        set_id : str

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        q : typing.Optional[str]
            Optional case-insensitive linked-module name search.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EducationCourseModuleListResponse
            Paginated course modules linked to the quiz set.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.quiz_set_linked_course_modules(
                ws_id="wsId",
                set_id="setId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.quiz_set_linked_course_modules(
            ws_id, set_id, page=page, page_size=page_size, q=q, request_options=request_options
        )
        return _response.data

    async def workspace_education_access(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceEducationAccessResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/education/access/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, mirrors getPermissions-compatible workspace permission resolution for `ai_lab`, reads the `ENABLE_EDUCATION` workspace secret through the server-owned Supabase REST adapter, and preserves the legacy access-probe contract: invalid workspaces, missing workspace access, disabled education secrets, missing permission, permission lookup failures, and secret lookup failures all return `{ enabled: false }` with HTTP 200.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceEducationAccessResponse
            Education feature access result for the authenticated workspace caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_education_access(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_education_access(ws_id, request_options=request_options)
        return _response.data

    async def workspace_finance_budget_status(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FinanceBudgetStatusResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/budgets/status/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `manage_finance` through `has_workspace_permission`, calls `get_budget_status` with the server-owned service-role credential, returns the raw legacy RPC payload, and preserves the legacy Unauthorized, Insufficient permissions, and Error fetching budget status bodies.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceBudgetStatusResponse
            Raw budget status rows returned by the legacy get_budget_status RPC.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_finance_budget_status(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_finance_budget_status(ws_id, request_options=request_options)
        return _response.data

    async def workspace_finance_balance_chart_point(
        self,
        ws_id: str,
        *,
        date: str,
        include_confidential: typing.Optional[
            GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceChartBalanceResponse:
        """
        Migrated replacement for apps/web/src/app/api/workspaces/[wsId]/finance/charts/balance/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_finance_stats` through `has_workspace_permission`, preserves the legacy required `date` query and `includeConfidential` boolean parsing, calls `get_wallet_balance_at_date`, returns the legacy `{ balance, date }` shape, and preserves the legacy Unauthorized, Forbidden, invalid query, and balance lookup error bodies.

        Parameters
        ----------
        ws_id : str

        date : str
            Date passed through to `get_wallet_balance_at_date`.

        include_confidential : typing.Optional[GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceChartBalanceResponse
            Balance value at the requested date.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_finance_balance_chart_point(
                ws_id="wsId",
                date="date",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_finance_balance_chart_point(
            ws_id, date=date, include_confidential=include_confidential, request_options=request_options
        )
        return _response.data

    async def workspace_finance_debt_and_loan_summary(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FinanceDebtSummaryResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/debts/summary/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `manage_finance` through `has_workspace_permission`, calls private-schema `get_debt_loan_summary` with `_actor_id` and `_ws_id` using the server-owned service-role credential, returns the first legacy RPC row or the legacy zero summary, and preserves the legacy Unauthorized, Insufficient permissions, and Error fetching debt/loan summary bodies.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceDebtSummaryResponse
            Debt and loan summary for the workspace caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_finance_debt_and_loan_summary(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_finance_debt_and_loan_summary(
            ws_id, request_options=request_options
        )
        return _response.data

    async def workspace_finance_filter_users(
        self,
        ws_id: str,
        *,
        type: typing.Optional[GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceFilterUsersResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/filter-users/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_transactions` through `has_workspace_permission`, preserves the legacy `type` query branch behavior, reads transaction and invoice creator filters with the server-owned service-role credential, keeps normal workspace user reads on the caller token when present, and preserves the legacy Unauthorized and branch-specific failure bodies.

        Parameters
        ----------
        ws_id : str

        type : typing.Optional[GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType]
            Filter source. Unknown values fall back to workspace users.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceFilterUsersResponse
            User rows for workspace user, transaction creator, or invoice creator filters.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_finance_filter_users(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_finance_filter_users(
            ws_id, type=type, request_options=request_options
        )
        return _response.data

    async def workspace_finance_subscription_invoice_context(
        self,
        ws_id: str,
        *,
        user_id: typing.Optional[str] = None,
        month: typing.Optional[str] = None,
        group_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceSubscriptionInvoiceContextResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/invoices/subscription/context/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `create_invoices` through `has_workspace_permission`, preserves the legacy query short-circuit for missing `userId`, `month`, or `groupIds`, validates requested student groups inside the workspace, reads month-scoped attendance and completed subscription invoice coverage with the server-owned service-role credential, returns the legacy attendance and latest paid invoice context shape, and preserves the legacy Unauthorized and Error fetching subscription invoice context bodies.

        Parameters
        ----------
        ws_id : str

        user_id : typing.Optional[str]

        month : typing.Optional[str]
            Month identifier used to build the attendance date range.

        group_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Repeated group IDs to validate and inspect for subscription context.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceSubscriptionInvoiceContextResponse
            Month attendance rows and latest completed invoice coverage per valid group.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_finance_subscription_invoice_context(
                ws_id="wsId",
                month="2026-06",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_finance_subscription_invoice_context(
            ws_id, user_id=user_id, month=month, group_ids=group_ids, request_options=request_options
        )
        return _response.data

    async def workspace_upcoming_recurring_finance_transactions(
        self,
        ws_id: str,
        *,
        days_ahead: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceUpcomingRecurringTransactionsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/recurring-transactions/upcoming/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_transactions` through `has_workspace_permission`, preserves JavaScript `Number.parseInt(..., 10)` handling for `daysAhead` with a fallback of 30, calls `get_upcoming_recurring_transactions`, and preserves the legacy `{ upcomingTransactions }`, Unauthorized, and Failed to fetch upcoming recurring transactions bodies. This migrates only the upcoming transactions route; recurring transaction collection and detail mutations remain legacy-owned.

        Parameters
        ----------
        ws_id : str

        days_ahead : typing.Optional[int]
            Number of days ahead parsed with JavaScript Number.parseInt semantics.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceUpcomingRecurringTransactionsResponse
            Upcoming recurring transactions visible to the workspace caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_upcoming_recurring_finance_transactions(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_upcoming_recurring_finance_transactions(
            ws_id, days_ahead=days_ahead, request_options=request_options
        )
        return _response.data

    async def workspace_settings_permission_flags(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceSettingsPermissionsResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/settings/permissions/route.ts GET. The Rust backend accepts current-user satellite app sessions or revalidates a normal Supabase browser session with Supabase Auth, resolves personal and workspace handles, verifies workspace access, mirrors getPermissions-style role/default/creator/admin behavior, and returns the four shared settings permission flags.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSettingsPermissionsResponse
            Workspace settings permission flags for the authenticated caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_settings_permission_flags(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_settings_permission_flags(ws_id, request_options=request_options)
        return _response.data

    async def workspace_setting_permission_check(
        self, ws_id: str, *, permission: str, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspacePermissionCheckResponse:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/settings/permissions/check/route.ts GET. The Rust backend accepts current-user satellite app sessions or revalidates a normal Supabase browser session with Supabase Auth, ignores the legacy userId query parameter, resolves personal and workspace handles, verifies workspace access, and mirrors getPermissions-style role/default/creator/admin behavior before returning `{ hasPermission }`.

        Parameters
        ----------
        ws_id : str

        permission : str
            Workspace permission identifier to check.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspacePermissionCheckResponse
            Permission check result for the authenticated workspace caller.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_setting_permission_check(
                ws_id="wsId",
                permission="permission",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_setting_permission_check(
            ws_id, permission=permission, request_options=request_options
        )
        return _response.data

    async def removed_direct_group_check_email_sender(
        self, ws_id: str, group_id: str, post_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/user-groups/[groupId]/group-checks/[postId]/email/route.ts. Direct post email sending was removed; emails are sent by the system queue after approval.

        Parameters
        ----------
        ws_id : str

        group_id : str

        post_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.removed_direct_group_check_email_sender(
                ws_id="wsId",
                group_id="groupId",
                post_id="postId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removed_direct_group_check_email_sender(
            ws_id, group_id, post_id, request_options=request_options
        )
        return _response.data

    async def workspace_slides_collection_placeholder(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/slides/route.ts. Preserves the current placeholder contract while protected slide data access remains unimplemented.

        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_slides_collection_placeholder(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_slides_collection_placeholder(
            ws_id, request_options=request_options
        )
        return _response.data

    async def workspace_slides_create_placeholder(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_slides_create_placeholder(
                ws_id="wsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_slides_create_placeholder(ws_id, request_options=request_options)
        return _response.data

    async def workspace_slide_update_placeholder(
        self, ws_id: str, slide_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/slides/[slideId]/route.ts. Preserves the current placeholder contract while protected slide data access remains unimplemented.

        Parameters
        ----------
        ws_id : str

        slide_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_slide_update_placeholder(
                ws_id="wsId",
                slide_id="slideId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_slide_update_placeholder(
            ws_id, slide_id, request_options=request_options
        )
        return _response.data

    async def workspace_slide_delete_placeholder(
        self, ws_id: str, slide_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str

        slide_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_slide_delete_placeholder(
                ws_id="wsId",
                slide_id="slideId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.workspace_slide_delete_placeholder(
            ws_id, slide_id, request_options=request_options
        )
        return _response.data

    async def backend_liveness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.backend_liveness_probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.backend_liveness_probe(request_options=request_options)
        return _response.data

    async def backend_readiness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.backend_readiness_probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.backend_readiness_probe(request_options=request_options)
        return _response.data

    async def tan_stack_migration_backend_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MigrationStatus:
        """
        Returns the Rust-owned status contract consumed by apps/tanstack-web. Requires the internal backend bearer token because the response discloses deployment and route-ownership metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MigrationStatus
            Migration backend status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tan_stack_migration_backend_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.tan_stack_migration_backend_status(request_options=request_options)
        return _response.data

    async def checked_tan_stack_route_migration_manifest(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RouteMigrationManifest:
        """
        Returns the checked route inventory from apps/tanstack-web/migration/route-manifest.json. Requires the internal backend bearer token because entries include legacy source file paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RouteMigrationManifest
            Route migration manifest.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.checked_tan_stack_route_migration_manifest()


        asyncio.run(main())
        """
        _response = await self._raw_client.checked_tan_stack_route_migration_manifest(request_options=request_options)
        return _response.data

    async def tan_stack_and_rust_cutover_gates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MigrationCutoverGates:
        """
        Returns backend-owned cutover gates derived from the route migration manifest plus required external evidence placeholders. Requires the internal backend bearer token.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MigrationCutoverGates
            Cutover gate status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tan_stack_and_rust_cutover_gates()


        asyncio.run(main())
        """
        _response = await self._raw_client.tan_stack_and_rust_cutover_gates(request_options=request_options)
        return _response.data

    async def tan_stack_and_rust_route_ownership_progress(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MigrationProgress:
        """
        Returns migration progress grouped by target owner and route kind, with representative remaining legacy artifacts. Requires the internal backend bearer token because entries include legacy source file paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MigrationProgress
            Route ownership migration progress.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tan_stack_and_rust_route_ownership_progress()


        asyncio.run(main())
        """
        _response = await self._raw_client.tan_stack_and_rust_route_ownership_progress(request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
