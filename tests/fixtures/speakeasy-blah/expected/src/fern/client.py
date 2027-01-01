

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .body_params.client import AsyncBodyParamsClient, BodyParamsClient
    from .echo.client import AsyncEchoClient, EchoClient
    from .error_codes.client import AsyncErrorCodesClient, ErrorCodesClient
    from .form_params.client import AsyncFormParamsClient, FormParamsClient
    from .header.client import AsyncHeaderClient, HeaderClient
    from .query_param.client import AsyncQueryParamClient, QueryParamClient
    from .response_types.client import AsyncResponseTypesClient, ResponseTypesClient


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
        self._response_types: typing.Optional[ResponseTypesClient] = None
        self._form_params: typing.Optional[FormParamsClient] = None
        self._body_params: typing.Optional[BodyParamsClient] = None
        self._error_codes: typing.Optional[ErrorCodesClient] = None
        self._query_param: typing.Optional[QueryParamClient] = None
        self._echo: typing.Optional[EchoClient] = None
        self._header: typing.Optional[HeaderClient] = None

    @property
    def response_types(self):
        if self._response_types is None:
            from .response_types.client import ResponseTypesClient

            self._response_types = ResponseTypesClient(client_wrapper=self._client_wrapper)
        return self._response_types

    @property
    def form_params(self):
        if self._form_params is None:
            from .form_params.client import FormParamsClient

            self._form_params = FormParamsClient(client_wrapper=self._client_wrapper)
        return self._form_params

    @property
    def body_params(self):
        if self._body_params is None:
            from .body_params.client import BodyParamsClient

            self._body_params = BodyParamsClient(client_wrapper=self._client_wrapper)
        return self._body_params

    @property
    def error_codes(self):
        if self._error_codes is None:
            from .error_codes.client import ErrorCodesClient

            self._error_codes = ErrorCodesClient(client_wrapper=self._client_wrapper)
        return self._error_codes

    @property
    def query_param(self):
        if self._query_param is None:
            from .query_param.client import QueryParamClient

            self._query_param = QueryParamClient(client_wrapper=self._client_wrapper)
        return self._query_param

    @property
    def echo(self):
        if self._echo is None:
            from .echo.client import EchoClient

            self._echo = EchoClient(client_wrapper=self._client_wrapper)
        return self._echo

    @property
    def header(self):
        if self._header is None:
            from .header.client import HeaderClient

            self._header = HeaderClient(client_wrapper=self._client_wrapper)
        return self._header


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
        self._response_types: typing.Optional[AsyncResponseTypesClient] = None
        self._form_params: typing.Optional[AsyncFormParamsClient] = None
        self._body_params: typing.Optional[AsyncBodyParamsClient] = None
        self._error_codes: typing.Optional[AsyncErrorCodesClient] = None
        self._query_param: typing.Optional[AsyncQueryParamClient] = None
        self._echo: typing.Optional[AsyncEchoClient] = None
        self._header: typing.Optional[AsyncHeaderClient] = None

    @property
    def response_types(self):
        if self._response_types is None:
            from .response_types.client import AsyncResponseTypesClient

            self._response_types = AsyncResponseTypesClient(client_wrapper=self._client_wrapper)
        return self._response_types

    @property
    def form_params(self):
        if self._form_params is None:
            from .form_params.client import AsyncFormParamsClient

            self._form_params = AsyncFormParamsClient(client_wrapper=self._client_wrapper)
        return self._form_params

    @property
    def body_params(self):
        if self._body_params is None:
            from .body_params.client import AsyncBodyParamsClient

            self._body_params = AsyncBodyParamsClient(client_wrapper=self._client_wrapper)
        return self._body_params

    @property
    def error_codes(self):
        if self._error_codes is None:
            from .error_codes.client import AsyncErrorCodesClient

            self._error_codes = AsyncErrorCodesClient(client_wrapper=self._client_wrapper)
        return self._error_codes

    @property
    def query_param(self):
        if self._query_param is None:
            from .query_param.client import AsyncQueryParamClient

            self._query_param = AsyncQueryParamClient(client_wrapper=self._client_wrapper)
        return self._query_param

    @property
    def echo(self):
        if self._echo is None:
            from .echo.client import AsyncEchoClient

            self._echo = AsyncEchoClient(client_wrapper=self._client_wrapper)
        return self._echo

    @property
    def header(self):
        if self._header is None:
            from .header.client import AsyncHeaderClient

            self._header = AsyncHeaderClient(client_wrapper=self._client_wrapper)
        return self._header


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
