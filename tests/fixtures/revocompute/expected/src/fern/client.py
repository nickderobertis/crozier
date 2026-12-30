

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .gpu_credits.client import AsyncGpuCreditsClient, GpuCreditsClient
    from .infrastructure.client import AsyncInfrastructureClient, InfrastructureClient
    from .results.client import AsyncResultsClient, ResultsClient
    from .runner_access.client import AsyncRunnerAccessClient, RunnerAccessClient
    from .service_discovery.client import AsyncServiceDiscoveryClient, ServiceDiscoveryClient
    from .task_types.client import AsyncTaskTypesClient, TaskTypesClient
    from .tasks.client import AsyncTasksClient, TasksClient
    from .tools.client import AsyncToolsClient, ToolsClient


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



    api_key : str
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
        api_key="YOUR_API_KEY",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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
        self._service_discovery: typing.Optional[ServiceDiscoveryClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._task_types: typing.Optional[TaskTypesClient] = None
        self._runner_access: typing.Optional[RunnerAccessClient] = None
        self._infrastructure: typing.Optional[InfrastructureClient] = None
        self._gpu_credits: typing.Optional[GpuCreditsClient] = None
        self._tasks: typing.Optional[TasksClient] = None
        self._tools: typing.Optional[ToolsClient] = None
        self._results: typing.Optional[ResultsClient] = None

    @property
    def service_discovery(self):
        if self._service_discovery is None:
            from .service_discovery.client import ServiceDiscoveryClient

            self._service_discovery = ServiceDiscoveryClient(client_wrapper=self._client_wrapper)
        return self._service_discovery

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def task_types(self):
        if self._task_types is None:
            from .task_types.client import TaskTypesClient

            self._task_types = TaskTypesClient(client_wrapper=self._client_wrapper)
        return self._task_types

    @property
    def runner_access(self):
        if self._runner_access is None:
            from .runner_access.client import RunnerAccessClient

            self._runner_access = RunnerAccessClient(client_wrapper=self._client_wrapper)
        return self._runner_access

    @property
    def infrastructure(self):
        if self._infrastructure is None:
            from .infrastructure.client import InfrastructureClient

            self._infrastructure = InfrastructureClient(client_wrapper=self._client_wrapper)
        return self._infrastructure

    @property
    def gpu_credits(self):
        if self._gpu_credits is None:
            from .gpu_credits.client import GpuCreditsClient

            self._gpu_credits = GpuCreditsClient(client_wrapper=self._client_wrapper)
        return self._gpu_credits

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import TasksClient

            self._tasks = TasksClient(client_wrapper=self._client_wrapper)
        return self._tasks

    @property
    def tools(self):
        if self._tools is None:
            from .tools.client import ToolsClient

            self._tools = ToolsClient(client_wrapper=self._client_wrapper)
        return self._tools

    @property
    def results(self):
        if self._results is None:
            from .results.client import ResultsClient

            self._results = ResultsClient(client_wrapper=self._client_wrapper)
        return self._results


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



    api_key : str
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
        api_key="YOUR_API_KEY",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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
        self._service_discovery: typing.Optional[AsyncServiceDiscoveryClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._task_types: typing.Optional[AsyncTaskTypesClient] = None
        self._runner_access: typing.Optional[AsyncRunnerAccessClient] = None
        self._infrastructure: typing.Optional[AsyncInfrastructureClient] = None
        self._gpu_credits: typing.Optional[AsyncGpuCreditsClient] = None
        self._tasks: typing.Optional[AsyncTasksClient] = None
        self._tools: typing.Optional[AsyncToolsClient] = None
        self._results: typing.Optional[AsyncResultsClient] = None

    @property
    def service_discovery(self):
        if self._service_discovery is None:
            from .service_discovery.client import AsyncServiceDiscoveryClient

            self._service_discovery = AsyncServiceDiscoveryClient(client_wrapper=self._client_wrapper)
        return self._service_discovery

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def task_types(self):
        if self._task_types is None:
            from .task_types.client import AsyncTaskTypesClient

            self._task_types = AsyncTaskTypesClient(client_wrapper=self._client_wrapper)
        return self._task_types

    @property
    def runner_access(self):
        if self._runner_access is None:
            from .runner_access.client import AsyncRunnerAccessClient

            self._runner_access = AsyncRunnerAccessClient(client_wrapper=self._client_wrapper)
        return self._runner_access

    @property
    def infrastructure(self):
        if self._infrastructure is None:
            from .infrastructure.client import AsyncInfrastructureClient

            self._infrastructure = AsyncInfrastructureClient(client_wrapper=self._client_wrapper)
        return self._infrastructure

    @property
    def gpu_credits(self):
        if self._gpu_credits is None:
            from .gpu_credits.client import AsyncGpuCreditsClient

            self._gpu_credits = AsyncGpuCreditsClient(client_wrapper=self._client_wrapper)
        return self._gpu_credits

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import AsyncTasksClient

            self._tasks = AsyncTasksClient(client_wrapper=self._client_wrapper)
        return self._tasks

    @property
    def tools(self):
        if self._tools is None:
            from .tools.client import AsyncToolsClient

            self._tools = AsyncToolsClient(client_wrapper=self._client_wrapper)
        return self._tools

    @property
    def results(self):
        if self._results is None:
            from .results.client import AsyncResultsClient

            self._results = AsyncResultsClient(client_wrapper=self._client_wrapper)
        return self._results


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
