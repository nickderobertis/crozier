

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .activity_logs.client import ActivityLogsClient, AsyncActivityLogsClient
    from .api_keys.client import ApiKeysClient, AsyncApiKeysClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .batch_operations.client import AsyncBatchOperationsClient, BatchOperationsClient
    from .crawl_jobs.client import AsyncCrawlJobsClient, CrawlJobsClient
    from .credits_billing.client import AsyncCreditsBillingClient, CreditsBillingClient
    from .dashboard.client import AsyncDashboardClient, DashboardClient
    from .datasets.client import AsyncDatasetsClient, DatasetsClient
    from .exports.client import AsyncExportsClient, ExportsClient
    from .health.client import AsyncHealthClient, HealthClient
    from .metrics.client import AsyncMetricsClient, MetricsClient
    from .notifications.client import AsyncNotificationsClient, NotificationsClient
    from .policies.client import AsyncPoliciesClient, PoliciesClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .storage.client import AsyncStorageClient, StorageClient
    from .users.client import AsyncUsersClient, UsersClient
    from .validation.client import AsyncValidationClient, ValidationClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._health: typing.Optional[HealthClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._datasets: typing.Optional[DatasetsClient] = None
        self._crawl_jobs: typing.Optional[CrawlJobsClient] = None
        self._notifications: typing.Optional[NotificationsClient] = None
        self._storage: typing.Optional[StorageClient] = None
        self._exports: typing.Optional[ExportsClient] = None
        self._validation: typing.Optional[ValidationClient] = None
        self._metrics: typing.Optional[MetricsClient] = None
        self._credits_billing: typing.Optional[CreditsBillingClient] = None
        self._api_keys: typing.Optional[ApiKeysClient] = None
        self._activity_logs: typing.Optional[ActivityLogsClient] = None
        self._dashboard: typing.Optional[DashboardClient] = None
        self._batch_operations: typing.Optional[BatchOperationsClient] = None
        self._policies: typing.Optional[PoliciesClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def datasets(self):
        if self._datasets is None:
            from .datasets.client import DatasetsClient

            self._datasets = DatasetsClient(client_wrapper=self._client_wrapper)
        return self._datasets

    @property
    def crawl_jobs(self):
        if self._crawl_jobs is None:
            from .crawl_jobs.client import CrawlJobsClient

            self._crawl_jobs = CrawlJobsClient(client_wrapper=self._client_wrapper)
        return self._crawl_jobs

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import NotificationsClient

            self._notifications = NotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def storage(self):
        if self._storage is None:
            from .storage.client import StorageClient

            self._storage = StorageClient(client_wrapper=self._client_wrapper)
        return self._storage

    @property
    def exports(self):
        if self._exports is None:
            from .exports.client import ExportsClient

            self._exports = ExportsClient(client_wrapper=self._client_wrapper)
        return self._exports

    @property
    def validation(self):
        if self._validation is None:
            from .validation.client import ValidationClient

            self._validation = ValidationClient(client_wrapper=self._client_wrapper)
        return self._validation

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import MetricsClient

            self._metrics = MetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def credits_billing(self):
        if self._credits_billing is None:
            from .credits_billing.client import CreditsBillingClient

            self._credits_billing = CreditsBillingClient(client_wrapper=self._client_wrapper)
        return self._credits_billing

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import ApiKeysClient

            self._api_keys = ApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def activity_logs(self):
        if self._activity_logs is None:
            from .activity_logs.client import ActivityLogsClient

            self._activity_logs = ActivityLogsClient(client_wrapper=self._client_wrapper)
        return self._activity_logs

    @property
    def dashboard(self):
        if self._dashboard is None:
            from .dashboard.client import DashboardClient

            self._dashboard = DashboardClient(client_wrapper=self._client_wrapper)
        return self._dashboard

    @property
    def batch_operations(self):
        if self._batch_operations is None:
            from .batch_operations.client import BatchOperationsClient

            self._batch_operations = BatchOperationsClient(client_wrapper=self._client_wrapper)
        return self._batch_operations

    @property
    def policies(self):
        if self._policies is None:
            from .policies.client import PoliciesClient

            self._policies = PoliciesClient(client_wrapper=self._client_wrapper)
        return self._policies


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
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._health: typing.Optional[AsyncHealthClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._datasets: typing.Optional[AsyncDatasetsClient] = None
        self._crawl_jobs: typing.Optional[AsyncCrawlJobsClient] = None
        self._notifications: typing.Optional[AsyncNotificationsClient] = None
        self._storage: typing.Optional[AsyncStorageClient] = None
        self._exports: typing.Optional[AsyncExportsClient] = None
        self._validation: typing.Optional[AsyncValidationClient] = None
        self._metrics: typing.Optional[AsyncMetricsClient] = None
        self._credits_billing: typing.Optional[AsyncCreditsBillingClient] = None
        self._api_keys: typing.Optional[AsyncApiKeysClient] = None
        self._activity_logs: typing.Optional[AsyncActivityLogsClient] = None
        self._dashboard: typing.Optional[AsyncDashboardClient] = None
        self._batch_operations: typing.Optional[AsyncBatchOperationsClient] = None
        self._policies: typing.Optional[AsyncPoliciesClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def datasets(self):
        if self._datasets is None:
            from .datasets.client import AsyncDatasetsClient

            self._datasets = AsyncDatasetsClient(client_wrapper=self._client_wrapper)
        return self._datasets

    @property
    def crawl_jobs(self):
        if self._crawl_jobs is None:
            from .crawl_jobs.client import AsyncCrawlJobsClient

            self._crawl_jobs = AsyncCrawlJobsClient(client_wrapper=self._client_wrapper)
        return self._crawl_jobs

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import AsyncNotificationsClient

            self._notifications = AsyncNotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def storage(self):
        if self._storage is None:
            from .storage.client import AsyncStorageClient

            self._storage = AsyncStorageClient(client_wrapper=self._client_wrapper)
        return self._storage

    @property
    def exports(self):
        if self._exports is None:
            from .exports.client import AsyncExportsClient

            self._exports = AsyncExportsClient(client_wrapper=self._client_wrapper)
        return self._exports

    @property
    def validation(self):
        if self._validation is None:
            from .validation.client import AsyncValidationClient

            self._validation = AsyncValidationClient(client_wrapper=self._client_wrapper)
        return self._validation

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import AsyncMetricsClient

            self._metrics = AsyncMetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def credits_billing(self):
        if self._credits_billing is None:
            from .credits_billing.client import AsyncCreditsBillingClient

            self._credits_billing = AsyncCreditsBillingClient(client_wrapper=self._client_wrapper)
        return self._credits_billing

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import AsyncApiKeysClient

            self._api_keys = AsyncApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def activity_logs(self):
        if self._activity_logs is None:
            from .activity_logs.client import AsyncActivityLogsClient

            self._activity_logs = AsyncActivityLogsClient(client_wrapper=self._client_wrapper)
        return self._activity_logs

    @property
    def dashboard(self):
        if self._dashboard is None:
            from .dashboard.client import AsyncDashboardClient

            self._dashboard = AsyncDashboardClient(client_wrapper=self._client_wrapper)
        return self._dashboard

    @property
    def batch_operations(self):
        if self._batch_operations is None:
            from .batch_operations.client import AsyncBatchOperationsClient

            self._batch_operations = AsyncBatchOperationsClient(client_wrapper=self._client_wrapper)
        return self._batch_operations

    @property
    def policies(self):
        if self._policies is None:
            from .policies.client import AsyncPoliciesClient

            self._policies = AsyncPoliciesClient(client_wrapper=self._client_wrapper)
        return self._policies
