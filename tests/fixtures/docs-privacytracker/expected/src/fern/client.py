

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .activity.client import ActivityClient, AsyncActivityClient
    from .admin.client import AdminClient, AsyncAdminClient
    from .ai.client import AiClient, AsyncAiClient
    from .annotations.client import AnnotationsClient, AsyncAnnotationsClient
    from .apps.client import AppsClient, AsyncAppsClient
    from .backup.client import AsyncBackupClient, BackupClient
    from .changelog.client import AsyncChangelogClient, ChangelogClient
    from .compare.client import AsyncCompareClient, CompareClient
    from .deployment.client import AsyncDeploymentClient, DeploymentClient
    from .focus_flags.client import AsyncFocusFlagsClient, FocusFlagsClient
    from .health.client import AsyncHealthClient, HealthClient
    from .import_export.client import AsyncImportExportClient, ImportExportClient
    from .manual_apps.client import AsyncManualAppsClient, ManualAppsClient
    from .notifications.client import AsyncNotificationsClient, NotificationsClient
    from .privacy_policy.client import AsyncPrivacyPolicyClient, PrivacyPolicyClient
    from .profile_preferences.client import AsyncProfilePreferencesClient, ProfilePreferencesClient
    from .scrape.client import AsyncScrapeClient, ScrapeClient
    from .search.client import AsyncSearchClient, SearchClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .stats.client import AsyncStatsClient, StatsClient
    from .tasks.client import AsyncTasksClient, TasksClient
    from .verdicts.client import AsyncVerdictsClient, VerdictsClient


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



    auditor_admin_token : str
    api_key : str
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
        auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        auditor_admin_token: str,
        api_key: str,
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
            auditor_admin_token=auditor_admin_token,
            api_key=api_key,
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
        self._admin: typing.Optional[AdminClient] = None
        self._health: typing.Optional[HealthClient] = None
        self._apps: typing.Optional[AppsClient] = None
        self._search: typing.Optional[SearchClient] = None
        self._scrape: typing.Optional[ScrapeClient] = None
        self._changelog: typing.Optional[ChangelogClient] = None
        self._tasks: typing.Optional[TasksClient] = None
        self._privacy_policy: typing.Optional[PrivacyPolicyClient] = None
        self._backup: typing.Optional[BackupClient] = None
        self._manual_apps: typing.Optional[ManualAppsClient] = None
        self._compare: typing.Optional[CompareClient] = None
        self._stats: typing.Optional[StatsClient] = None
        self._annotations: typing.Optional[AnnotationsClient] = None
        self._verdicts: typing.Optional[VerdictsClient] = None
        self._notifications: typing.Optional[NotificationsClient] = None
        self._activity: typing.Optional[ActivityClient] = None
        self._ai: typing.Optional[AiClient] = None
        self._focus_flags: typing.Optional[FocusFlagsClient] = None
        self._profile_preferences: typing.Optional[ProfilePreferencesClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._import_export: typing.Optional[ImportExportClient] = None
        self._deployment: typing.Optional[DeploymentClient] = None

    @property
    def admin(self):
        if self._admin is None:
            from .admin.client import AdminClient

            self._admin = AdminClient(client_wrapper=self._client_wrapper)
        return self._admin

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def apps(self):
        if self._apps is None:
            from .apps.client import AppsClient

            self._apps = AppsClient(client_wrapper=self._client_wrapper)
        return self._apps

    @property
    def search(self):
        if self._search is None:
            from .search.client import SearchClient

            self._search = SearchClient(client_wrapper=self._client_wrapper)
        return self._search

    @property
    def scrape(self):
        if self._scrape is None:
            from .scrape.client import ScrapeClient

            self._scrape = ScrapeClient(client_wrapper=self._client_wrapper)
        return self._scrape

    @property
    def changelog(self):
        if self._changelog is None:
            from .changelog.client import ChangelogClient

            self._changelog = ChangelogClient(client_wrapper=self._client_wrapper)
        return self._changelog

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import TasksClient

            self._tasks = TasksClient(client_wrapper=self._client_wrapper)
        return self._tasks

    @property
    def privacy_policy(self):
        if self._privacy_policy is None:
            from .privacy_policy.client import PrivacyPolicyClient

            self._privacy_policy = PrivacyPolicyClient(client_wrapper=self._client_wrapper)
        return self._privacy_policy

    @property
    def backup(self):
        if self._backup is None:
            from .backup.client import BackupClient

            self._backup = BackupClient(client_wrapper=self._client_wrapper)
        return self._backup

    @property
    def manual_apps(self):
        if self._manual_apps is None:
            from .manual_apps.client import ManualAppsClient

            self._manual_apps = ManualAppsClient(client_wrapper=self._client_wrapper)
        return self._manual_apps

    @property
    def compare(self):
        if self._compare is None:
            from .compare.client import CompareClient

            self._compare = CompareClient(client_wrapper=self._client_wrapper)
        return self._compare

    @property
    def stats(self):
        if self._stats is None:
            from .stats.client import StatsClient

            self._stats = StatsClient(client_wrapper=self._client_wrapper)
        return self._stats

    @property
    def annotations(self):
        if self._annotations is None:
            from .annotations.client import AnnotationsClient

            self._annotations = AnnotationsClient(client_wrapper=self._client_wrapper)
        return self._annotations

    @property
    def verdicts(self):
        if self._verdicts is None:
            from .verdicts.client import VerdictsClient

            self._verdicts = VerdictsClient(client_wrapper=self._client_wrapper)
        return self._verdicts

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import NotificationsClient

            self._notifications = NotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def activity(self):
        if self._activity is None:
            from .activity.client import ActivityClient

            self._activity = ActivityClient(client_wrapper=self._client_wrapper)
        return self._activity

    @property
    def ai(self):
        if self._ai is None:
            from .ai.client import AiClient

            self._ai = AiClient(client_wrapper=self._client_wrapper)
        return self._ai

    @property
    def focus_flags(self):
        if self._focus_flags is None:
            from .focus_flags.client import FocusFlagsClient

            self._focus_flags = FocusFlagsClient(client_wrapper=self._client_wrapper)
        return self._focus_flags

    @property
    def profile_preferences(self):
        if self._profile_preferences is None:
            from .profile_preferences.client import ProfilePreferencesClient

            self._profile_preferences = ProfilePreferencesClient(client_wrapper=self._client_wrapper)
        return self._profile_preferences

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def import_export(self):
        if self._import_export is None:
            from .import_export.client import ImportExportClient

            self._import_export = ImportExportClient(client_wrapper=self._client_wrapper)
        return self._import_export

    @property
    def deployment(self):
        if self._deployment is None:
            from .deployment.client import DeploymentClient

            self._deployment = DeploymentClient(client_wrapper=self._client_wrapper)
        return self._deployment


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



    auditor_admin_token : str
    api_key : str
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

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        auditor_admin_token: str,
        api_key: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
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
            auditor_admin_token=auditor_admin_token,
            api_key=api_key,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._admin: typing.Optional[AsyncAdminClient] = None
        self._health: typing.Optional[AsyncHealthClient] = None
        self._apps: typing.Optional[AsyncAppsClient] = None
        self._search: typing.Optional[AsyncSearchClient] = None
        self._scrape: typing.Optional[AsyncScrapeClient] = None
        self._changelog: typing.Optional[AsyncChangelogClient] = None
        self._tasks: typing.Optional[AsyncTasksClient] = None
        self._privacy_policy: typing.Optional[AsyncPrivacyPolicyClient] = None
        self._backup: typing.Optional[AsyncBackupClient] = None
        self._manual_apps: typing.Optional[AsyncManualAppsClient] = None
        self._compare: typing.Optional[AsyncCompareClient] = None
        self._stats: typing.Optional[AsyncStatsClient] = None
        self._annotations: typing.Optional[AsyncAnnotationsClient] = None
        self._verdicts: typing.Optional[AsyncVerdictsClient] = None
        self._notifications: typing.Optional[AsyncNotificationsClient] = None
        self._activity: typing.Optional[AsyncActivityClient] = None
        self._ai: typing.Optional[AsyncAiClient] = None
        self._focus_flags: typing.Optional[AsyncFocusFlagsClient] = None
        self._profile_preferences: typing.Optional[AsyncProfilePreferencesClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._import_export: typing.Optional[AsyncImportExportClient] = None
        self._deployment: typing.Optional[AsyncDeploymentClient] = None

    @property
    def admin(self):
        if self._admin is None:
            from .admin.client import AsyncAdminClient

            self._admin = AsyncAdminClient(client_wrapper=self._client_wrapper)
        return self._admin

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def apps(self):
        if self._apps is None:
            from .apps.client import AsyncAppsClient

            self._apps = AsyncAppsClient(client_wrapper=self._client_wrapper)
        return self._apps

    @property
    def search(self):
        if self._search is None:
            from .search.client import AsyncSearchClient

            self._search = AsyncSearchClient(client_wrapper=self._client_wrapper)
        return self._search

    @property
    def scrape(self):
        if self._scrape is None:
            from .scrape.client import AsyncScrapeClient

            self._scrape = AsyncScrapeClient(client_wrapper=self._client_wrapper)
        return self._scrape

    @property
    def changelog(self):
        if self._changelog is None:
            from .changelog.client import AsyncChangelogClient

            self._changelog = AsyncChangelogClient(client_wrapper=self._client_wrapper)
        return self._changelog

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import AsyncTasksClient

            self._tasks = AsyncTasksClient(client_wrapper=self._client_wrapper)
        return self._tasks

    @property
    def privacy_policy(self):
        if self._privacy_policy is None:
            from .privacy_policy.client import AsyncPrivacyPolicyClient

            self._privacy_policy = AsyncPrivacyPolicyClient(client_wrapper=self._client_wrapper)
        return self._privacy_policy

    @property
    def backup(self):
        if self._backup is None:
            from .backup.client import AsyncBackupClient

            self._backup = AsyncBackupClient(client_wrapper=self._client_wrapper)
        return self._backup

    @property
    def manual_apps(self):
        if self._manual_apps is None:
            from .manual_apps.client import AsyncManualAppsClient

            self._manual_apps = AsyncManualAppsClient(client_wrapper=self._client_wrapper)
        return self._manual_apps

    @property
    def compare(self):
        if self._compare is None:
            from .compare.client import AsyncCompareClient

            self._compare = AsyncCompareClient(client_wrapper=self._client_wrapper)
        return self._compare

    @property
    def stats(self):
        if self._stats is None:
            from .stats.client import AsyncStatsClient

            self._stats = AsyncStatsClient(client_wrapper=self._client_wrapper)
        return self._stats

    @property
    def annotations(self):
        if self._annotations is None:
            from .annotations.client import AsyncAnnotationsClient

            self._annotations = AsyncAnnotationsClient(client_wrapper=self._client_wrapper)
        return self._annotations

    @property
    def verdicts(self):
        if self._verdicts is None:
            from .verdicts.client import AsyncVerdictsClient

            self._verdicts = AsyncVerdictsClient(client_wrapper=self._client_wrapper)
        return self._verdicts

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import AsyncNotificationsClient

            self._notifications = AsyncNotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def activity(self):
        if self._activity is None:
            from .activity.client import AsyncActivityClient

            self._activity = AsyncActivityClient(client_wrapper=self._client_wrapper)
        return self._activity

    @property
    def ai(self):
        if self._ai is None:
            from .ai.client import AsyncAiClient

            self._ai = AsyncAiClient(client_wrapper=self._client_wrapper)
        return self._ai

    @property
    def focus_flags(self):
        if self._focus_flags is None:
            from .focus_flags.client import AsyncFocusFlagsClient

            self._focus_flags = AsyncFocusFlagsClient(client_wrapper=self._client_wrapper)
        return self._focus_flags

    @property
    def profile_preferences(self):
        if self._profile_preferences is None:
            from .profile_preferences.client import AsyncProfilePreferencesClient

            self._profile_preferences = AsyncProfilePreferencesClient(client_wrapper=self._client_wrapper)
        return self._profile_preferences

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def import_export(self):
        if self._import_export is None:
            from .import_export.client import AsyncImportExportClient

            self._import_export = AsyncImportExportClient(client_wrapper=self._client_wrapper)
        return self._import_export

    @property
    def deployment(self):
        if self._deployment is None:
            from .deployment.client import AsyncDeploymentClient

            self._deployment = AsyncDeploymentClient(client_wrapper=self._client_wrapper)
        return self._deployment


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
