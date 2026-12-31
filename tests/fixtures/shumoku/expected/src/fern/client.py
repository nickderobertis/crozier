

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .admin.client import AdminClient, AsyncAdminClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .dashboards.client import AsyncDashboardsClient, DashboardsClient
    from .data_sources.client import AsyncDataSourcesClient, DataSourcesClient
    from .development.client import AsyncDevelopmentClient, DevelopmentClient
    from .discovery_policy.client import AsyncDiscoveryPolicyClient, DiscoveryPolicyClient
    from .plugins.client import AsyncPluginsClient, PluginsClient
    from .public_shares.client import AsyncPublicSharesClient, PublicSharesClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .system.client import AsyncSystemClient, SystemClient
    from .topologies.client import AsyncTopologiesClient, TopologiesClient
    from .topology_mappings.client import AsyncTopologyMappingsClient, TopologyMappingsClient
    from .topology_observations.client import AsyncTopologyObservationsClient, TopologyObservationsClient
    from .topology_sharing.client import AsyncTopologySharingClient, TopologySharingClient
    from .topology_sources.client import AsyncTopologySourcesClient, TopologySourcesClient
    from .topology_sync.client import AsyncTopologySyncClient, TopologySyncClient
    from .webhooks.client import AsyncWebhooksClient, WebhooksClient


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



    webhook_secret : str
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
        webhook_secret="YOUR_WEBHOOK_SECRET",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        webhook_secret: str,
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
            webhook_secret=webhook_secret,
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
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._system: typing.Optional[SystemClient] = None
        self._public_shares: typing.Optional[PublicSharesClient] = None
        self._data_sources: typing.Optional[DataSourcesClient] = None
        self._development: typing.Optional[DevelopmentClient] = None
        self._dashboards: typing.Optional[DashboardsClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._plugins: typing.Optional[PluginsClient] = None
        self._topologies: typing.Optional[TopologiesClient] = None
        self._topology_observations: typing.Optional[TopologyObservationsClient] = None
        self._topology_mappings: typing.Optional[TopologyMappingsClient] = None
        self._topology_sources: typing.Optional[TopologySourcesClient] = None
        self._topology_sync: typing.Optional[TopologySyncClient] = None
        self._topology_sharing: typing.Optional[TopologySharingClient] = None
        self._discovery_policy: typing.Optional[DiscoveryPolicyClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._admin: typing.Optional[AdminClient] = None

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def public_shares(self):
        if self._public_shares is None:
            from .public_shares.client import PublicSharesClient

            self._public_shares = PublicSharesClient(client_wrapper=self._client_wrapper)
        return self._public_shares

    @property
    def data_sources(self):
        if self._data_sources is None:
            from .data_sources.client import DataSourcesClient

            self._data_sources = DataSourcesClient(client_wrapper=self._client_wrapper)
        return self._data_sources

    @property
    def development(self):
        if self._development is None:
            from .development.client import DevelopmentClient

            self._development = DevelopmentClient(client_wrapper=self._client_wrapper)
        return self._development

    @property
    def dashboards(self):
        if self._dashboards is None:
            from .dashboards.client import DashboardsClient

            self._dashboards = DashboardsClient(client_wrapper=self._client_wrapper)
        return self._dashboards

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def plugins(self):
        if self._plugins is None:
            from .plugins.client import PluginsClient

            self._plugins = PluginsClient(client_wrapper=self._client_wrapper)
        return self._plugins

    @property
    def topologies(self):
        if self._topologies is None:
            from .topologies.client import TopologiesClient

            self._topologies = TopologiesClient(client_wrapper=self._client_wrapper)
        return self._topologies

    @property
    def topology_observations(self):
        if self._topology_observations is None:
            from .topology_observations.client import TopologyObservationsClient

            self._topology_observations = TopologyObservationsClient(client_wrapper=self._client_wrapper)
        return self._topology_observations

    @property
    def topology_mappings(self):
        if self._topology_mappings is None:
            from .topology_mappings.client import TopologyMappingsClient

            self._topology_mappings = TopologyMappingsClient(client_wrapper=self._client_wrapper)
        return self._topology_mappings

    @property
    def topology_sources(self):
        if self._topology_sources is None:
            from .topology_sources.client import TopologySourcesClient

            self._topology_sources = TopologySourcesClient(client_wrapper=self._client_wrapper)
        return self._topology_sources

    @property
    def topology_sync(self):
        if self._topology_sync is None:
            from .topology_sync.client import TopologySyncClient

            self._topology_sync = TopologySyncClient(client_wrapper=self._client_wrapper)
        return self._topology_sync

    @property
    def topology_sharing(self):
        if self._topology_sharing is None:
            from .topology_sharing.client import TopologySharingClient

            self._topology_sharing = TopologySharingClient(client_wrapper=self._client_wrapper)
        return self._topology_sharing

    @property
    def discovery_policy(self):
        if self._discovery_policy is None:
            from .discovery_policy.client import DiscoveryPolicyClient

            self._discovery_policy = DiscoveryPolicyClient(client_wrapper=self._client_wrapper)
        return self._discovery_policy

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def admin(self):
        if self._admin is None:
            from .admin.client import AdminClient

            self._admin = AdminClient(client_wrapper=self._client_wrapper)
        return self._admin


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



    webhook_secret : str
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
        webhook_secret="YOUR_WEBHOOK_SECRET",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        webhook_secret: str,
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
            webhook_secret=webhook_secret,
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
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._system: typing.Optional[AsyncSystemClient] = None
        self._public_shares: typing.Optional[AsyncPublicSharesClient] = None
        self._data_sources: typing.Optional[AsyncDataSourcesClient] = None
        self._development: typing.Optional[AsyncDevelopmentClient] = None
        self._dashboards: typing.Optional[AsyncDashboardsClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._plugins: typing.Optional[AsyncPluginsClient] = None
        self._topologies: typing.Optional[AsyncTopologiesClient] = None
        self._topology_observations: typing.Optional[AsyncTopologyObservationsClient] = None
        self._topology_mappings: typing.Optional[AsyncTopologyMappingsClient] = None
        self._topology_sources: typing.Optional[AsyncTopologySourcesClient] = None
        self._topology_sync: typing.Optional[AsyncTopologySyncClient] = None
        self._topology_sharing: typing.Optional[AsyncTopologySharingClient] = None
        self._discovery_policy: typing.Optional[AsyncDiscoveryPolicyClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._admin: typing.Optional[AsyncAdminClient] = None

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def public_shares(self):
        if self._public_shares is None:
            from .public_shares.client import AsyncPublicSharesClient

            self._public_shares = AsyncPublicSharesClient(client_wrapper=self._client_wrapper)
        return self._public_shares

    @property
    def data_sources(self):
        if self._data_sources is None:
            from .data_sources.client import AsyncDataSourcesClient

            self._data_sources = AsyncDataSourcesClient(client_wrapper=self._client_wrapper)
        return self._data_sources

    @property
    def development(self):
        if self._development is None:
            from .development.client import AsyncDevelopmentClient

            self._development = AsyncDevelopmentClient(client_wrapper=self._client_wrapper)
        return self._development

    @property
    def dashboards(self):
        if self._dashboards is None:
            from .dashboards.client import AsyncDashboardsClient

            self._dashboards = AsyncDashboardsClient(client_wrapper=self._client_wrapper)
        return self._dashboards

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def plugins(self):
        if self._plugins is None:
            from .plugins.client import AsyncPluginsClient

            self._plugins = AsyncPluginsClient(client_wrapper=self._client_wrapper)
        return self._plugins

    @property
    def topologies(self):
        if self._topologies is None:
            from .topologies.client import AsyncTopologiesClient

            self._topologies = AsyncTopologiesClient(client_wrapper=self._client_wrapper)
        return self._topologies

    @property
    def topology_observations(self):
        if self._topology_observations is None:
            from .topology_observations.client import AsyncTopologyObservationsClient

            self._topology_observations = AsyncTopologyObservationsClient(client_wrapper=self._client_wrapper)
        return self._topology_observations

    @property
    def topology_mappings(self):
        if self._topology_mappings is None:
            from .topology_mappings.client import AsyncTopologyMappingsClient

            self._topology_mappings = AsyncTopologyMappingsClient(client_wrapper=self._client_wrapper)
        return self._topology_mappings

    @property
    def topology_sources(self):
        if self._topology_sources is None:
            from .topology_sources.client import AsyncTopologySourcesClient

            self._topology_sources = AsyncTopologySourcesClient(client_wrapper=self._client_wrapper)
        return self._topology_sources

    @property
    def topology_sync(self):
        if self._topology_sync is None:
            from .topology_sync.client import AsyncTopologySyncClient

            self._topology_sync = AsyncTopologySyncClient(client_wrapper=self._client_wrapper)
        return self._topology_sync

    @property
    def topology_sharing(self):
        if self._topology_sharing is None:
            from .topology_sharing.client import AsyncTopologySharingClient

            self._topology_sharing = AsyncTopologySharingClient(client_wrapper=self._client_wrapper)
        return self._topology_sharing

    @property
    def discovery_policy(self):
        if self._discovery_policy is None:
            from .discovery_policy.client import AsyncDiscoveryPolicyClient

            self._discovery_policy = AsyncDiscoveryPolicyClient(client_wrapper=self._client_wrapper)
        return self._discovery_policy

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def admin(self):
        if self._admin is None:
            from .admin.client import AsyncAdminClient

            self._admin = AsyncAdminClient(client_wrapper=self._client_wrapper)
        return self._admin


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
