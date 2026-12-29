

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .events.client import AsyncEventsClient, EventsClient
    from .files.client import AsyncFilesClient, FilesClient
    from .gateway.client import AsyncGatewayClient, GatewayClient
    from .metrics.client import AsyncMetricsClient, MetricsClient
    from .namespaces.client import AsyncNamespacesClient, NamespacesClient
    from .notifications.client import AsyncNotificationsClient, NotificationsClient
    from .plattformlogs.client import AsyncPlattformlogsClient, PlattformlogsClient
    from .registries.client import AsyncRegistriesClient, RegistriesClient
    from .secrets.client import AsyncSecretsClient, SecretsClient
    from .server.client import AsyncServerClient, ServerClient
    from .services.client import AsyncServicesClient, ServicesClient
    from .syncs.client import AsyncSyncsClient, SyncsClient
    from .variables.client import AsyncVariablesClient, VariablesClient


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

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._events: typing.Optional[EventsClient] = None
        self._files: typing.Optional[FilesClient] = None
        self._gateway: typing.Optional[GatewayClient] = None
        self._server: typing.Optional[ServerClient] = None
        self._metrics: typing.Optional[MetricsClient] = None
        self._namespaces: typing.Optional[NamespacesClient] = None
        self._notifications: typing.Optional[NotificationsClient] = None
        self._plattformlogs: typing.Optional[PlattformlogsClient] = None
        self._registries: typing.Optional[RegistriesClient] = None
        self._secrets: typing.Optional[SecretsClient] = None
        self._services: typing.Optional[ServicesClient] = None
        self._syncs: typing.Optional[SyncsClient] = None
        self._variables: typing.Optional[VariablesClient] = None

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def files(self):
        if self._files is None:
            from .files.client import FilesClient

            self._files = FilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def gateway(self):
        if self._gateway is None:
            from .gateway.client import GatewayClient

            self._gateway = GatewayClient(client_wrapper=self._client_wrapper)
        return self._gateway

    @property
    def server(self):
        if self._server is None:
            from .server.client import ServerClient

            self._server = ServerClient(client_wrapper=self._client_wrapper)
        return self._server

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import MetricsClient

            self._metrics = MetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def namespaces(self):
        if self._namespaces is None:
            from .namespaces.client import NamespacesClient

            self._namespaces = NamespacesClient(client_wrapper=self._client_wrapper)
        return self._namespaces

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import NotificationsClient

            self._notifications = NotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def plattformlogs(self):
        if self._plattformlogs is None:
            from .plattformlogs.client import PlattformlogsClient

            self._plattformlogs = PlattformlogsClient(client_wrapper=self._client_wrapper)
        return self._plattformlogs

    @property
    def registries(self):
        if self._registries is None:
            from .registries.client import RegistriesClient

            self._registries = RegistriesClient(client_wrapper=self._client_wrapper)
        return self._registries

    @property
    def secrets(self):
        if self._secrets is None:
            from .secrets.client import SecretsClient

            self._secrets = SecretsClient(client_wrapper=self._client_wrapper)
        return self._secrets

    @property
    def services(self):
        if self._services is None:
            from .services.client import ServicesClient

            self._services = ServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def syncs(self):
        if self._syncs is None:
            from .syncs.client import SyncsClient

            self._syncs = SyncsClient(client_wrapper=self._client_wrapper)
        return self._syncs

    @property
    def variables(self):
        if self._variables is None:
            from .variables.client import VariablesClient

            self._variables = VariablesClient(client_wrapper=self._client_wrapper)
        return self._variables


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

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._events: typing.Optional[AsyncEventsClient] = None
        self._files: typing.Optional[AsyncFilesClient] = None
        self._gateway: typing.Optional[AsyncGatewayClient] = None
        self._server: typing.Optional[AsyncServerClient] = None
        self._metrics: typing.Optional[AsyncMetricsClient] = None
        self._namespaces: typing.Optional[AsyncNamespacesClient] = None
        self._notifications: typing.Optional[AsyncNotificationsClient] = None
        self._plattformlogs: typing.Optional[AsyncPlattformlogsClient] = None
        self._registries: typing.Optional[AsyncRegistriesClient] = None
        self._secrets: typing.Optional[AsyncSecretsClient] = None
        self._services: typing.Optional[AsyncServicesClient] = None
        self._syncs: typing.Optional[AsyncSyncsClient] = None
        self._variables: typing.Optional[AsyncVariablesClient] = None

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def files(self):
        if self._files is None:
            from .files.client import AsyncFilesClient

            self._files = AsyncFilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def gateway(self):
        if self._gateway is None:
            from .gateway.client import AsyncGatewayClient

            self._gateway = AsyncGatewayClient(client_wrapper=self._client_wrapper)
        return self._gateway

    @property
    def server(self):
        if self._server is None:
            from .server.client import AsyncServerClient

            self._server = AsyncServerClient(client_wrapper=self._client_wrapper)
        return self._server

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import AsyncMetricsClient

            self._metrics = AsyncMetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def namespaces(self):
        if self._namespaces is None:
            from .namespaces.client import AsyncNamespacesClient

            self._namespaces = AsyncNamespacesClient(client_wrapper=self._client_wrapper)
        return self._namespaces

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import AsyncNotificationsClient

            self._notifications = AsyncNotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def plattformlogs(self):
        if self._plattformlogs is None:
            from .plattformlogs.client import AsyncPlattformlogsClient

            self._plattformlogs = AsyncPlattformlogsClient(client_wrapper=self._client_wrapper)
        return self._plattformlogs

    @property
    def registries(self):
        if self._registries is None:
            from .registries.client import AsyncRegistriesClient

            self._registries = AsyncRegistriesClient(client_wrapper=self._client_wrapper)
        return self._registries

    @property
    def secrets(self):
        if self._secrets is None:
            from .secrets.client import AsyncSecretsClient

            self._secrets = AsyncSecretsClient(client_wrapper=self._client_wrapper)
        return self._secrets

    @property
    def services(self):
        if self._services is None:
            from .services.client import AsyncServicesClient

            self._services = AsyncServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def syncs(self):
        if self._syncs is None:
            from .syncs.client import AsyncSyncsClient

            self._syncs = AsyncSyncsClient(client_wrapper=self._client_wrapper)
        return self._syncs

    @property
    def variables(self):
        if self._variables is None:
            from .variables.client import AsyncVariablesClient

            self._variables = AsyncVariablesClient(client_wrapper=self._client_wrapper)
        return self._variables


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
