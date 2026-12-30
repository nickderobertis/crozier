

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .administration.client import AdministrationClient, AsyncAdministrationClient
    from .affiliations.client import AffiliationsClient, AsyncAffiliationsClient
    from .alters.client import AltersClient, AsyncAltersClient
    from .bulk.client import AsyncBulkClient, BulkClient
    from .instance_settings.client import AsyncInstanceSettingsClient, InstanceSettingsClient
    from .profile.client import AsyncProfileClient, ProfileClient
    from .relationships.client import AsyncRelationshipsClient, RelationshipsClient
    from .subsystems.client import AsyncSubsystemsClient, SubsystemsClient
    from .system_requests.client import AsyncSystemRequestsClient, SystemRequestsClient
    from .systems.client import AsyncSystemsClient, SystemsClient
    from .uploads.client import AsyncUploadsClient, UploadsClient
    from .users.client import AsyncUsersClient, UsersClient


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
        self._users: typing.Optional[UsersClient] = None
        self._uploads: typing.Optional[UploadsClient] = None
        self._system_requests: typing.Optional[SystemRequestsClient] = None
        self._instance_settings: typing.Optional[InstanceSettingsClient] = None
        self._administration: typing.Optional[AdministrationClient] = None
        self._systems: typing.Optional[SystemsClient] = None
        self._alters: typing.Optional[AltersClient] = None
        self._affiliations: typing.Optional[AffiliationsClient] = None
        self._relationships: typing.Optional[RelationshipsClient] = None
        self._subsystems: typing.Optional[SubsystemsClient] = None
        self._profile: typing.Optional[ProfileClient] = None
        self._bulk: typing.Optional[BulkClient] = None

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def uploads(self):
        if self._uploads is None:
            from .uploads.client import UploadsClient

            self._uploads = UploadsClient(client_wrapper=self._client_wrapper)
        return self._uploads

    @property
    def system_requests(self):
        if self._system_requests is None:
            from .system_requests.client import SystemRequestsClient

            self._system_requests = SystemRequestsClient(client_wrapper=self._client_wrapper)
        return self._system_requests

    @property
    def instance_settings(self):
        if self._instance_settings is None:
            from .instance_settings.client import InstanceSettingsClient

            self._instance_settings = InstanceSettingsClient(client_wrapper=self._client_wrapper)
        return self._instance_settings

    @property
    def administration(self):
        if self._administration is None:
            from .administration.client import AdministrationClient

            self._administration = AdministrationClient(client_wrapper=self._client_wrapper)
        return self._administration

    @property
    def systems(self):
        if self._systems is None:
            from .systems.client import SystemsClient

            self._systems = SystemsClient(client_wrapper=self._client_wrapper)
        return self._systems

    @property
    def alters(self):
        if self._alters is None:
            from .alters.client import AltersClient

            self._alters = AltersClient(client_wrapper=self._client_wrapper)
        return self._alters

    @property
    def affiliations(self):
        if self._affiliations is None:
            from .affiliations.client import AffiliationsClient

            self._affiliations = AffiliationsClient(client_wrapper=self._client_wrapper)
        return self._affiliations

    @property
    def relationships(self):
        if self._relationships is None:
            from .relationships.client import RelationshipsClient

            self._relationships = RelationshipsClient(client_wrapper=self._client_wrapper)
        return self._relationships

    @property
    def subsystems(self):
        if self._subsystems is None:
            from .subsystems.client import SubsystemsClient

            self._subsystems = SubsystemsClient(client_wrapper=self._client_wrapper)
        return self._subsystems

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import ProfileClient

            self._profile = ProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def bulk(self):
        if self._bulk is None:
            from .bulk.client import BulkClient

            self._bulk = BulkClient(client_wrapper=self._client_wrapper)
        return self._bulk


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
        self._users: typing.Optional[AsyncUsersClient] = None
        self._uploads: typing.Optional[AsyncUploadsClient] = None
        self._system_requests: typing.Optional[AsyncSystemRequestsClient] = None
        self._instance_settings: typing.Optional[AsyncInstanceSettingsClient] = None
        self._administration: typing.Optional[AsyncAdministrationClient] = None
        self._systems: typing.Optional[AsyncSystemsClient] = None
        self._alters: typing.Optional[AsyncAltersClient] = None
        self._affiliations: typing.Optional[AsyncAffiliationsClient] = None
        self._relationships: typing.Optional[AsyncRelationshipsClient] = None
        self._subsystems: typing.Optional[AsyncSubsystemsClient] = None
        self._profile: typing.Optional[AsyncProfileClient] = None
        self._bulk: typing.Optional[AsyncBulkClient] = None

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def uploads(self):
        if self._uploads is None:
            from .uploads.client import AsyncUploadsClient

            self._uploads = AsyncUploadsClient(client_wrapper=self._client_wrapper)
        return self._uploads

    @property
    def system_requests(self):
        if self._system_requests is None:
            from .system_requests.client import AsyncSystemRequestsClient

            self._system_requests = AsyncSystemRequestsClient(client_wrapper=self._client_wrapper)
        return self._system_requests

    @property
    def instance_settings(self):
        if self._instance_settings is None:
            from .instance_settings.client import AsyncInstanceSettingsClient

            self._instance_settings = AsyncInstanceSettingsClient(client_wrapper=self._client_wrapper)
        return self._instance_settings

    @property
    def administration(self):
        if self._administration is None:
            from .administration.client import AsyncAdministrationClient

            self._administration = AsyncAdministrationClient(client_wrapper=self._client_wrapper)
        return self._administration

    @property
    def systems(self):
        if self._systems is None:
            from .systems.client import AsyncSystemsClient

            self._systems = AsyncSystemsClient(client_wrapper=self._client_wrapper)
        return self._systems

    @property
    def alters(self):
        if self._alters is None:
            from .alters.client import AsyncAltersClient

            self._alters = AsyncAltersClient(client_wrapper=self._client_wrapper)
        return self._alters

    @property
    def affiliations(self):
        if self._affiliations is None:
            from .affiliations.client import AsyncAffiliationsClient

            self._affiliations = AsyncAffiliationsClient(client_wrapper=self._client_wrapper)
        return self._affiliations

    @property
    def relationships(self):
        if self._relationships is None:
            from .relationships.client import AsyncRelationshipsClient

            self._relationships = AsyncRelationshipsClient(client_wrapper=self._client_wrapper)
        return self._relationships

    @property
    def subsystems(self):
        if self._subsystems is None:
            from .subsystems.client import AsyncSubsystemsClient

            self._subsystems = AsyncSubsystemsClient(client_wrapper=self._client_wrapper)
        return self._subsystems

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import AsyncProfileClient

            self._profile = AsyncProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def bulk(self):
        if self._bulk is None:
            from .bulk.client import AsyncBulkClient

            self._bulk = AsyncBulkClient(client_wrapper=self._client_wrapper)
        return self._bulk


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
