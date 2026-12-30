

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .agent_library.client import AgentLibraryClient, AsyncAgentLibraryClient
    from .agents.client import AgentsClient, AsyncAgentsClient
    from .ai_gateway.client import AiGatewayClient, AsyncAiGatewayClient
    from .ai_gateway_conversations.client import AiGatewayConversationsClient, AsyncAiGatewayConversationsClient
    from .ai_gateway_files.client import AiGatewayFilesClient, AsyncAiGatewayFilesClient
    from .app_configure.client import AppConfigureClient, AsyncAppConfigureClient
    from .auth.client import AsyncAuthClient, AuthClient
    from .auth_z.client import AsyncAuthZClient, AuthZClient
    from .automation_jobs.client import AsyncAutomationJobsClient, AutomationJobsClient
    from .background_agent_jobs.client import AsyncBackgroundAgentJobsClient, BackgroundAgentJobsClient
    from .brain.client import AsyncBrainClient, BrainClient
    from .console.client import AsyncConsoleClient, ConsoleClient
    from .control_plane_plugins.client import AsyncControlPlanePluginsClient, ControlPlanePluginsClient
    from .identity_mappings.client import AsyncIdentityMappingsClient, IdentityMappingsClient
    from .identity_providers.client import AsyncIdentityProvidersClient, IdentityProvidersClient
    from .oidc_clients.client import AsyncOidcClientsClient, OidcClientsClient
    from .principals.client import AsyncPrincipalsClient, PrincipalsClient
    from .schedule.client import AsyncScheduleClient, ScheduleClient
    from .sessions.client import AsyncSessionsClient, SessionsClient
    from .signal_bindings.client import AsyncSignalBindingsClient, SignalBindingsClient
    from .webhooks.client import AsyncWebhooksClient, WebhooksClient
    from .worker_env.client import AsyncWorkerEnvClient, WorkerEnvClient
    from .workers.client import AsyncWorkersClient, WorkersClient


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
        self._ai_gateway_files: typing.Optional[AiGatewayFilesClient] = None
        self._ai_gateway: typing.Optional[AiGatewayClient] = None
        self._workers: typing.Optional[WorkersClient] = None
        self._schedule: typing.Optional[ScheduleClient] = None
        self._identity_providers: typing.Optional[IdentityProvidersClient] = None
        self._control_plane_plugins: typing.Optional[ControlPlanePluginsClient] = None
        self._principals: typing.Optional[PrincipalsClient] = None
        self._brain: typing.Optional[BrainClient] = None
        self._app_configure: typing.Optional[AppConfigureClient] = None
        self._auth_z: typing.Optional[AuthZClient] = None
        self._agents: typing.Optional[AgentsClient] = None
        self._signal_bindings: typing.Optional[SignalBindingsClient] = None
        self._agent_library: typing.Optional[AgentLibraryClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._identity_mappings: typing.Optional[IdentityMappingsClient] = None
        self._background_agent_jobs: typing.Optional[BackgroundAgentJobsClient] = None
        self._oidc_clients: typing.Optional[OidcClientsClient] = None
        self._worker_env: typing.Optional[WorkerEnvClient] = None
        self._automation_jobs: typing.Optional[AutomationJobsClient] = None
        self._ai_gateway_conversations: typing.Optional[AiGatewayConversationsClient] = None
        self._auth: typing.Optional[AuthClient] = None
        self._sessions: typing.Optional[SessionsClient] = None
        self._console: typing.Optional[ConsoleClient] = None

    @property
    def ai_gateway_files(self):
        if self._ai_gateway_files is None:
            from .ai_gateway_files.client import AiGatewayFilesClient

            self._ai_gateway_files = AiGatewayFilesClient(client_wrapper=self._client_wrapper)
        return self._ai_gateway_files

    @property
    def ai_gateway(self):
        if self._ai_gateway is None:
            from .ai_gateway.client import AiGatewayClient

            self._ai_gateway = AiGatewayClient(client_wrapper=self._client_wrapper)
        return self._ai_gateway

    @property
    def workers(self):
        if self._workers is None:
            from .workers.client import WorkersClient

            self._workers = WorkersClient(client_wrapper=self._client_wrapper)
        return self._workers

    @property
    def schedule(self):
        if self._schedule is None:
            from .schedule.client import ScheduleClient

            self._schedule = ScheduleClient(client_wrapper=self._client_wrapper)
        return self._schedule

    @property
    def identity_providers(self):
        if self._identity_providers is None:
            from .identity_providers.client import IdentityProvidersClient

            self._identity_providers = IdentityProvidersClient(client_wrapper=self._client_wrapper)
        return self._identity_providers

    @property
    def control_plane_plugins(self):
        if self._control_plane_plugins is None:
            from .control_plane_plugins.client import ControlPlanePluginsClient

            self._control_plane_plugins = ControlPlanePluginsClient(client_wrapper=self._client_wrapper)
        return self._control_plane_plugins

    @property
    def principals(self):
        if self._principals is None:
            from .principals.client import PrincipalsClient

            self._principals = PrincipalsClient(client_wrapper=self._client_wrapper)
        return self._principals

    @property
    def brain(self):
        if self._brain is None:
            from .brain.client import BrainClient

            self._brain = BrainClient(client_wrapper=self._client_wrapper)
        return self._brain

    @property
    def app_configure(self):
        if self._app_configure is None:
            from .app_configure.client import AppConfigureClient

            self._app_configure = AppConfigureClient(client_wrapper=self._client_wrapper)
        return self._app_configure

    @property
    def auth_z(self):
        if self._auth_z is None:
            from .auth_z.client import AuthZClient

            self._auth_z = AuthZClient(client_wrapper=self._client_wrapper)
        return self._auth_z

    @property
    def agents(self):
        if self._agents is None:
            from .agents.client import AgentsClient

            self._agents = AgentsClient(client_wrapper=self._client_wrapper)
        return self._agents

    @property
    def signal_bindings(self):
        if self._signal_bindings is None:
            from .signal_bindings.client import SignalBindingsClient

            self._signal_bindings = SignalBindingsClient(client_wrapper=self._client_wrapper)
        return self._signal_bindings

    @property
    def agent_library(self):
        if self._agent_library is None:
            from .agent_library.client import AgentLibraryClient

            self._agent_library = AgentLibraryClient(client_wrapper=self._client_wrapper)
        return self._agent_library

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def identity_mappings(self):
        if self._identity_mappings is None:
            from .identity_mappings.client import IdentityMappingsClient

            self._identity_mappings = IdentityMappingsClient(client_wrapper=self._client_wrapper)
        return self._identity_mappings

    @property
    def background_agent_jobs(self):
        if self._background_agent_jobs is None:
            from .background_agent_jobs.client import BackgroundAgentJobsClient

            self._background_agent_jobs = BackgroundAgentJobsClient(client_wrapper=self._client_wrapper)
        return self._background_agent_jobs

    @property
    def oidc_clients(self):
        if self._oidc_clients is None:
            from .oidc_clients.client import OidcClientsClient

            self._oidc_clients = OidcClientsClient(client_wrapper=self._client_wrapper)
        return self._oidc_clients

    @property
    def worker_env(self):
        if self._worker_env is None:
            from .worker_env.client import WorkerEnvClient

            self._worker_env = WorkerEnvClient(client_wrapper=self._client_wrapper)
        return self._worker_env

    @property
    def automation_jobs(self):
        if self._automation_jobs is None:
            from .automation_jobs.client import AutomationJobsClient

            self._automation_jobs = AutomationJobsClient(client_wrapper=self._client_wrapper)
        return self._automation_jobs

    @property
    def ai_gateway_conversations(self):
        if self._ai_gateway_conversations is None:
            from .ai_gateway_conversations.client import AiGatewayConversationsClient

            self._ai_gateway_conversations = AiGatewayConversationsClient(client_wrapper=self._client_wrapper)
        return self._ai_gateway_conversations

    @property
    def auth(self):
        if self._auth is None:
            from .auth.client import AuthClient

            self._auth = AuthClient(client_wrapper=self._client_wrapper)
        return self._auth

    @property
    def sessions(self):
        if self._sessions is None:
            from .sessions.client import SessionsClient

            self._sessions = SessionsClient(client_wrapper=self._client_wrapper)
        return self._sessions

    @property
    def console(self):
        if self._console is None:
            from .console.client import ConsoleClient

            self._console = ConsoleClient(client_wrapper=self._client_wrapper)
        return self._console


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
        self._ai_gateway_files: typing.Optional[AsyncAiGatewayFilesClient] = None
        self._ai_gateway: typing.Optional[AsyncAiGatewayClient] = None
        self._workers: typing.Optional[AsyncWorkersClient] = None
        self._schedule: typing.Optional[AsyncScheduleClient] = None
        self._identity_providers: typing.Optional[AsyncIdentityProvidersClient] = None
        self._control_plane_plugins: typing.Optional[AsyncControlPlanePluginsClient] = None
        self._principals: typing.Optional[AsyncPrincipalsClient] = None
        self._brain: typing.Optional[AsyncBrainClient] = None
        self._app_configure: typing.Optional[AsyncAppConfigureClient] = None
        self._auth_z: typing.Optional[AsyncAuthZClient] = None
        self._agents: typing.Optional[AsyncAgentsClient] = None
        self._signal_bindings: typing.Optional[AsyncSignalBindingsClient] = None
        self._agent_library: typing.Optional[AsyncAgentLibraryClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._identity_mappings: typing.Optional[AsyncIdentityMappingsClient] = None
        self._background_agent_jobs: typing.Optional[AsyncBackgroundAgentJobsClient] = None
        self._oidc_clients: typing.Optional[AsyncOidcClientsClient] = None
        self._worker_env: typing.Optional[AsyncWorkerEnvClient] = None
        self._automation_jobs: typing.Optional[AsyncAutomationJobsClient] = None
        self._ai_gateway_conversations: typing.Optional[AsyncAiGatewayConversationsClient] = None
        self._auth: typing.Optional[AsyncAuthClient] = None
        self._sessions: typing.Optional[AsyncSessionsClient] = None
        self._console: typing.Optional[AsyncConsoleClient] = None

    @property
    def ai_gateway_files(self):
        if self._ai_gateway_files is None:
            from .ai_gateway_files.client import AsyncAiGatewayFilesClient

            self._ai_gateway_files = AsyncAiGatewayFilesClient(client_wrapper=self._client_wrapper)
        return self._ai_gateway_files

    @property
    def ai_gateway(self):
        if self._ai_gateway is None:
            from .ai_gateway.client import AsyncAiGatewayClient

            self._ai_gateway = AsyncAiGatewayClient(client_wrapper=self._client_wrapper)
        return self._ai_gateway

    @property
    def workers(self):
        if self._workers is None:
            from .workers.client import AsyncWorkersClient

            self._workers = AsyncWorkersClient(client_wrapper=self._client_wrapper)
        return self._workers

    @property
    def schedule(self):
        if self._schedule is None:
            from .schedule.client import AsyncScheduleClient

            self._schedule = AsyncScheduleClient(client_wrapper=self._client_wrapper)
        return self._schedule

    @property
    def identity_providers(self):
        if self._identity_providers is None:
            from .identity_providers.client import AsyncIdentityProvidersClient

            self._identity_providers = AsyncIdentityProvidersClient(client_wrapper=self._client_wrapper)
        return self._identity_providers

    @property
    def control_plane_plugins(self):
        if self._control_plane_plugins is None:
            from .control_plane_plugins.client import AsyncControlPlanePluginsClient

            self._control_plane_plugins = AsyncControlPlanePluginsClient(client_wrapper=self._client_wrapper)
        return self._control_plane_plugins

    @property
    def principals(self):
        if self._principals is None:
            from .principals.client import AsyncPrincipalsClient

            self._principals = AsyncPrincipalsClient(client_wrapper=self._client_wrapper)
        return self._principals

    @property
    def brain(self):
        if self._brain is None:
            from .brain.client import AsyncBrainClient

            self._brain = AsyncBrainClient(client_wrapper=self._client_wrapper)
        return self._brain

    @property
    def app_configure(self):
        if self._app_configure is None:
            from .app_configure.client import AsyncAppConfigureClient

            self._app_configure = AsyncAppConfigureClient(client_wrapper=self._client_wrapper)
        return self._app_configure

    @property
    def auth_z(self):
        if self._auth_z is None:
            from .auth_z.client import AsyncAuthZClient

            self._auth_z = AsyncAuthZClient(client_wrapper=self._client_wrapper)
        return self._auth_z

    @property
    def agents(self):
        if self._agents is None:
            from .agents.client import AsyncAgentsClient

            self._agents = AsyncAgentsClient(client_wrapper=self._client_wrapper)
        return self._agents

    @property
    def signal_bindings(self):
        if self._signal_bindings is None:
            from .signal_bindings.client import AsyncSignalBindingsClient

            self._signal_bindings = AsyncSignalBindingsClient(client_wrapper=self._client_wrapper)
        return self._signal_bindings

    @property
    def agent_library(self):
        if self._agent_library is None:
            from .agent_library.client import AsyncAgentLibraryClient

            self._agent_library = AsyncAgentLibraryClient(client_wrapper=self._client_wrapper)
        return self._agent_library

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def identity_mappings(self):
        if self._identity_mappings is None:
            from .identity_mappings.client import AsyncIdentityMappingsClient

            self._identity_mappings = AsyncIdentityMappingsClient(client_wrapper=self._client_wrapper)
        return self._identity_mappings

    @property
    def background_agent_jobs(self):
        if self._background_agent_jobs is None:
            from .background_agent_jobs.client import AsyncBackgroundAgentJobsClient

            self._background_agent_jobs = AsyncBackgroundAgentJobsClient(client_wrapper=self._client_wrapper)
        return self._background_agent_jobs

    @property
    def oidc_clients(self):
        if self._oidc_clients is None:
            from .oidc_clients.client import AsyncOidcClientsClient

            self._oidc_clients = AsyncOidcClientsClient(client_wrapper=self._client_wrapper)
        return self._oidc_clients

    @property
    def worker_env(self):
        if self._worker_env is None:
            from .worker_env.client import AsyncWorkerEnvClient

            self._worker_env = AsyncWorkerEnvClient(client_wrapper=self._client_wrapper)
        return self._worker_env

    @property
    def automation_jobs(self):
        if self._automation_jobs is None:
            from .automation_jobs.client import AsyncAutomationJobsClient

            self._automation_jobs = AsyncAutomationJobsClient(client_wrapper=self._client_wrapper)
        return self._automation_jobs

    @property
    def ai_gateway_conversations(self):
        if self._ai_gateway_conversations is None:
            from .ai_gateway_conversations.client import AsyncAiGatewayConversationsClient

            self._ai_gateway_conversations = AsyncAiGatewayConversationsClient(client_wrapper=self._client_wrapper)
        return self._ai_gateway_conversations

    @property
    def auth(self):
        if self._auth is None:
            from .auth.client import AsyncAuthClient

            self._auth = AsyncAuthClient(client_wrapper=self._client_wrapper)
        return self._auth

    @property
    def sessions(self):
        if self._sessions is None:
            from .sessions.client import AsyncSessionsClient

            self._sessions = AsyncSessionsClient(client_wrapper=self._client_wrapper)
        return self._sessions

    @property
    def console(self):
        if self._console is None:
            from .console.client import AsyncConsoleClient

            self._console = AsyncConsoleClient(client_wrapper=self._client_wrapper)
        return self._console
