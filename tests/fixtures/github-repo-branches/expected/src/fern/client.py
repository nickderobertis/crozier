

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .access.client import AccessClient, AsyncAccessClient
    from .add.client import AddClient, AsyncAddClient
    from .administrative.client import AdministrativeClient, AsyncAdministrativeClient
    from .all_.client import AllClient, AsyncAllClient
    from .branches.client import AsyncBranchesClient, BranchesClient
    from .checks.client import AsyncChecksClient, ChecksClient
    from .commits.client import AsyncCommitsClient, CommitsClient
    from .delete.client import AsyncDeleteClient, DeleteClient
    from .get.client import AsyncGetClient, GetClient
    from .protections.client import AsyncProtectionsClient, ProtectionsClient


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



    hostname : typing.Optional[str]
        Server URL variable for 'hostname'. Defaults to 'api.github.com'.

    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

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

    git_hub_api_version : typing.Optional[str]
    accept : typing.Optional[str]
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
        hostname: typing.Optional[str] = None,
        protocol: typing.Optional[str] = None,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
        git_hub_api_version: typing.Optional[str] = None,
        accept: typing.Optional[str] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        if hostname is not None or protocol is not None:
            _hostname = hostname if hostname is not None else "api.github.com"
            _protocol = protocol if protocol is not None else "https"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{hostname}",
            }
            _url_template = _environment_url_templates.get(environment, "{protocol}://{hostname}")
            if base_url is None:
                base_url = _url_template.format(hostname=_hostname, protocol=_protocol)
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
            git_hub_api_version=git_hub_api_version,
            accept=accept,
        )
        self._branches: typing.Optional[BranchesClient] = None
        self._administrative: typing.Optional[AdministrativeClient] = None
        self._get: typing.Optional[GetClient] = None
        self._delete: typing.Optional[DeleteClient] = None
        self._protections: typing.Optional[ProtectionsClient] = None
        self._commits: typing.Optional[CommitsClient] = None
        self._checks: typing.Optional[ChecksClient] = None
        self._all_: typing.Optional[AllClient] = None
        self._add: typing.Optional[AddClient] = None
        self._access: typing.Optional[AccessClient] = None

    @property
    def branches(self):
        if self._branches is None:
            from .branches.client import BranchesClient

            self._branches = BranchesClient(client_wrapper=self._client_wrapper)
        return self._branches

    @property
    def administrative(self):
        if self._administrative is None:
            from .administrative.client import AdministrativeClient

            self._administrative = AdministrativeClient(client_wrapper=self._client_wrapper)
        return self._administrative

    @property
    def get(self):
        if self._get is None:
            from .get.client import GetClient

            self._get = GetClient(client_wrapper=self._client_wrapper)
        return self._get

    @property
    def delete(self):
        if self._delete is None:
            from .delete.client import DeleteClient

            self._delete = DeleteClient(client_wrapper=self._client_wrapper)
        return self._delete

    @property
    def protections(self):
        if self._protections is None:
            from .protections.client import ProtectionsClient

            self._protections = ProtectionsClient(client_wrapper=self._client_wrapper)
        return self._protections

    @property
    def commits(self):
        if self._commits is None:
            from .commits.client import CommitsClient

            self._commits = CommitsClient(client_wrapper=self._client_wrapper)
        return self._commits

    @property
    def checks(self):
        if self._checks is None:
            from .checks.client import ChecksClient

            self._checks = ChecksClient(client_wrapper=self._client_wrapper)
        return self._checks

    @property
    def all_(self):
        if self._all_ is None:
            from .all_.client import AllClient

            self._all_ = AllClient(client_wrapper=self._client_wrapper)
        return self._all_

    @property
    def add(self):
        if self._add is None:
            from .add.client import AddClient

            self._add = AddClient(client_wrapper=self._client_wrapper)
        return self._add

    @property
    def access(self):
        if self._access is None:
            from .access.client import AccessClient

            self._access = AccessClient(client_wrapper=self._client_wrapper)
        return self._access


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



    hostname : typing.Optional[str]
        Server URL variable for 'hostname'. Defaults to 'api.github.com'.

    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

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

    git_hub_api_version : typing.Optional[str]
    accept : typing.Optional[str]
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
        hostname: typing.Optional[str] = None,
        protocol: typing.Optional[str] = None,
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
        git_hub_api_version: typing.Optional[str] = None,
        accept: typing.Optional[str] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        if hostname is not None or protocol is not None:
            _hostname = hostname if hostname is not None else "api.github.com"
            _protocol = protocol if protocol is not None else "https"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{hostname}",
            }
            _url_template = _environment_url_templates.get(environment, "{protocol}://{hostname}")
            if base_url is None:
                base_url = _url_template.format(hostname=_hostname, protocol=_protocol)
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
            git_hub_api_version=git_hub_api_version,
            accept=accept,
        )
        self._branches: typing.Optional[AsyncBranchesClient] = None
        self._administrative: typing.Optional[AsyncAdministrativeClient] = None
        self._get: typing.Optional[AsyncGetClient] = None
        self._delete: typing.Optional[AsyncDeleteClient] = None
        self._protections: typing.Optional[AsyncProtectionsClient] = None
        self._commits: typing.Optional[AsyncCommitsClient] = None
        self._checks: typing.Optional[AsyncChecksClient] = None
        self._all_: typing.Optional[AsyncAllClient] = None
        self._add: typing.Optional[AsyncAddClient] = None
        self._access: typing.Optional[AsyncAccessClient] = None

    @property
    def branches(self):
        if self._branches is None:
            from .branches.client import AsyncBranchesClient

            self._branches = AsyncBranchesClient(client_wrapper=self._client_wrapper)
        return self._branches

    @property
    def administrative(self):
        if self._administrative is None:
            from .administrative.client import AsyncAdministrativeClient

            self._administrative = AsyncAdministrativeClient(client_wrapper=self._client_wrapper)
        return self._administrative

    @property
    def get(self):
        if self._get is None:
            from .get.client import AsyncGetClient

            self._get = AsyncGetClient(client_wrapper=self._client_wrapper)
        return self._get

    @property
    def delete(self):
        if self._delete is None:
            from .delete.client import AsyncDeleteClient

            self._delete = AsyncDeleteClient(client_wrapper=self._client_wrapper)
        return self._delete

    @property
    def protections(self):
        if self._protections is None:
            from .protections.client import AsyncProtectionsClient

            self._protections = AsyncProtectionsClient(client_wrapper=self._client_wrapper)
        return self._protections

    @property
    def commits(self):
        if self._commits is None:
            from .commits.client import AsyncCommitsClient

            self._commits = AsyncCommitsClient(client_wrapper=self._client_wrapper)
        return self._commits

    @property
    def checks(self):
        if self._checks is None:
            from .checks.client import AsyncChecksClient

            self._checks = AsyncChecksClient(client_wrapper=self._client_wrapper)
        return self._checks

    @property
    def all_(self):
        if self._all_ is None:
            from .all_.client import AsyncAllClient

            self._all_ = AsyncAllClient(client_wrapper=self._client_wrapper)
        return self._all_

    @property
    def add(self):
        if self._add is None:
            from .add.client import AsyncAddClient

            self._add = AsyncAddClient(client_wrapper=self._client_wrapper)
        return self._add

    @property
    def access(self):
        if self._access is None:
            from .access.client import AsyncAccessClient

            self._access = AsyncAccessClient(client_wrapper=self._client_wrapper)
        return self._access


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
