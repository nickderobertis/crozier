

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .attempts.client import AsyncAttemptsClient, AttemptsClient
    from .configuration.client import AsyncConfigurationClient, ConfigurationClient
    from .destinations.client import AsyncDestinationsClient, DestinationsClient
    from .events.client import AsyncEventsClient, EventsClient
    from .health.client import AsyncHealthClient, HealthClient
    from .metrics.client import AsyncMetricsClient, MetricsClient
    from .publish.client import AsyncPublishClient, PublishClient
    from .retry.client import AsyncRetryClient, RetryClient
    from .schemas.client import AsyncSchemasClient, SchemasClient
    from .tenants.client import AsyncTenantsClient, TenantsClient
    from .topics.client import AsyncTopicsClient, TopicsClient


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
        self._health: typing.Optional[HealthClient] = None
        self._configuration: typing.Optional[ConfigurationClient] = None
        self._tenants: typing.Optional[TenantsClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._attempts: typing.Optional[AttemptsClient] = None
        self._destinations: typing.Optional[DestinationsClient] = None
        self._publish: typing.Optional[PublishClient] = None
        self._retry: typing.Optional[RetryClient] = None
        self._schemas: typing.Optional[SchemasClient] = None
        self._topics: typing.Optional[TopicsClient] = None
        self._metrics: typing.Optional[MetricsClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def configuration(self):
        if self._configuration is None:
            from .configuration.client import ConfigurationClient

            self._configuration = ConfigurationClient(client_wrapper=self._client_wrapper)
        return self._configuration

    @property
    def tenants(self):
        if self._tenants is None:
            from .tenants.client import TenantsClient

            self._tenants = TenantsClient(client_wrapper=self._client_wrapper)
        return self._tenants

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def attempts(self):
        if self._attempts is None:
            from .attempts.client import AttemptsClient

            self._attempts = AttemptsClient(client_wrapper=self._client_wrapper)
        return self._attempts

    @property
    def destinations(self):
        if self._destinations is None:
            from .destinations.client import DestinationsClient

            self._destinations = DestinationsClient(client_wrapper=self._client_wrapper)
        return self._destinations

    @property
    def publish(self):
        if self._publish is None:
            from .publish.client import PublishClient

            self._publish = PublishClient(client_wrapper=self._client_wrapper)
        return self._publish

    @property
    def retry(self):
        if self._retry is None:
            from .retry.client import RetryClient

            self._retry = RetryClient(client_wrapper=self._client_wrapper)
        return self._retry

    @property
    def schemas(self):
        if self._schemas is None:
            from .schemas.client import SchemasClient

            self._schemas = SchemasClient(client_wrapper=self._client_wrapper)
        return self._schemas

    @property
    def topics(self):
        if self._topics is None:
            from .topics.client import TopicsClient

            self._topics = TopicsClient(client_wrapper=self._client_wrapper)
        return self._topics

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import MetricsClient

            self._metrics = MetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics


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
        self._health: typing.Optional[AsyncHealthClient] = None
        self._configuration: typing.Optional[AsyncConfigurationClient] = None
        self._tenants: typing.Optional[AsyncTenantsClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._attempts: typing.Optional[AsyncAttemptsClient] = None
        self._destinations: typing.Optional[AsyncDestinationsClient] = None
        self._publish: typing.Optional[AsyncPublishClient] = None
        self._retry: typing.Optional[AsyncRetryClient] = None
        self._schemas: typing.Optional[AsyncSchemasClient] = None
        self._topics: typing.Optional[AsyncTopicsClient] = None
        self._metrics: typing.Optional[AsyncMetricsClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def configuration(self):
        if self._configuration is None:
            from .configuration.client import AsyncConfigurationClient

            self._configuration = AsyncConfigurationClient(client_wrapper=self._client_wrapper)
        return self._configuration

    @property
    def tenants(self):
        if self._tenants is None:
            from .tenants.client import AsyncTenantsClient

            self._tenants = AsyncTenantsClient(client_wrapper=self._client_wrapper)
        return self._tenants

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def attempts(self):
        if self._attempts is None:
            from .attempts.client import AsyncAttemptsClient

            self._attempts = AsyncAttemptsClient(client_wrapper=self._client_wrapper)
        return self._attempts

    @property
    def destinations(self):
        if self._destinations is None:
            from .destinations.client import AsyncDestinationsClient

            self._destinations = AsyncDestinationsClient(client_wrapper=self._client_wrapper)
        return self._destinations

    @property
    def publish(self):
        if self._publish is None:
            from .publish.client import AsyncPublishClient

            self._publish = AsyncPublishClient(client_wrapper=self._client_wrapper)
        return self._publish

    @property
    def retry(self):
        if self._retry is None:
            from .retry.client import AsyncRetryClient

            self._retry = AsyncRetryClient(client_wrapper=self._client_wrapper)
        return self._retry

    @property
    def schemas(self):
        if self._schemas is None:
            from .schemas.client import AsyncSchemasClient

            self._schemas = AsyncSchemasClient(client_wrapper=self._client_wrapper)
        return self._schemas

    @property
    def topics(self):
        if self._topics is None:
            from .topics.client import AsyncTopicsClient

            self._topics = AsyncTopicsClient(client_wrapper=self._client_wrapper)
        return self._topics

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import AsyncMetricsClient

            self._metrics = AsyncMetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
