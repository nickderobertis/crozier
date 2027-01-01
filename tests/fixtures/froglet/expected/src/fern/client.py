

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .catalog.client import AsyncCatalogClient, CatalogClient
    from .common.client import AsyncCommonClient, CommonClient
    from .confidential.client import AsyncConfidentialClient, ConfidentialClient
    from .deals_provider.client import AsyncDealsProviderClient, DealsProviderClient
    from .deals_runtime.client import AsyncDealsRuntimeClient, DealsRuntimeClient
    from .discovery_runtime.client import AsyncDiscoveryRuntimeClient, DiscoveryRuntimeClient
    from .events.client import AsyncEventsClient, EventsClient
    from .execution.client import AsyncExecutionClient, ExecutionClient
    from .feed_artifacts.client import AsyncFeedArtifactsClient, FeedArtifactsClient
    from .hosted_trial.client import AsyncHostedTrialClient, HostedTrialClient
    from .provider_control.client import AsyncProviderControlClient, ProviderControlClient
    from .settlement.client import AsyncSettlementClient, SettlementClient
    from .settlement_provider.client import AsyncSettlementProviderClient, SettlementProviderClient
    from .settlement_runtime.client import AsyncSettlementRuntimeClient, SettlementRuntimeClient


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
        self._hosted_trial: typing.Optional[HostedTrialClient] = None
        self._common: typing.Optional[CommonClient] = None
        self._catalog: typing.Optional[CatalogClient] = None
        self._deals_provider: typing.Optional[DealsProviderClient] = None
        self._settlement_provider: typing.Optional[SettlementProviderClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._settlement: typing.Optional[SettlementClient] = None
        self._execution: typing.Optional[ExecutionClient] = None
        self._deals_runtime: typing.Optional[DealsRuntimeClient] = None
        self._discovery_runtime: typing.Optional[DiscoveryRuntimeClient] = None
        self._settlement_runtime: typing.Optional[SettlementRuntimeClient] = None
        self._provider_control: typing.Optional[ProviderControlClient] = None
        self._feed_artifacts: typing.Optional[FeedArtifactsClient] = None
        self._confidential: typing.Optional[ConfidentialClient] = None

    @property
    def hosted_trial(self):
        if self._hosted_trial is None:
            from .hosted_trial.client import HostedTrialClient

            self._hosted_trial = HostedTrialClient(client_wrapper=self._client_wrapper)
        return self._hosted_trial

    @property
    def common(self):
        if self._common is None:
            from .common.client import CommonClient

            self._common = CommonClient(client_wrapper=self._client_wrapper)
        return self._common

    @property
    def catalog(self):
        if self._catalog is None:
            from .catalog.client import CatalogClient

            self._catalog = CatalogClient(client_wrapper=self._client_wrapper)
        return self._catalog

    @property
    def deals_provider(self):
        if self._deals_provider is None:
            from .deals_provider.client import DealsProviderClient

            self._deals_provider = DealsProviderClient(client_wrapper=self._client_wrapper)
        return self._deals_provider

    @property
    def settlement_provider(self):
        if self._settlement_provider is None:
            from .settlement_provider.client import SettlementProviderClient

            self._settlement_provider = SettlementProviderClient(client_wrapper=self._client_wrapper)
        return self._settlement_provider

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def settlement(self):
        if self._settlement is None:
            from .settlement.client import SettlementClient

            self._settlement = SettlementClient(client_wrapper=self._client_wrapper)
        return self._settlement

    @property
    def execution(self):
        if self._execution is None:
            from .execution.client import ExecutionClient

            self._execution = ExecutionClient(client_wrapper=self._client_wrapper)
        return self._execution

    @property
    def deals_runtime(self):
        if self._deals_runtime is None:
            from .deals_runtime.client import DealsRuntimeClient

            self._deals_runtime = DealsRuntimeClient(client_wrapper=self._client_wrapper)
        return self._deals_runtime

    @property
    def discovery_runtime(self):
        if self._discovery_runtime is None:
            from .discovery_runtime.client import DiscoveryRuntimeClient

            self._discovery_runtime = DiscoveryRuntimeClient(client_wrapper=self._client_wrapper)
        return self._discovery_runtime

    @property
    def settlement_runtime(self):
        if self._settlement_runtime is None:
            from .settlement_runtime.client import SettlementRuntimeClient

            self._settlement_runtime = SettlementRuntimeClient(client_wrapper=self._client_wrapper)
        return self._settlement_runtime

    @property
    def provider_control(self):
        if self._provider_control is None:
            from .provider_control.client import ProviderControlClient

            self._provider_control = ProviderControlClient(client_wrapper=self._client_wrapper)
        return self._provider_control

    @property
    def feed_artifacts(self):
        if self._feed_artifacts is None:
            from .feed_artifacts.client import FeedArtifactsClient

            self._feed_artifacts = FeedArtifactsClient(client_wrapper=self._client_wrapper)
        return self._feed_artifacts

    @property
    def confidential(self):
        if self._confidential is None:
            from .confidential.client import ConfidentialClient

            self._confidential = ConfidentialClient(client_wrapper=self._client_wrapper)
        return self._confidential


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
        self._hosted_trial: typing.Optional[AsyncHostedTrialClient] = None
        self._common: typing.Optional[AsyncCommonClient] = None
        self._catalog: typing.Optional[AsyncCatalogClient] = None
        self._deals_provider: typing.Optional[AsyncDealsProviderClient] = None
        self._settlement_provider: typing.Optional[AsyncSettlementProviderClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._settlement: typing.Optional[AsyncSettlementClient] = None
        self._execution: typing.Optional[AsyncExecutionClient] = None
        self._deals_runtime: typing.Optional[AsyncDealsRuntimeClient] = None
        self._discovery_runtime: typing.Optional[AsyncDiscoveryRuntimeClient] = None
        self._settlement_runtime: typing.Optional[AsyncSettlementRuntimeClient] = None
        self._provider_control: typing.Optional[AsyncProviderControlClient] = None
        self._feed_artifacts: typing.Optional[AsyncFeedArtifactsClient] = None
        self._confidential: typing.Optional[AsyncConfidentialClient] = None

    @property
    def hosted_trial(self):
        if self._hosted_trial is None:
            from .hosted_trial.client import AsyncHostedTrialClient

            self._hosted_trial = AsyncHostedTrialClient(client_wrapper=self._client_wrapper)
        return self._hosted_trial

    @property
    def common(self):
        if self._common is None:
            from .common.client import AsyncCommonClient

            self._common = AsyncCommonClient(client_wrapper=self._client_wrapper)
        return self._common

    @property
    def catalog(self):
        if self._catalog is None:
            from .catalog.client import AsyncCatalogClient

            self._catalog = AsyncCatalogClient(client_wrapper=self._client_wrapper)
        return self._catalog

    @property
    def deals_provider(self):
        if self._deals_provider is None:
            from .deals_provider.client import AsyncDealsProviderClient

            self._deals_provider = AsyncDealsProviderClient(client_wrapper=self._client_wrapper)
        return self._deals_provider

    @property
    def settlement_provider(self):
        if self._settlement_provider is None:
            from .settlement_provider.client import AsyncSettlementProviderClient

            self._settlement_provider = AsyncSettlementProviderClient(client_wrapper=self._client_wrapper)
        return self._settlement_provider

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def settlement(self):
        if self._settlement is None:
            from .settlement.client import AsyncSettlementClient

            self._settlement = AsyncSettlementClient(client_wrapper=self._client_wrapper)
        return self._settlement

    @property
    def execution(self):
        if self._execution is None:
            from .execution.client import AsyncExecutionClient

            self._execution = AsyncExecutionClient(client_wrapper=self._client_wrapper)
        return self._execution

    @property
    def deals_runtime(self):
        if self._deals_runtime is None:
            from .deals_runtime.client import AsyncDealsRuntimeClient

            self._deals_runtime = AsyncDealsRuntimeClient(client_wrapper=self._client_wrapper)
        return self._deals_runtime

    @property
    def discovery_runtime(self):
        if self._discovery_runtime is None:
            from .discovery_runtime.client import AsyncDiscoveryRuntimeClient

            self._discovery_runtime = AsyncDiscoveryRuntimeClient(client_wrapper=self._client_wrapper)
        return self._discovery_runtime

    @property
    def settlement_runtime(self):
        if self._settlement_runtime is None:
            from .settlement_runtime.client import AsyncSettlementRuntimeClient

            self._settlement_runtime = AsyncSettlementRuntimeClient(client_wrapper=self._client_wrapper)
        return self._settlement_runtime

    @property
    def provider_control(self):
        if self._provider_control is None:
            from .provider_control.client import AsyncProviderControlClient

            self._provider_control = AsyncProviderControlClient(client_wrapper=self._client_wrapper)
        return self._provider_control

    @property
    def feed_artifacts(self):
        if self._feed_artifacts is None:
            from .feed_artifacts.client import AsyncFeedArtifactsClient

            self._feed_artifacts = AsyncFeedArtifactsClient(client_wrapper=self._client_wrapper)
        return self._feed_artifacts

    @property
    def confidential(self):
        if self._confidential is None:
            from .confidential.client import AsyncConfidentialClient

            self._confidential = AsyncConfidentialClient(client_wrapper=self._client_wrapper)
        return self._confidential


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
