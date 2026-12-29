

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .artifacts.client import ArtifactsClient, AsyncArtifactsClient
    from .cache.client import AsyncCacheClient, CacheClient
    from .jobs.client import AsyncJobsClient, JobsClient
    from .oidc.client import AsyncOidcClient, OidcClient
    from .permissions.client import AsyncPermissionsClient, PermissionsClient
    from .secrets.client import AsyncSecretsClient, SecretsClient
    from .self_hosted_runner_groups.client import AsyncSelfHostedRunnerGroupsClient, SelfHostedRunnerGroupsClient
    from .self_hosted_runners.client import AsyncSelfHostedRunnersClient, SelfHostedRunnersClient
    from .variables.client import AsyncVariablesClient, VariablesClient
    from .workflow_runs.client import AsyncWorkflowRunsClient, WorkflowRunsClient
    from .workflows.client import AsyncWorkflowsClient, WorkflowsClient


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
        self._workflows: typing.Optional[WorkflowsClient] = None
        self._workflow_runs: typing.Optional[WorkflowRunsClient] = None
        self._jobs: typing.Optional[JobsClient] = None
        self._artifacts: typing.Optional[ArtifactsClient] = None
        self._cache: typing.Optional[CacheClient] = None
        self._secrets: typing.Optional[SecretsClient] = None
        self._variables: typing.Optional[VariablesClient] = None
        self._self_hosted_runners: typing.Optional[SelfHostedRunnersClient] = None
        self._permissions: typing.Optional[PermissionsClient] = None
        self._oidc: typing.Optional[OidcClient] = None
        self._self_hosted_runner_groups: typing.Optional[SelfHostedRunnerGroupsClient] = None

    @property
    def workflows(self):
        if self._workflows is None:
            from .workflows.client import WorkflowsClient

            self._workflows = WorkflowsClient(client_wrapper=self._client_wrapper)
        return self._workflows

    @property
    def workflow_runs(self):
        if self._workflow_runs is None:
            from .workflow_runs.client import WorkflowRunsClient

            self._workflow_runs = WorkflowRunsClient(client_wrapper=self._client_wrapper)
        return self._workflow_runs

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import JobsClient

            self._jobs = JobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def artifacts(self):
        if self._artifacts is None:
            from .artifacts.client import ArtifactsClient

            self._artifacts = ArtifactsClient(client_wrapper=self._client_wrapper)
        return self._artifacts

    @property
    def cache(self):
        if self._cache is None:
            from .cache.client import CacheClient

            self._cache = CacheClient(client_wrapper=self._client_wrapper)
        return self._cache

    @property
    def secrets(self):
        if self._secrets is None:
            from .secrets.client import SecretsClient

            self._secrets = SecretsClient(client_wrapper=self._client_wrapper)
        return self._secrets

    @property
    def variables(self):
        if self._variables is None:
            from .variables.client import VariablesClient

            self._variables = VariablesClient(client_wrapper=self._client_wrapper)
        return self._variables

    @property
    def self_hosted_runners(self):
        if self._self_hosted_runners is None:
            from .self_hosted_runners.client import SelfHostedRunnersClient

            self._self_hosted_runners = SelfHostedRunnersClient(client_wrapper=self._client_wrapper)
        return self._self_hosted_runners

    @property
    def permissions(self):
        if self._permissions is None:
            from .permissions.client import PermissionsClient

            self._permissions = PermissionsClient(client_wrapper=self._client_wrapper)
        return self._permissions

    @property
    def oidc(self):
        if self._oidc is None:
            from .oidc.client import OidcClient

            self._oidc = OidcClient(client_wrapper=self._client_wrapper)
        return self._oidc

    @property
    def self_hosted_runner_groups(self):
        if self._self_hosted_runner_groups is None:
            from .self_hosted_runner_groups.client import SelfHostedRunnerGroupsClient

            self._self_hosted_runner_groups = SelfHostedRunnerGroupsClient(client_wrapper=self._client_wrapper)
        return self._self_hosted_runner_groups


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
        self._workflows: typing.Optional[AsyncWorkflowsClient] = None
        self._workflow_runs: typing.Optional[AsyncWorkflowRunsClient] = None
        self._jobs: typing.Optional[AsyncJobsClient] = None
        self._artifacts: typing.Optional[AsyncArtifactsClient] = None
        self._cache: typing.Optional[AsyncCacheClient] = None
        self._secrets: typing.Optional[AsyncSecretsClient] = None
        self._variables: typing.Optional[AsyncVariablesClient] = None
        self._self_hosted_runners: typing.Optional[AsyncSelfHostedRunnersClient] = None
        self._permissions: typing.Optional[AsyncPermissionsClient] = None
        self._oidc: typing.Optional[AsyncOidcClient] = None
        self._self_hosted_runner_groups: typing.Optional[AsyncSelfHostedRunnerGroupsClient] = None

    @property
    def workflows(self):
        if self._workflows is None:
            from .workflows.client import AsyncWorkflowsClient

            self._workflows = AsyncWorkflowsClient(client_wrapper=self._client_wrapper)
        return self._workflows

    @property
    def workflow_runs(self):
        if self._workflow_runs is None:
            from .workflow_runs.client import AsyncWorkflowRunsClient

            self._workflow_runs = AsyncWorkflowRunsClient(client_wrapper=self._client_wrapper)
        return self._workflow_runs

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import AsyncJobsClient

            self._jobs = AsyncJobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def artifacts(self):
        if self._artifacts is None:
            from .artifacts.client import AsyncArtifactsClient

            self._artifacts = AsyncArtifactsClient(client_wrapper=self._client_wrapper)
        return self._artifacts

    @property
    def cache(self):
        if self._cache is None:
            from .cache.client import AsyncCacheClient

            self._cache = AsyncCacheClient(client_wrapper=self._client_wrapper)
        return self._cache

    @property
    def secrets(self):
        if self._secrets is None:
            from .secrets.client import AsyncSecretsClient

            self._secrets = AsyncSecretsClient(client_wrapper=self._client_wrapper)
        return self._secrets

    @property
    def variables(self):
        if self._variables is None:
            from .variables.client import AsyncVariablesClient

            self._variables = AsyncVariablesClient(client_wrapper=self._client_wrapper)
        return self._variables

    @property
    def self_hosted_runners(self):
        if self._self_hosted_runners is None:
            from .self_hosted_runners.client import AsyncSelfHostedRunnersClient

            self._self_hosted_runners = AsyncSelfHostedRunnersClient(client_wrapper=self._client_wrapper)
        return self._self_hosted_runners

    @property
    def permissions(self):
        if self._permissions is None:
            from .permissions.client import AsyncPermissionsClient

            self._permissions = AsyncPermissionsClient(client_wrapper=self._client_wrapper)
        return self._permissions

    @property
    def oidc(self):
        if self._oidc is None:
            from .oidc.client import AsyncOidcClient

            self._oidc = AsyncOidcClient(client_wrapper=self._client_wrapper)
        return self._oidc

    @property
    def self_hosted_runner_groups(self):
        if self._self_hosted_runner_groups is None:
            from .self_hosted_runner_groups.client import AsyncSelfHostedRunnerGroupsClient

            self._self_hosted_runner_groups = AsyncSelfHostedRunnerGroupsClient(client_wrapper=self._client_wrapper)
        return self._self_hosted_runner_groups


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
