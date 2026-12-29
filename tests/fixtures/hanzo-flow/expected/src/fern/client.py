

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .api_key.client import ApiKeyClient, AsyncApiKeyClient
    from .base.client import AsyncBaseClient, BaseClient
    from .chat.client import AsyncChatClient, ChatClient
    from .components_store.client import AsyncComponentsStoreClient, ComponentsStoreClient
    from .files.client import AsyncFilesClient, FilesClient
    from .flows.client import AsyncFlowsClient, FlowsClient
    from .folders.client import AsyncFoldersClient, FoldersClient
    from .health_check.client import AsyncHealthCheckClient, HealthCheckClient
    from .knowledge_bases.client import AsyncKnowledgeBasesClient, KnowledgeBasesClient
    from .log.client import AsyncLogClient, LogClient
    from .login.client import AsyncLoginClient, LoginClient
    from .mcp.client import AsyncMcpClient, McpClient
    from .mcp_projects.client import AsyncMcpProjectsClient, McpProjectsClient
    from .monitor.client import AsyncMonitorClient, MonitorClient
    from .open_ai_responses_api.client import AsyncOpenAiResponsesApiClient, OpenAiResponsesApiClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .users.client import AsyncUsersClient, UsersClient
    from .validate.client import AsyncValidateClient, ValidateClient
    from .variables.client import AsyncVariablesClient, VariablesClient
    from .voice.client import AsyncVoiceClient, VoiceClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._chat: typing.Optional[ChatClient] = None
        self._base: typing.Optional[BaseClient] = None
        self._validate: typing.Optional[ValidateClient] = None
        self._components_store: typing.Optional[ComponentsStoreClient] = None
        self._flows: typing.Optional[FlowsClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._api_key: typing.Optional[ApiKeyClient] = None
        self._login: typing.Optional[LoginClient] = None
        self._variables: typing.Optional[VariablesClient] = None
        self._files: typing.Optional[FilesClient] = None
        self._monitor: typing.Optional[MonitorClient] = None
        self._folders: typing.Optional[FoldersClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._knowledge_bases: typing.Optional[KnowledgeBasesClient] = None
        self._mcp: typing.Optional[McpClient] = None
        self._voice: typing.Optional[VoiceClient] = None
        self._mcp_projects: typing.Optional[McpProjectsClient] = None
        self._open_ai_responses_api: typing.Optional[OpenAiResponsesApiClient] = None
        self._health_check: typing.Optional[HealthCheckClient] = None
        self._log: typing.Optional[LogClient] = None

    @property
    def chat(self):
        if self._chat is None:
            from .chat.client import ChatClient

            self._chat = ChatClient(client_wrapper=self._client_wrapper)
        return self._chat

    @property
    def base(self):
        if self._base is None:
            from .base.client import BaseClient

            self._base = BaseClient(client_wrapper=self._client_wrapper)
        return self._base

    @property
    def validate(self):
        if self._validate is None:
            from .validate.client import ValidateClient

            self._validate = ValidateClient(client_wrapper=self._client_wrapper)
        return self._validate

    @property
    def components_store(self):
        if self._components_store is None:
            from .components_store.client import ComponentsStoreClient

            self._components_store = ComponentsStoreClient(client_wrapper=self._client_wrapper)
        return self._components_store

    @property
    def flows(self):
        if self._flows is None:
            from .flows.client import FlowsClient

            self._flows = FlowsClient(client_wrapper=self._client_wrapper)
        return self._flows

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def api_key(self):
        if self._api_key is None:
            from .api_key.client import ApiKeyClient

            self._api_key = ApiKeyClient(client_wrapper=self._client_wrapper)
        return self._api_key

    @property
    def login(self):
        if self._login is None:
            from .login.client import LoginClient

            self._login = LoginClient(client_wrapper=self._client_wrapper)
        return self._login

    @property
    def variables(self):
        if self._variables is None:
            from .variables.client import VariablesClient

            self._variables = VariablesClient(client_wrapper=self._client_wrapper)
        return self._variables

    @property
    def files(self):
        if self._files is None:
            from .files.client import FilesClient

            self._files = FilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def monitor(self):
        if self._monitor is None:
            from .monitor.client import MonitorClient

            self._monitor = MonitorClient(client_wrapper=self._client_wrapper)
        return self._monitor

    @property
    def folders(self):
        if self._folders is None:
            from .folders.client import FoldersClient

            self._folders = FoldersClient(client_wrapper=self._client_wrapper)
        return self._folders

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def knowledge_bases(self):
        if self._knowledge_bases is None:
            from .knowledge_bases.client import KnowledgeBasesClient

            self._knowledge_bases = KnowledgeBasesClient(client_wrapper=self._client_wrapper)
        return self._knowledge_bases

    @property
    def mcp(self):
        if self._mcp is None:
            from .mcp.client import McpClient

            self._mcp = McpClient(client_wrapper=self._client_wrapper)
        return self._mcp

    @property
    def voice(self):
        if self._voice is None:
            from .voice.client import VoiceClient

            self._voice = VoiceClient(client_wrapper=self._client_wrapper)
        return self._voice

    @property
    def mcp_projects(self):
        if self._mcp_projects is None:
            from .mcp_projects.client import McpProjectsClient

            self._mcp_projects = McpProjectsClient(client_wrapper=self._client_wrapper)
        return self._mcp_projects

    @property
    def open_ai_responses_api(self):
        if self._open_ai_responses_api is None:
            from .open_ai_responses_api.client import OpenAiResponsesApiClient

            self._open_ai_responses_api = OpenAiResponsesApiClient(client_wrapper=self._client_wrapper)
        return self._open_ai_responses_api

    @property
    def health_check(self):
        if self._health_check is None:
            from .health_check.client import HealthCheckClient

            self._health_check = HealthCheckClient(client_wrapper=self._client_wrapper)
        return self._health_check

    @property
    def log(self):
        if self._log is None:
            from .log.client import LogClient

            self._log = LogClient(client_wrapper=self._client_wrapper)
        return self._log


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._chat: typing.Optional[AsyncChatClient] = None
        self._base: typing.Optional[AsyncBaseClient] = None
        self._validate: typing.Optional[AsyncValidateClient] = None
        self._components_store: typing.Optional[AsyncComponentsStoreClient] = None
        self._flows: typing.Optional[AsyncFlowsClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._api_key: typing.Optional[AsyncApiKeyClient] = None
        self._login: typing.Optional[AsyncLoginClient] = None
        self._variables: typing.Optional[AsyncVariablesClient] = None
        self._files: typing.Optional[AsyncFilesClient] = None
        self._monitor: typing.Optional[AsyncMonitorClient] = None
        self._folders: typing.Optional[AsyncFoldersClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._knowledge_bases: typing.Optional[AsyncKnowledgeBasesClient] = None
        self._mcp: typing.Optional[AsyncMcpClient] = None
        self._voice: typing.Optional[AsyncVoiceClient] = None
        self._mcp_projects: typing.Optional[AsyncMcpProjectsClient] = None
        self._open_ai_responses_api: typing.Optional[AsyncOpenAiResponsesApiClient] = None
        self._health_check: typing.Optional[AsyncHealthCheckClient] = None
        self._log: typing.Optional[AsyncLogClient] = None

    @property
    def chat(self):
        if self._chat is None:
            from .chat.client import AsyncChatClient

            self._chat = AsyncChatClient(client_wrapper=self._client_wrapper)
        return self._chat

    @property
    def base(self):
        if self._base is None:
            from .base.client import AsyncBaseClient

            self._base = AsyncBaseClient(client_wrapper=self._client_wrapper)
        return self._base

    @property
    def validate(self):
        if self._validate is None:
            from .validate.client import AsyncValidateClient

            self._validate = AsyncValidateClient(client_wrapper=self._client_wrapper)
        return self._validate

    @property
    def components_store(self):
        if self._components_store is None:
            from .components_store.client import AsyncComponentsStoreClient

            self._components_store = AsyncComponentsStoreClient(client_wrapper=self._client_wrapper)
        return self._components_store

    @property
    def flows(self):
        if self._flows is None:
            from .flows.client import AsyncFlowsClient

            self._flows = AsyncFlowsClient(client_wrapper=self._client_wrapper)
        return self._flows

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def api_key(self):
        if self._api_key is None:
            from .api_key.client import AsyncApiKeyClient

            self._api_key = AsyncApiKeyClient(client_wrapper=self._client_wrapper)
        return self._api_key

    @property
    def login(self):
        if self._login is None:
            from .login.client import AsyncLoginClient

            self._login = AsyncLoginClient(client_wrapper=self._client_wrapper)
        return self._login

    @property
    def variables(self):
        if self._variables is None:
            from .variables.client import AsyncVariablesClient

            self._variables = AsyncVariablesClient(client_wrapper=self._client_wrapper)
        return self._variables

    @property
    def files(self):
        if self._files is None:
            from .files.client import AsyncFilesClient

            self._files = AsyncFilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def monitor(self):
        if self._monitor is None:
            from .monitor.client import AsyncMonitorClient

            self._monitor = AsyncMonitorClient(client_wrapper=self._client_wrapper)
        return self._monitor

    @property
    def folders(self):
        if self._folders is None:
            from .folders.client import AsyncFoldersClient

            self._folders = AsyncFoldersClient(client_wrapper=self._client_wrapper)
        return self._folders

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def knowledge_bases(self):
        if self._knowledge_bases is None:
            from .knowledge_bases.client import AsyncKnowledgeBasesClient

            self._knowledge_bases = AsyncKnowledgeBasesClient(client_wrapper=self._client_wrapper)
        return self._knowledge_bases

    @property
    def mcp(self):
        if self._mcp is None:
            from .mcp.client import AsyncMcpClient

            self._mcp = AsyncMcpClient(client_wrapper=self._client_wrapper)
        return self._mcp

    @property
    def voice(self):
        if self._voice is None:
            from .voice.client import AsyncVoiceClient

            self._voice = AsyncVoiceClient(client_wrapper=self._client_wrapper)
        return self._voice

    @property
    def mcp_projects(self):
        if self._mcp_projects is None:
            from .mcp_projects.client import AsyncMcpProjectsClient

            self._mcp_projects = AsyncMcpProjectsClient(client_wrapper=self._client_wrapper)
        return self._mcp_projects

    @property
    def open_ai_responses_api(self):
        if self._open_ai_responses_api is None:
            from .open_ai_responses_api.client import AsyncOpenAiResponsesApiClient

            self._open_ai_responses_api = AsyncOpenAiResponsesApiClient(client_wrapper=self._client_wrapper)
        return self._open_ai_responses_api

    @property
    def health_check(self):
        if self._health_check is None:
            from .health_check.client import AsyncHealthCheckClient

            self._health_check = AsyncHealthCheckClient(client_wrapper=self._client_wrapper)
        return self._health_check

    @property
    def log(self):
        if self._log is None:
            from .log.client import AsyncLogClient

            self._log = AsyncLogClient(client_wrapper=self._client_wrapper)
        return self._log
