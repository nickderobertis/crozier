

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .credits.client import AsyncCreditsClient, CreditsClient
    from .files.client import AsyncFilesClient, FilesClient
    from .function_job_collections.client import AsyncFunctionJobCollectionsClient, FunctionJobCollectionsClient
    from .function_jobs.client import AsyncFunctionJobsClient, FunctionJobsClient
    from .functions.client import AsyncFunctionsClient, FunctionsClient
    from .licensed_items.client import AsyncLicensedItemsClient, LicensedItemsClient
    from .meta.client import AsyncMetaClient, MetaClient
    from .programs.client import AsyncProgramsClient, ProgramsClient
    from .responses.client import AsyncResponsesClient, ResponsesClient
    from .solvers.client import AsyncSolversClient, SolversClient
    from .studies.client import AsyncStudiesClient, StudiesClient
    from .tasks.client import AsyncTasksClient, TasksClient
    from .users.client import AsyncUsersClient, UsersClient
    from .wallets.client import AsyncWalletsClient, WalletsClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    username : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    password : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        username="YOUR_USERNAME",
        password="YOUR_PASSWORD",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        username: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        password: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
            username=username,
            password=password,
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
        self._meta: typing.Optional[MetaClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._files: typing.Optional[FilesClient] = None
        self._programs: typing.Optional[ProgramsClient] = None
        self._solvers: typing.Optional[SolversClient] = None
        self._studies: typing.Optional[StudiesClient] = None
        self._function_jobs: typing.Optional[FunctionJobsClient] = None
        self._function_job_collections: typing.Optional[FunctionJobCollectionsClient] = None
        self._wallets: typing.Optional[WalletsClient] = None
        self._credits: typing.Optional[CreditsClient] = None
        self._licensed_items: typing.Optional[LicensedItemsClient] = None
        self._functions: typing.Optional[FunctionsClient] = None
        self._responses: typing.Optional[ResponsesClient] = None
        self._tasks: typing.Optional[TasksClient] = None

    @property
    def meta(self):
        if self._meta is None:
            from .meta.client import MetaClient

            self._meta = MetaClient(client_wrapper=self._client_wrapper)
        return self._meta

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def files(self):
        if self._files is None:
            from .files.client import FilesClient

            self._files = FilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def programs(self):
        if self._programs is None:
            from .programs.client import ProgramsClient

            self._programs = ProgramsClient(client_wrapper=self._client_wrapper)
        return self._programs

    @property
    def solvers(self):
        if self._solvers is None:
            from .solvers.client import SolversClient

            self._solvers = SolversClient(client_wrapper=self._client_wrapper)
        return self._solvers

    @property
    def studies(self):
        if self._studies is None:
            from .studies.client import StudiesClient

            self._studies = StudiesClient(client_wrapper=self._client_wrapper)
        return self._studies

    @property
    def function_jobs(self):
        if self._function_jobs is None:
            from .function_jobs.client import FunctionJobsClient

            self._function_jobs = FunctionJobsClient(client_wrapper=self._client_wrapper)
        return self._function_jobs

    @property
    def function_job_collections(self):
        if self._function_job_collections is None:
            from .function_job_collections.client import FunctionJobCollectionsClient

            self._function_job_collections = FunctionJobCollectionsClient(client_wrapper=self._client_wrapper)
        return self._function_job_collections

    @property
    def wallets(self):
        if self._wallets is None:
            from .wallets.client import WalletsClient

            self._wallets = WalletsClient(client_wrapper=self._client_wrapper)
        return self._wallets

    @property
    def credits(self):
        if self._credits is None:
            from .credits.client import CreditsClient

            self._credits = CreditsClient(client_wrapper=self._client_wrapper)
        return self._credits

    @property
    def licensed_items(self):
        if self._licensed_items is None:
            from .licensed_items.client import LicensedItemsClient

            self._licensed_items = LicensedItemsClient(client_wrapper=self._client_wrapper)
        return self._licensed_items

    @property
    def functions(self):
        if self._functions is None:
            from .functions.client import FunctionsClient

            self._functions = FunctionsClient(client_wrapper=self._client_wrapper)
        return self._functions

    @property
    def responses(self):
        if self._responses is None:
            from .responses.client import ResponsesClient

            self._responses = ResponsesClient(client_wrapper=self._client_wrapper)
        return self._responses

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
    base_url : str
        The base url to use for requests from the client.

    username : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    password : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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

    client = AsyncFernApi(
        username="YOUR_USERNAME",
        password="YOUR_PASSWORD",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        username: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        password: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
            base_url=base_url,
            username=username,
            password=password,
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
        self._meta: typing.Optional[AsyncMetaClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._files: typing.Optional[AsyncFilesClient] = None
        self._programs: typing.Optional[AsyncProgramsClient] = None
        self._solvers: typing.Optional[AsyncSolversClient] = None
        self._studies: typing.Optional[AsyncStudiesClient] = None
        self._function_jobs: typing.Optional[AsyncFunctionJobsClient] = None
        self._function_job_collections: typing.Optional[AsyncFunctionJobCollectionsClient] = None
        self._wallets: typing.Optional[AsyncWalletsClient] = None
        self._credits: typing.Optional[AsyncCreditsClient] = None
        self._licensed_items: typing.Optional[AsyncLicensedItemsClient] = None
        self._functions: typing.Optional[AsyncFunctionsClient] = None
        self._responses: typing.Optional[AsyncResponsesClient] = None
        self._tasks: typing.Optional[AsyncTasksClient] = None

    @property
    def meta(self):
        if self._meta is None:
            from .meta.client import AsyncMetaClient

            self._meta = AsyncMetaClient(client_wrapper=self._client_wrapper)
        return self._meta

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def files(self):
        if self._files is None:
            from .files.client import AsyncFilesClient

            self._files = AsyncFilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def programs(self):
        if self._programs is None:
            from .programs.client import AsyncProgramsClient

            self._programs = AsyncProgramsClient(client_wrapper=self._client_wrapper)
        return self._programs

    @property
    def solvers(self):
        if self._solvers is None:
            from .solvers.client import AsyncSolversClient

            self._solvers = AsyncSolversClient(client_wrapper=self._client_wrapper)
        return self._solvers

    @property
    def studies(self):
        if self._studies is None:
            from .studies.client import AsyncStudiesClient

            self._studies = AsyncStudiesClient(client_wrapper=self._client_wrapper)
        return self._studies

    @property
    def function_jobs(self):
        if self._function_jobs is None:
            from .function_jobs.client import AsyncFunctionJobsClient

            self._function_jobs = AsyncFunctionJobsClient(client_wrapper=self._client_wrapper)
        return self._function_jobs

    @property
    def function_job_collections(self):
        if self._function_job_collections is None:
            from .function_job_collections.client import AsyncFunctionJobCollectionsClient

            self._function_job_collections = AsyncFunctionJobCollectionsClient(client_wrapper=self._client_wrapper)
        return self._function_job_collections

    @property
    def wallets(self):
        if self._wallets is None:
            from .wallets.client import AsyncWalletsClient

            self._wallets = AsyncWalletsClient(client_wrapper=self._client_wrapper)
        return self._wallets

    @property
    def credits(self):
        if self._credits is None:
            from .credits.client import AsyncCreditsClient

            self._credits = AsyncCreditsClient(client_wrapper=self._client_wrapper)
        return self._credits

    @property
    def licensed_items(self):
        if self._licensed_items is None:
            from .licensed_items.client import AsyncLicensedItemsClient

            self._licensed_items = AsyncLicensedItemsClient(client_wrapper=self._client_wrapper)
        return self._licensed_items

    @property
    def functions(self):
        if self._functions is None:
            from .functions.client import AsyncFunctionsClient

            self._functions = AsyncFunctionsClient(client_wrapper=self._client_wrapper)
        return self._functions

    @property
    def responses(self):
        if self._responses is None:
            from .responses.client import AsyncResponsesClient

            self._responses = AsyncResponsesClient(client_wrapper=self._client_wrapper)
        return self._responses

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import AsyncTasksClient

            self._tasks = AsyncTasksClient(client_wrapper=self._client_wrapper)
        return self._tasks
