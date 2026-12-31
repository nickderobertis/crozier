

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.get_license_response import GetLicenseResponse
from .types.get_response import GetResponse

if typing.TYPE_CHECKING:
    from .attempt.client import AsyncAttemptClient, AttemptClient
    from .debug.client import AsyncDebugClient, DebugClient
    from .declarative.client import AsyncDeclarativeClient, DeclarativeClient
    from .endpoint.client import AsyncEndpointClient, EndpointClient
    from .event.client import AsyncEventClient, EventClient
    from .plugin.client import AsyncPluginClient, PluginClient
    from .source.client import AsyncSourceClient, SourceClient
    from .workspace.client import AsyncWorkspaceClient, WorkspaceClient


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

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._workspace: typing.Optional[WorkspaceClient] = None
        self._endpoint: typing.Optional[EndpointClient] = None
        self._attempt: typing.Optional[AttemptClient] = None
        self._event: typing.Optional[EventClient] = None
        self._source: typing.Optional[SourceClient] = None
        self._plugin: typing.Optional[PluginClient] = None
        self._declarative: typing.Optional[DeclarativeClient] = None
        self._debug: typing.Optional[DebugClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_webhook_x_information(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_webhook_x_information()
        """
        _response = self._raw_client.get_webhook_x_information(request_options=request_options)
        return _response.data

    def get_current_license_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLicenseResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLicenseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_current_license_information()
        """
        _response = self._raw_client.get_current_license_information(request_options=request_options)
        return _response.data

    @property
    def workspace(self):
        if self._workspace is None:
            from .workspace.client import WorkspaceClient

            self._workspace = WorkspaceClient(client_wrapper=self._client_wrapper)
        return self._workspace

    @property
    def endpoint(self):
        if self._endpoint is None:
            from .endpoint.client import EndpointClient

            self._endpoint = EndpointClient(client_wrapper=self._client_wrapper)
        return self._endpoint

    @property
    def attempt(self):
        if self._attempt is None:
            from .attempt.client import AttemptClient

            self._attempt = AttemptClient(client_wrapper=self._client_wrapper)
        return self._attempt

    @property
    def event(self):
        if self._event is None:
            from .event.client import EventClient

            self._event = EventClient(client_wrapper=self._client_wrapper)
        return self._event

    @property
    def source(self):
        if self._source is None:
            from .source.client import SourceClient

            self._source = SourceClient(client_wrapper=self._client_wrapper)
        return self._source

    @property
    def plugin(self):
        if self._plugin is None:
            from .plugin.client import PluginClient

            self._plugin = PluginClient(client_wrapper=self._client_wrapper)
        return self._plugin

    @property
    def declarative(self):
        if self._declarative is None:
            from .declarative.client import DeclarativeClient

            self._declarative = DeclarativeClient(client_wrapper=self._client_wrapper)
        return self._declarative

    @property
    def debug(self):
        if self._debug is None:
            from .debug.client import DebugClient

            self._debug = DebugClient(client_wrapper=self._client_wrapper)
        return self._debug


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

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._workspace: typing.Optional[AsyncWorkspaceClient] = None
        self._endpoint: typing.Optional[AsyncEndpointClient] = None
        self._attempt: typing.Optional[AsyncAttemptClient] = None
        self._event: typing.Optional[AsyncEventClient] = None
        self._source: typing.Optional[AsyncSourceClient] = None
        self._plugin: typing.Optional[AsyncPluginClient] = None
        self._declarative: typing.Optional[AsyncDeclarativeClient] = None
        self._debug: typing.Optional[AsyncDebugClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_webhook_x_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_webhook_x_information()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook_x_information(request_options=request_options)
        return _response.data

    async def get_current_license_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLicenseResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLicenseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_current_license_information()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_license_information(request_options=request_options)
        return _response.data

    @property
    def workspace(self):
        if self._workspace is None:
            from .workspace.client import AsyncWorkspaceClient

            self._workspace = AsyncWorkspaceClient(client_wrapper=self._client_wrapper)
        return self._workspace

    @property
    def endpoint(self):
        if self._endpoint is None:
            from .endpoint.client import AsyncEndpointClient

            self._endpoint = AsyncEndpointClient(client_wrapper=self._client_wrapper)
        return self._endpoint

    @property
    def attempt(self):
        if self._attempt is None:
            from .attempt.client import AsyncAttemptClient

            self._attempt = AsyncAttemptClient(client_wrapper=self._client_wrapper)
        return self._attempt

    @property
    def event(self):
        if self._event is None:
            from .event.client import AsyncEventClient

            self._event = AsyncEventClient(client_wrapper=self._client_wrapper)
        return self._event

    @property
    def source(self):
        if self._source is None:
            from .source.client import AsyncSourceClient

            self._source = AsyncSourceClient(client_wrapper=self._client_wrapper)
        return self._source

    @property
    def plugin(self):
        if self._plugin is None:
            from .plugin.client import AsyncPluginClient

            self._plugin = AsyncPluginClient(client_wrapper=self._client_wrapper)
        return self._plugin

    @property
    def declarative(self):
        if self._declarative is None:
            from .declarative.client import AsyncDeclarativeClient

            self._declarative = AsyncDeclarativeClient(client_wrapper=self._client_wrapper)
        return self._declarative

    @property
    def debug(self):
        if self._debug is None:
            from .debug.client import AsyncDebugClient

            self._debug = AsyncDebugClient(client_wrapper=self._client_wrapper)
        return self._debug


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
