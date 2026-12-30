

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .archives.client import ArchivesClient, AsyncArchivesClient
    from .batches.client import AsyncBatchesClient, BatchesClient
    from .beacons.client import AsyncBeaconsClient, BeaconsClient
    from .forms.client import AsyncFormsClient, FormsClient
    from .lamps.client import AsyncLampsClient, LampsClient
    from .limits.client import AsyncLimitsClient, LimitsClient
    from .notices.client import AsyncNoticesClient, NoticesClient
    from .pictures.client import AsyncPicturesClient, PicturesClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._forms: typing.Optional[FormsClient] = None
        self._archives: typing.Optional[ArchivesClient] = None
        self._pictures: typing.Optional[PicturesClient] = None
        self._lamps: typing.Optional[LampsClient] = None
        self._notices: typing.Optional[NoticesClient] = None
        self._limits: typing.Optional[LimitsClient] = None
        self._batches: typing.Optional[BatchesClient] = None
        self._beacons: typing.Optional[BeaconsClient] = None

    @property
    def forms(self):
        if self._forms is None:
            from .forms.client import FormsClient

            self._forms = FormsClient(client_wrapper=self._client_wrapper)
        return self._forms

    @property
    def archives(self):
        if self._archives is None:
            from .archives.client import ArchivesClient

            self._archives = ArchivesClient(client_wrapper=self._client_wrapper)
        return self._archives

    @property
    def pictures(self):
        if self._pictures is None:
            from .pictures.client import PicturesClient

            self._pictures = PicturesClient(client_wrapper=self._client_wrapper)
        return self._pictures

    @property
    def lamps(self):
        if self._lamps is None:
            from .lamps.client import LampsClient

            self._lamps = LampsClient(client_wrapper=self._client_wrapper)
        return self._lamps

    @property
    def notices(self):
        if self._notices is None:
            from .notices.client import NoticesClient

            self._notices = NoticesClient(client_wrapper=self._client_wrapper)
        return self._notices

    @property
    def limits(self):
        if self._limits is None:
            from .limits.client import LimitsClient

            self._limits = LimitsClient(client_wrapper=self._client_wrapper)
        return self._limits

    @property
    def batches(self):
        if self._batches is None:
            from .batches.client import BatchesClient

            self._batches = BatchesClient(client_wrapper=self._client_wrapper)
        return self._batches

    @property
    def beacons(self):
        if self._beacons is None:
            from .beacons.client import BeaconsClient

            self._beacons = BeaconsClient(client_wrapper=self._client_wrapper)
        return self._beacons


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._forms: typing.Optional[AsyncFormsClient] = None
        self._archives: typing.Optional[AsyncArchivesClient] = None
        self._pictures: typing.Optional[AsyncPicturesClient] = None
        self._lamps: typing.Optional[AsyncLampsClient] = None
        self._notices: typing.Optional[AsyncNoticesClient] = None
        self._limits: typing.Optional[AsyncLimitsClient] = None
        self._batches: typing.Optional[AsyncBatchesClient] = None
        self._beacons: typing.Optional[AsyncBeaconsClient] = None

    @property
    def forms(self):
        if self._forms is None:
            from .forms.client import AsyncFormsClient

            self._forms = AsyncFormsClient(client_wrapper=self._client_wrapper)
        return self._forms

    @property
    def archives(self):
        if self._archives is None:
            from .archives.client import AsyncArchivesClient

            self._archives = AsyncArchivesClient(client_wrapper=self._client_wrapper)
        return self._archives

    @property
    def pictures(self):
        if self._pictures is None:
            from .pictures.client import AsyncPicturesClient

            self._pictures = AsyncPicturesClient(client_wrapper=self._client_wrapper)
        return self._pictures

    @property
    def lamps(self):
        if self._lamps is None:
            from .lamps.client import AsyncLampsClient

            self._lamps = AsyncLampsClient(client_wrapper=self._client_wrapper)
        return self._lamps

    @property
    def notices(self):
        if self._notices is None:
            from .notices.client import AsyncNoticesClient

            self._notices = AsyncNoticesClient(client_wrapper=self._client_wrapper)
        return self._notices

    @property
    def limits(self):
        if self._limits is None:
            from .limits.client import AsyncLimitsClient

            self._limits = AsyncLimitsClient(client_wrapper=self._client_wrapper)
        return self._limits

    @property
    def batches(self):
        if self._batches is None:
            from .batches.client import AsyncBatchesClient

            self._batches = AsyncBatchesClient(client_wrapper=self._client_wrapper)
        return self._batches

    @property
    def beacons(self):
        if self._beacons is None:
            from .beacons.client import AsyncBeaconsClient

            self._beacons = AsyncBeaconsClient(client_wrapper=self._client_wrapper)
        return self._beacons
