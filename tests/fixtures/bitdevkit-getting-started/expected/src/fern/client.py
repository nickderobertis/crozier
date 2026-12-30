

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .bdk_identityprovider.client import AsyncBdkIdentityproviderClient, BdkIdentityproviderClient
    from .bdk_jobs.client import AsyncBdkJobsClient, BdkJobsClient
    from .bdk_metrics.client import AsyncBdkMetricsClient, BdkMetricsClient
    from .bdk_system.client import AsyncBdkSystemClient, BdkSystemClient
    from .coremodule_customers.client import AsyncCoremoduleCustomersClient, CoremoduleCustomersClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._bdk_jobs: typing.Optional[BdkJobsClient] = None
        self._coremodule_customers: typing.Optional[CoremoduleCustomersClient] = None
        self._bdk_system: typing.Optional[BdkSystemClient] = None
        self._bdk_identityprovider: typing.Optional[BdkIdentityproviderClient] = None
        self._bdk_metrics: typing.Optional[BdkMetricsClient] = None

    @property
    def bdk_jobs(self):
        if self._bdk_jobs is None:
            from .bdk_jobs.client import BdkJobsClient

            self._bdk_jobs = BdkJobsClient(client_wrapper=self._client_wrapper)
        return self._bdk_jobs

    @property
    def coremodule_customers(self):
        if self._coremodule_customers is None:
            from .coremodule_customers.client import CoremoduleCustomersClient

            self._coremodule_customers = CoremoduleCustomersClient(client_wrapper=self._client_wrapper)
        return self._coremodule_customers

    @property
    def bdk_system(self):
        if self._bdk_system is None:
            from .bdk_system.client import BdkSystemClient

            self._bdk_system = BdkSystemClient(client_wrapper=self._client_wrapper)
        return self._bdk_system

    @property
    def bdk_identityprovider(self):
        if self._bdk_identityprovider is None:
            from .bdk_identityprovider.client import BdkIdentityproviderClient

            self._bdk_identityprovider = BdkIdentityproviderClient(client_wrapper=self._client_wrapper)
        return self._bdk_identityprovider

    @property
    def bdk_metrics(self):
        if self._bdk_metrics is None:
            from .bdk_metrics.client import BdkMetricsClient

            self._bdk_metrics = BdkMetricsClient(client_wrapper=self._client_wrapper)
        return self._bdk_metrics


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._bdk_jobs: typing.Optional[AsyncBdkJobsClient] = None
        self._coremodule_customers: typing.Optional[AsyncCoremoduleCustomersClient] = None
        self._bdk_system: typing.Optional[AsyncBdkSystemClient] = None
        self._bdk_identityprovider: typing.Optional[AsyncBdkIdentityproviderClient] = None
        self._bdk_metrics: typing.Optional[AsyncBdkMetricsClient] = None

    @property
    def bdk_jobs(self):
        if self._bdk_jobs is None:
            from .bdk_jobs.client import AsyncBdkJobsClient

            self._bdk_jobs = AsyncBdkJobsClient(client_wrapper=self._client_wrapper)
        return self._bdk_jobs

    @property
    def coremodule_customers(self):
        if self._coremodule_customers is None:
            from .coremodule_customers.client import AsyncCoremoduleCustomersClient

            self._coremodule_customers = AsyncCoremoduleCustomersClient(client_wrapper=self._client_wrapper)
        return self._coremodule_customers

    @property
    def bdk_system(self):
        if self._bdk_system is None:
            from .bdk_system.client import AsyncBdkSystemClient

            self._bdk_system = AsyncBdkSystemClient(client_wrapper=self._client_wrapper)
        return self._bdk_system

    @property
    def bdk_identityprovider(self):
        if self._bdk_identityprovider is None:
            from .bdk_identityprovider.client import AsyncBdkIdentityproviderClient

            self._bdk_identityprovider = AsyncBdkIdentityproviderClient(client_wrapper=self._client_wrapper)
        return self._bdk_identityprovider

    @property
    def bdk_metrics(self):
        if self._bdk_metrics is None:
            from .bdk_metrics.client import AsyncBdkMetricsClient

            self._bdk_metrics = AsyncBdkMetricsClient(client_wrapper=self._client_wrapper)
        return self._bdk_metrics
