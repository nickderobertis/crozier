

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .addresses.client import AddressesClient, AsyncAddressesClient
    from .bridges.client import AsyncBridgesClient, BridgesClient
    from .changes.client import AsyncChangesClient, ChangesClient
    from .hosts.client import AsyncHostsClient, HostsClient
    from .interfaces.client import AsyncInterfacesClient, InterfacesClient
    from .proxy.client import AsyncProxyClient, ProxyClient
    from .resolution.client import AsyncResolutionClient, ResolutionClient
    from .routing.client import AsyncRoutingClient, RoutingClient
    from .security.client import AsyncSecurityClient, SecurityClient
    from .services.client import AsyncServicesClient, ServicesClient
    from .tasks.client import AsyncTasksClient, TasksClient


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



    token : typing.Union[str, typing.Callable[[], str]]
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
        token: typing.Union[str, typing.Callable[[], str]],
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
        self._interfaces: typing.Optional[InterfacesClient] = None
        self._bridges: typing.Optional[BridgesClient] = None
        self._addresses: typing.Optional[AddressesClient] = None
        self._routing: typing.Optional[RoutingClient] = None
        self._resolution: typing.Optional[ResolutionClient] = None
        self._changes: typing.Optional[ChangesClient] = None
        self._security: typing.Optional[SecurityClient] = None
        self._proxy: typing.Optional[ProxyClient] = None
        self._hosts: typing.Optional[HostsClient] = None
        self._services: typing.Optional[ServicesClient] = None
        self._tasks: typing.Optional[TasksClient] = None

    @property
    def interfaces(self):
        if self._interfaces is None:
            from .interfaces.client import InterfacesClient

            self._interfaces = InterfacesClient(client_wrapper=self._client_wrapper)
        return self._interfaces

    @property
    def bridges(self):
        if self._bridges is None:
            from .bridges.client import BridgesClient

            self._bridges = BridgesClient(client_wrapper=self._client_wrapper)
        return self._bridges

    @property
    def addresses(self):
        if self._addresses is None:
            from .addresses.client import AddressesClient

            self._addresses = AddressesClient(client_wrapper=self._client_wrapper)
        return self._addresses

    @property
    def routing(self):
        if self._routing is None:
            from .routing.client import RoutingClient

            self._routing = RoutingClient(client_wrapper=self._client_wrapper)
        return self._routing

    @property
    def resolution(self):
        if self._resolution is None:
            from .resolution.client import ResolutionClient

            self._resolution = ResolutionClient(client_wrapper=self._client_wrapper)
        return self._resolution

    @property
    def changes(self):
        if self._changes is None:
            from .changes.client import ChangesClient

            self._changes = ChangesClient(client_wrapper=self._client_wrapper)
        return self._changes

    @property
    def security(self):
        if self._security is None:
            from .security.client import SecurityClient

            self._security = SecurityClient(client_wrapper=self._client_wrapper)
        return self._security

    @property
    def proxy(self):
        if self._proxy is None:
            from .proxy.client import ProxyClient

            self._proxy = ProxyClient(client_wrapper=self._client_wrapper)
        return self._proxy

    @property
    def hosts(self):
        if self._hosts is None:
            from .hosts.client import HostsClient

            self._hosts = HostsClient(client_wrapper=self._client_wrapper)
        return self._hosts

    @property
    def services(self):
        if self._services is None:
            from .services.client import ServicesClient

            self._services = ServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import TasksClient

            self._tasks = TasksClient(client_wrapper=self._client_wrapper)
        return self._tasks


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



    token : typing.Union[str, typing.Callable[[], str]]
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
        token: typing.Union[str, typing.Callable[[], str]],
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
        self._interfaces: typing.Optional[AsyncInterfacesClient] = None
        self._bridges: typing.Optional[AsyncBridgesClient] = None
        self._addresses: typing.Optional[AsyncAddressesClient] = None
        self._routing: typing.Optional[AsyncRoutingClient] = None
        self._resolution: typing.Optional[AsyncResolutionClient] = None
        self._changes: typing.Optional[AsyncChangesClient] = None
        self._security: typing.Optional[AsyncSecurityClient] = None
        self._proxy: typing.Optional[AsyncProxyClient] = None
        self._hosts: typing.Optional[AsyncHostsClient] = None
        self._services: typing.Optional[AsyncServicesClient] = None
        self._tasks: typing.Optional[AsyncTasksClient] = None

    @property
    def interfaces(self):
        if self._interfaces is None:
            from .interfaces.client import AsyncInterfacesClient

            self._interfaces = AsyncInterfacesClient(client_wrapper=self._client_wrapper)
        return self._interfaces

    @property
    def bridges(self):
        if self._bridges is None:
            from .bridges.client import AsyncBridgesClient

            self._bridges = AsyncBridgesClient(client_wrapper=self._client_wrapper)
        return self._bridges

    @property
    def addresses(self):
        if self._addresses is None:
            from .addresses.client import AsyncAddressesClient

            self._addresses = AsyncAddressesClient(client_wrapper=self._client_wrapper)
        return self._addresses

    @property
    def routing(self):
        if self._routing is None:
            from .routing.client import AsyncRoutingClient

            self._routing = AsyncRoutingClient(client_wrapper=self._client_wrapper)
        return self._routing

    @property
    def resolution(self):
        if self._resolution is None:
            from .resolution.client import AsyncResolutionClient

            self._resolution = AsyncResolutionClient(client_wrapper=self._client_wrapper)
        return self._resolution

    @property
    def changes(self):
        if self._changes is None:
            from .changes.client import AsyncChangesClient

            self._changes = AsyncChangesClient(client_wrapper=self._client_wrapper)
        return self._changes

    @property
    def security(self):
        if self._security is None:
            from .security.client import AsyncSecurityClient

            self._security = AsyncSecurityClient(client_wrapper=self._client_wrapper)
        return self._security

    @property
    def proxy(self):
        if self._proxy is None:
            from .proxy.client import AsyncProxyClient

            self._proxy = AsyncProxyClient(client_wrapper=self._client_wrapper)
        return self._proxy

    @property
    def hosts(self):
        if self._hosts is None:
            from .hosts.client import AsyncHostsClient

            self._hosts = AsyncHostsClient(client_wrapper=self._client_wrapper)
        return self._hosts

    @property
    def services(self):
        if self._services is None:
            from .services.client import AsyncServicesClient

            self._services = AsyncServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import AsyncTasksClient

            self._tasks = AsyncTasksClient(client_wrapper=self._client_wrapper)
        return self._tasks


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
