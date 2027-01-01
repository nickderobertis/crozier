

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .assessments.client import AssessmentsClient, AsyncAssessmentsClient
    from .asset_relationships.client import AssetRelationshipsClient, AsyncAssetRelationshipsClient
    from .assets.client import AssetsClient, AsyncAssetsClient
    from .credentials.client import AsyncCredentialsClient, CredentialsClient
    from .external_relationships.client import AsyncExternalRelationshipsClient, ExternalRelationshipsClient
    from .hosts.client import AsyncHostsClient, HostsClient
    from .mobileapps.client import AsyncMobileappsClient, MobileappsClient
    from .webapps.client import AsyncWebappsClient, WebappsClient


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
        self._assets: typing.Optional[AssetsClient] = None
        self._assessments: typing.Optional[AssessmentsClient] = None
        self._webapps: typing.Optional[WebappsClient] = None
        self._mobileapps: typing.Optional[MobileappsClient] = None
        self._hosts: typing.Optional[HostsClient] = None
        self._credentials: typing.Optional[CredentialsClient] = None
        self._asset_relationships: typing.Optional[AssetRelationshipsClient] = None
        self._external_relationships: typing.Optional[ExternalRelationshipsClient] = None

    @property
    def assets(self):
        if self._assets is None:
            from .assets.client import AssetsClient

            self._assets = AssetsClient(client_wrapper=self._client_wrapper)
        return self._assets

    @property
    def assessments(self):
        if self._assessments is None:
            from .assessments.client import AssessmentsClient

            self._assessments = AssessmentsClient(client_wrapper=self._client_wrapper)
        return self._assessments

    @property
    def webapps(self):
        if self._webapps is None:
            from .webapps.client import WebappsClient

            self._webapps = WebappsClient(client_wrapper=self._client_wrapper)
        return self._webapps

    @property
    def mobileapps(self):
        if self._mobileapps is None:
            from .mobileapps.client import MobileappsClient

            self._mobileapps = MobileappsClient(client_wrapper=self._client_wrapper)
        return self._mobileapps

    @property
    def hosts(self):
        if self._hosts is None:
            from .hosts.client import HostsClient

            self._hosts = HostsClient(client_wrapper=self._client_wrapper)
        return self._hosts

    @property
    def credentials(self):
        if self._credentials is None:
            from .credentials.client import CredentialsClient

            self._credentials = CredentialsClient(client_wrapper=self._client_wrapper)
        return self._credentials

    @property
    def asset_relationships(self):
        if self._asset_relationships is None:
            from .asset_relationships.client import AssetRelationshipsClient

            self._asset_relationships = AssetRelationshipsClient(client_wrapper=self._client_wrapper)
        return self._asset_relationships

    @property
    def external_relationships(self):
        if self._external_relationships is None:
            from .external_relationships.client import ExternalRelationshipsClient

            self._external_relationships = ExternalRelationshipsClient(client_wrapper=self._client_wrapper)
        return self._external_relationships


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
        self._assets: typing.Optional[AsyncAssetsClient] = None
        self._assessments: typing.Optional[AsyncAssessmentsClient] = None
        self._webapps: typing.Optional[AsyncWebappsClient] = None
        self._mobileapps: typing.Optional[AsyncMobileappsClient] = None
        self._hosts: typing.Optional[AsyncHostsClient] = None
        self._credentials: typing.Optional[AsyncCredentialsClient] = None
        self._asset_relationships: typing.Optional[AsyncAssetRelationshipsClient] = None
        self._external_relationships: typing.Optional[AsyncExternalRelationshipsClient] = None

    @property
    def assets(self):
        if self._assets is None:
            from .assets.client import AsyncAssetsClient

            self._assets = AsyncAssetsClient(client_wrapper=self._client_wrapper)
        return self._assets

    @property
    def assessments(self):
        if self._assessments is None:
            from .assessments.client import AsyncAssessmentsClient

            self._assessments = AsyncAssessmentsClient(client_wrapper=self._client_wrapper)
        return self._assessments

    @property
    def webapps(self):
        if self._webapps is None:
            from .webapps.client import AsyncWebappsClient

            self._webapps = AsyncWebappsClient(client_wrapper=self._client_wrapper)
        return self._webapps

    @property
    def mobileapps(self):
        if self._mobileapps is None:
            from .mobileapps.client import AsyncMobileappsClient

            self._mobileapps = AsyncMobileappsClient(client_wrapper=self._client_wrapper)
        return self._mobileapps

    @property
    def hosts(self):
        if self._hosts is None:
            from .hosts.client import AsyncHostsClient

            self._hosts = AsyncHostsClient(client_wrapper=self._client_wrapper)
        return self._hosts

    @property
    def credentials(self):
        if self._credentials is None:
            from .credentials.client import AsyncCredentialsClient

            self._credentials = AsyncCredentialsClient(client_wrapper=self._client_wrapper)
        return self._credentials

    @property
    def asset_relationships(self):
        if self._asset_relationships is None:
            from .asset_relationships.client import AsyncAssetRelationshipsClient

            self._asset_relationships = AsyncAssetRelationshipsClient(client_wrapper=self._client_wrapper)
        return self._asset_relationships

    @property
    def external_relationships(self):
        if self._external_relationships is None:
            from .external_relationships.client import AsyncExternalRelationshipsClient

            self._external_relationships = AsyncExternalRelationshipsClient(client_wrapper=self._client_wrapper)
        return self._external_relationships


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
