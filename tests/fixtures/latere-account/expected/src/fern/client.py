

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .agents.client import AgentsClient, AsyncAgentsClient
    from .apps.client import AppsClient, AsyncAppsClient
    from .arrival.client import ArrivalClient, AsyncArrivalClient
    from .data.client import AsyncDataClient, DataClient
    from .devices.client import AsyncDevicesClient, DevicesClient
    from .effort.client import AsyncEffortClient, EffortClient
    from .environments.client import AsyncEnvironmentsClient, EnvironmentsClient
    from .memory.client import AsyncMemoryClient, MemoryClient
    from .preferences.client import AsyncPreferencesClient, PreferencesClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .shares.client import AsyncSharesClient, SharesClient
    from .storage.client import AsyncStorageClient, StorageClient
    from .triggers.client import AsyncTriggersClient, TriggersClient
    from .wallet.client import AsyncWalletClient, WalletClient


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
        self._agents: typing.Optional[AgentsClient] = None
        self._apps: typing.Optional[AppsClient] = None
        self._arrival: typing.Optional[ArrivalClient] = None
        self._data: typing.Optional[DataClient] = None
        self._devices: typing.Optional[DevicesClient] = None
        self._effort: typing.Optional[EffortClient] = None
        self._environments: typing.Optional[EnvironmentsClient] = None
        self._memory: typing.Optional[MemoryClient] = None
        self._preferences: typing.Optional[PreferencesClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._shares: typing.Optional[SharesClient] = None
        self._storage: typing.Optional[StorageClient] = None
        self._triggers: typing.Optional[TriggersClient] = None
        self._wallet: typing.Optional[WalletClient] = None

    @property
    def agents(self):
        if self._agents is None:
            from .agents.client import AgentsClient

            self._agents = AgentsClient(client_wrapper=self._client_wrapper)
        return self._agents

    @property
    def apps(self):
        if self._apps is None:
            from .apps.client import AppsClient

            self._apps = AppsClient(client_wrapper=self._client_wrapper)
        return self._apps

    @property
    def arrival(self):
        if self._arrival is None:
            from .arrival.client import ArrivalClient

            self._arrival = ArrivalClient(client_wrapper=self._client_wrapper)
        return self._arrival

    @property
    def data(self):
        if self._data is None:
            from .data.client import DataClient

            self._data = DataClient(client_wrapper=self._client_wrapper)
        return self._data

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import DevicesClient

            self._devices = DevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def effort(self):
        if self._effort is None:
            from .effort.client import EffortClient

            self._effort = EffortClient(client_wrapper=self._client_wrapper)
        return self._effort

    @property
    def environments(self):
        if self._environments is None:
            from .environments.client import EnvironmentsClient

            self._environments = EnvironmentsClient(client_wrapper=self._client_wrapper)
        return self._environments

    @property
    def memory(self):
        if self._memory is None:
            from .memory.client import MemoryClient

            self._memory = MemoryClient(client_wrapper=self._client_wrapper)
        return self._memory

    @property
    def preferences(self):
        if self._preferences is None:
            from .preferences.client import PreferencesClient

            self._preferences = PreferencesClient(client_wrapper=self._client_wrapper)
        return self._preferences

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import SharesClient

            self._shares = SharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def storage(self):
        if self._storage is None:
            from .storage.client import StorageClient

            self._storage = StorageClient(client_wrapper=self._client_wrapper)
        return self._storage

    @property
    def triggers(self):
        if self._triggers is None:
            from .triggers.client import TriggersClient

            self._triggers = TriggersClient(client_wrapper=self._client_wrapper)
        return self._triggers

    @property
    def wallet(self):
        if self._wallet is None:
            from .wallet.client import WalletClient

            self._wallet = WalletClient(client_wrapper=self._client_wrapper)
        return self._wallet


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
        self._agents: typing.Optional[AsyncAgentsClient] = None
        self._apps: typing.Optional[AsyncAppsClient] = None
        self._arrival: typing.Optional[AsyncArrivalClient] = None
        self._data: typing.Optional[AsyncDataClient] = None
        self._devices: typing.Optional[AsyncDevicesClient] = None
        self._effort: typing.Optional[AsyncEffortClient] = None
        self._environments: typing.Optional[AsyncEnvironmentsClient] = None
        self._memory: typing.Optional[AsyncMemoryClient] = None
        self._preferences: typing.Optional[AsyncPreferencesClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._shares: typing.Optional[AsyncSharesClient] = None
        self._storage: typing.Optional[AsyncStorageClient] = None
        self._triggers: typing.Optional[AsyncTriggersClient] = None
        self._wallet: typing.Optional[AsyncWalletClient] = None

    @property
    def agents(self):
        if self._agents is None:
            from .agents.client import AsyncAgentsClient

            self._agents = AsyncAgentsClient(client_wrapper=self._client_wrapper)
        return self._agents

    @property
    def apps(self):
        if self._apps is None:
            from .apps.client import AsyncAppsClient

            self._apps = AsyncAppsClient(client_wrapper=self._client_wrapper)
        return self._apps

    @property
    def arrival(self):
        if self._arrival is None:
            from .arrival.client import AsyncArrivalClient

            self._arrival = AsyncArrivalClient(client_wrapper=self._client_wrapper)
        return self._arrival

    @property
    def data(self):
        if self._data is None:
            from .data.client import AsyncDataClient

            self._data = AsyncDataClient(client_wrapper=self._client_wrapper)
        return self._data

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import AsyncDevicesClient

            self._devices = AsyncDevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def effort(self):
        if self._effort is None:
            from .effort.client import AsyncEffortClient

            self._effort = AsyncEffortClient(client_wrapper=self._client_wrapper)
        return self._effort

    @property
    def environments(self):
        if self._environments is None:
            from .environments.client import AsyncEnvironmentsClient

            self._environments = AsyncEnvironmentsClient(client_wrapper=self._client_wrapper)
        return self._environments

    @property
    def memory(self):
        if self._memory is None:
            from .memory.client import AsyncMemoryClient

            self._memory = AsyncMemoryClient(client_wrapper=self._client_wrapper)
        return self._memory

    @property
    def preferences(self):
        if self._preferences is None:
            from .preferences.client import AsyncPreferencesClient

            self._preferences = AsyncPreferencesClient(client_wrapper=self._client_wrapper)
        return self._preferences

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import AsyncSharesClient

            self._shares = AsyncSharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def storage(self):
        if self._storage is None:
            from .storage.client import AsyncStorageClient

            self._storage = AsyncStorageClient(client_wrapper=self._client_wrapper)
        return self._storage

    @property
    def triggers(self):
        if self._triggers is None:
            from .triggers.client import AsyncTriggersClient

            self._triggers = AsyncTriggersClient(client_wrapper=self._client_wrapper)
        return self._triggers

    @property
    def wallet(self):
        if self._wallet is None:
            from .wallet.client import AsyncWalletClient

            self._wallet = AsyncWalletClient(client_wrapper=self._client_wrapper)
        return self._wallet


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
