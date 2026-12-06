

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .audio.client import AsyncAudioClient, AudioClient
    from .control.client import AsyncControlClient, ControlClient
    from .fields.client import AsyncFieldsClient, FieldsClient
    from .meta.client import AsyncMetaClient, MetaClient
    from .snapshot.client import AsyncSnapshotClient, SnapshotClient
    from .streams.client import AsyncStreamsClient, StreamsClient
    from .textures.client import AsyncTexturesClient, TexturesClient
    from .vessels.client import AsyncVesselsClient, VesselsClient
    from .world.client import AsyncWorldClient, WorldClient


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
        self._snapshot: typing.Optional[SnapshotClient] = None
        self._streams: typing.Optional[StreamsClient] = None
        self._meta: typing.Optional[MetaClient] = None
        self._world: typing.Optional[WorldClient] = None
        self._vessels: typing.Optional[VesselsClient] = None
        self._fields: typing.Optional[FieldsClient] = None
        self._control: typing.Optional[ControlClient] = None
        self._audio: typing.Optional[AudioClient] = None
        self._textures: typing.Optional[TexturesClient] = None

    @property
    def snapshot(self):
        if self._snapshot is None:
            from .snapshot.client import SnapshotClient

            self._snapshot = SnapshotClient(client_wrapper=self._client_wrapper)
        return self._snapshot

    @property
    def streams(self):
        if self._streams is None:
            from .streams.client import StreamsClient

            self._streams = StreamsClient(client_wrapper=self._client_wrapper)
        return self._streams

    @property
    def meta(self):
        if self._meta is None:
            from .meta.client import MetaClient

            self._meta = MetaClient(client_wrapper=self._client_wrapper)
        return self._meta

    @property
    def world(self):
        if self._world is None:
            from .world.client import WorldClient

            self._world = WorldClient(client_wrapper=self._client_wrapper)
        return self._world

    @property
    def vessels(self):
        if self._vessels is None:
            from .vessels.client import VesselsClient

            self._vessels = VesselsClient(client_wrapper=self._client_wrapper)
        return self._vessels

    @property
    def fields(self):
        if self._fields is None:
            from .fields.client import FieldsClient

            self._fields = FieldsClient(client_wrapper=self._client_wrapper)
        return self._fields

    @property
    def control(self):
        if self._control is None:
            from .control.client import ControlClient

            self._control = ControlClient(client_wrapper=self._client_wrapper)
        return self._control

    @property
    def audio(self):
        if self._audio is None:
            from .audio.client import AudioClient

            self._audio = AudioClient(client_wrapper=self._client_wrapper)
        return self._audio

    @property
    def textures(self):
        if self._textures is None:
            from .textures.client import TexturesClient

            self._textures = TexturesClient(client_wrapper=self._client_wrapper)
        return self._textures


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
        self._snapshot: typing.Optional[AsyncSnapshotClient] = None
        self._streams: typing.Optional[AsyncStreamsClient] = None
        self._meta: typing.Optional[AsyncMetaClient] = None
        self._world: typing.Optional[AsyncWorldClient] = None
        self._vessels: typing.Optional[AsyncVesselsClient] = None
        self._fields: typing.Optional[AsyncFieldsClient] = None
        self._control: typing.Optional[AsyncControlClient] = None
        self._audio: typing.Optional[AsyncAudioClient] = None
        self._textures: typing.Optional[AsyncTexturesClient] = None

    @property
    def snapshot(self):
        if self._snapshot is None:
            from .snapshot.client import AsyncSnapshotClient

            self._snapshot = AsyncSnapshotClient(client_wrapper=self._client_wrapper)
        return self._snapshot

    @property
    def streams(self):
        if self._streams is None:
            from .streams.client import AsyncStreamsClient

            self._streams = AsyncStreamsClient(client_wrapper=self._client_wrapper)
        return self._streams

    @property
    def meta(self):
        if self._meta is None:
            from .meta.client import AsyncMetaClient

            self._meta = AsyncMetaClient(client_wrapper=self._client_wrapper)
        return self._meta

    @property
    def world(self):
        if self._world is None:
            from .world.client import AsyncWorldClient

            self._world = AsyncWorldClient(client_wrapper=self._client_wrapper)
        return self._world

    @property
    def vessels(self):
        if self._vessels is None:
            from .vessels.client import AsyncVesselsClient

            self._vessels = AsyncVesselsClient(client_wrapper=self._client_wrapper)
        return self._vessels

    @property
    def fields(self):
        if self._fields is None:
            from .fields.client import AsyncFieldsClient

            self._fields = AsyncFieldsClient(client_wrapper=self._client_wrapper)
        return self._fields

    @property
    def control(self):
        if self._control is None:
            from .control.client import AsyncControlClient

            self._control = AsyncControlClient(client_wrapper=self._client_wrapper)
        return self._control

    @property
    def audio(self):
        if self._audio is None:
            from .audio.client import AsyncAudioClient

            self._audio = AsyncAudioClient(client_wrapper=self._client_wrapper)
        return self._audio

    @property
    def textures(self):
        if self._textures is None:
            from .textures.client import AsyncTexturesClient

            self._textures = AsyncTexturesClient(client_wrapper=self._client_wrapper)
        return self._textures


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
