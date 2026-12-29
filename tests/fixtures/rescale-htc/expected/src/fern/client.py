

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .container_registry_resource.client import (
        AsyncContainerRegistryResourceClient,
        ContainerRegistryResourceClient,
    )
    from .infrastructure_resource.client import AsyncInfrastructureResourceClient, InfrastructureResourceClient
    from .job_resource.client import AsyncJobResourceClient, JobResourceClient
    from .metrics_resource.client import AsyncMetricsResourceClient, MetricsResourceClient
    from .project_resource.client import AsyncProjectResourceClient, ProjectResourceClient
    from .provider_resource.client import AsyncProviderResourceClient, ProviderResourceClient
    from .storage_resource.client import AsyncStorageResourceClient, StorageResourceClient
    from .task_resource.client import AsyncTaskResourceClient, TaskResourceClient
    from .token_resource.client import AsyncTokenResourceClient, TokenResourceClient
    from .workspace_resource.client import AsyncWorkspaceResourceClient, WorkspaceResourceClient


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
        self._token_resource: typing.Optional[TokenResourceClient] = None
        self._provider_resource: typing.Optional[ProviderResourceClient] = None
        self._metrics_resource: typing.Optional[MetricsResourceClient] = None
        self._project_resource: typing.Optional[ProjectResourceClient] = None
        self._container_registry_resource: typing.Optional[ContainerRegistryResourceClient] = None
        self._task_resource: typing.Optional[TaskResourceClient] = None
        self._job_resource: typing.Optional[JobResourceClient] = None
        self._storage_resource: typing.Optional[StorageResourceClient] = None
        self._workspace_resource: typing.Optional[WorkspaceResourceClient] = None
        self._infrastructure_resource: typing.Optional[InfrastructureResourceClient] = None

    @property
    def token_resource(self):
        if self._token_resource is None:
            from .token_resource.client import TokenResourceClient

            self._token_resource = TokenResourceClient(client_wrapper=self._client_wrapper)
        return self._token_resource

    @property
    def provider_resource(self):
        if self._provider_resource is None:
            from .provider_resource.client import ProviderResourceClient

            self._provider_resource = ProviderResourceClient(client_wrapper=self._client_wrapper)
        return self._provider_resource

    @property
    def metrics_resource(self):
        if self._metrics_resource is None:
            from .metrics_resource.client import MetricsResourceClient

            self._metrics_resource = MetricsResourceClient(client_wrapper=self._client_wrapper)
        return self._metrics_resource

    @property
    def project_resource(self):
        if self._project_resource is None:
            from .project_resource.client import ProjectResourceClient

            self._project_resource = ProjectResourceClient(client_wrapper=self._client_wrapper)
        return self._project_resource

    @property
    def container_registry_resource(self):
        if self._container_registry_resource is None:
            from .container_registry_resource.client import ContainerRegistryResourceClient

            self._container_registry_resource = ContainerRegistryResourceClient(client_wrapper=self._client_wrapper)
        return self._container_registry_resource

    @property
    def task_resource(self):
        if self._task_resource is None:
            from .task_resource.client import TaskResourceClient

            self._task_resource = TaskResourceClient(client_wrapper=self._client_wrapper)
        return self._task_resource

    @property
    def job_resource(self):
        if self._job_resource is None:
            from .job_resource.client import JobResourceClient

            self._job_resource = JobResourceClient(client_wrapper=self._client_wrapper)
        return self._job_resource

    @property
    def storage_resource(self):
        if self._storage_resource is None:
            from .storage_resource.client import StorageResourceClient

            self._storage_resource = StorageResourceClient(client_wrapper=self._client_wrapper)
        return self._storage_resource

    @property
    def workspace_resource(self):
        if self._workspace_resource is None:
            from .workspace_resource.client import WorkspaceResourceClient

            self._workspace_resource = WorkspaceResourceClient(client_wrapper=self._client_wrapper)
        return self._workspace_resource

    @property
    def infrastructure_resource(self):
        if self._infrastructure_resource is None:
            from .infrastructure_resource.client import InfrastructureResourceClient

            self._infrastructure_resource = InfrastructureResourceClient(client_wrapper=self._client_wrapper)
        return self._infrastructure_resource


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
        self._token_resource: typing.Optional[AsyncTokenResourceClient] = None
        self._provider_resource: typing.Optional[AsyncProviderResourceClient] = None
        self._metrics_resource: typing.Optional[AsyncMetricsResourceClient] = None
        self._project_resource: typing.Optional[AsyncProjectResourceClient] = None
        self._container_registry_resource: typing.Optional[AsyncContainerRegistryResourceClient] = None
        self._task_resource: typing.Optional[AsyncTaskResourceClient] = None
        self._job_resource: typing.Optional[AsyncJobResourceClient] = None
        self._storage_resource: typing.Optional[AsyncStorageResourceClient] = None
        self._workspace_resource: typing.Optional[AsyncWorkspaceResourceClient] = None
        self._infrastructure_resource: typing.Optional[AsyncInfrastructureResourceClient] = None

    @property
    def token_resource(self):
        if self._token_resource is None:
            from .token_resource.client import AsyncTokenResourceClient

            self._token_resource = AsyncTokenResourceClient(client_wrapper=self._client_wrapper)
        return self._token_resource

    @property
    def provider_resource(self):
        if self._provider_resource is None:
            from .provider_resource.client import AsyncProviderResourceClient

            self._provider_resource = AsyncProviderResourceClient(client_wrapper=self._client_wrapper)
        return self._provider_resource

    @property
    def metrics_resource(self):
        if self._metrics_resource is None:
            from .metrics_resource.client import AsyncMetricsResourceClient

            self._metrics_resource = AsyncMetricsResourceClient(client_wrapper=self._client_wrapper)
        return self._metrics_resource

    @property
    def project_resource(self):
        if self._project_resource is None:
            from .project_resource.client import AsyncProjectResourceClient

            self._project_resource = AsyncProjectResourceClient(client_wrapper=self._client_wrapper)
        return self._project_resource

    @property
    def container_registry_resource(self):
        if self._container_registry_resource is None:
            from .container_registry_resource.client import AsyncContainerRegistryResourceClient

            self._container_registry_resource = AsyncContainerRegistryResourceClient(
                client_wrapper=self._client_wrapper
            )
        return self._container_registry_resource

    @property
    def task_resource(self):
        if self._task_resource is None:
            from .task_resource.client import AsyncTaskResourceClient

            self._task_resource = AsyncTaskResourceClient(client_wrapper=self._client_wrapper)
        return self._task_resource

    @property
    def job_resource(self):
        if self._job_resource is None:
            from .job_resource.client import AsyncJobResourceClient

            self._job_resource = AsyncJobResourceClient(client_wrapper=self._client_wrapper)
        return self._job_resource

    @property
    def storage_resource(self):
        if self._storage_resource is None:
            from .storage_resource.client import AsyncStorageResourceClient

            self._storage_resource = AsyncStorageResourceClient(client_wrapper=self._client_wrapper)
        return self._storage_resource

    @property
    def workspace_resource(self):
        if self._workspace_resource is None:
            from .workspace_resource.client import AsyncWorkspaceResourceClient

            self._workspace_resource = AsyncWorkspaceResourceClient(client_wrapper=self._client_wrapper)
        return self._workspace_resource

    @property
    def infrastructure_resource(self):
        if self._infrastructure_resource is None:
            from .infrastructure_resource.client import AsyncInfrastructureResourceClient

            self._infrastructure_resource = AsyncInfrastructureResourceClient(client_wrapper=self._client_wrapper)
        return self._infrastructure_resource


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
