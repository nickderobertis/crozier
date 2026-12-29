

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .audio.client import AsyncAudioClient, AudioClient
    from .audio_native.client import AsyncAudioNativeClient, AudioNativeClient
    from .auth.client import AsyncAuthClient, AuthClient
    from .cast.client import AsyncCastClient, CastClient
    from .download.client import AsyncDownloadClient, DownloadClient
    from .folders.client import AsyncFoldersClient, FoldersClient
    from .fs.client import AsyncFsClient, FsClient
    from .health.client import AsyncHealthClient, HealthClient
    from .library.client import AsyncLibraryClient, LibraryClient
    from .media.client import AsyncMediaClient, MediaClient
    from .metrics.client import AsyncMetricsClient, MetricsClient
    from .pair.client import AsyncPairClient, PairClient
    from .plugins.client import AsyncPluginsClient, PluginsClient
    from .profile.client import AsyncProfileClient, ProfileClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .render.client import AsyncRenderClient, RenderClient
    from .scan.client import AsyncScanClient, ScanClient
    from .subsonic.client import AsyncSubsonicClient, SubsonicClient
    from .sync.client import AsyncSyncClient, SyncClient
    from .video.client import AsyncVideoClient, VideoClient
    from .voice.client import AsyncVoiceClient, VoiceClient
    from .watch_party.client import AsyncWatchPartyClient, WatchPartyClient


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



    host : typing.Optional[str]
        Server URL variable for 'host'. Defaults to 'localhost'.

    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '17899'.

    api_key : str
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
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        host: typing.Optional[str] = None,
        port: typing.Optional[str] = None,
        api_key: str,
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
        if host is not None or port is not None:
            _host = host if host is not None else "localhost"
            _port = port if port is not None else "17899"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://{host}:{port}",
            }
            _url_template = _environment_url_templates.get(environment, "http://{host}:{port}")
            if base_url is None:
                base_url = _url_template.format(host=_host, port=_port)
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            api_key=api_key,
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
        self._auth: typing.Optional[AuthClient] = None
        self._health: typing.Optional[HealthClient] = None
        self._metrics: typing.Optional[MetricsClient] = None
        self._audio: typing.Optional[AudioClient] = None
        self._pair: typing.Optional[PairClient] = None
        self._download: typing.Optional[DownloadClient] = None
        self._fs: typing.Optional[FsClient] = None
        self._folders: typing.Optional[FoldersClient] = None
        self._voice: typing.Optional[VoiceClient] = None
        self._scan: typing.Optional[ScanClient] = None
        self._audio_native: typing.Optional[AudioNativeClient] = None
        self._library: typing.Optional[LibraryClient] = None
        self._video: typing.Optional[VideoClient] = None
        self._watch_party: typing.Optional[WatchPartyClient] = None
        self._render: typing.Optional[RenderClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._plugins: typing.Optional[PluginsClient] = None
        self._cast: typing.Optional[CastClient] = None
        self._profile: typing.Optional[ProfileClient] = None
        self._sync: typing.Optional[SyncClient] = None
        self._subsonic: typing.Optional[SubsonicClient] = None
        self._media: typing.Optional[MediaClient] = None

    @property
    def auth(self):
        if self._auth is None:
            from .auth.client import AuthClient

            self._auth = AuthClient(client_wrapper=self._client_wrapper)
        return self._auth

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import MetricsClient

            self._metrics = MetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def audio(self):
        if self._audio is None:
            from .audio.client import AudioClient

            self._audio = AudioClient(client_wrapper=self._client_wrapper)
        return self._audio

    @property
    def pair(self):
        if self._pair is None:
            from .pair.client import PairClient

            self._pair = PairClient(client_wrapper=self._client_wrapper)
        return self._pair

    @property
    def download(self):
        if self._download is None:
            from .download.client import DownloadClient

            self._download = DownloadClient(client_wrapper=self._client_wrapper)
        return self._download

    @property
    def fs(self):
        if self._fs is None:
            from .fs.client import FsClient

            self._fs = FsClient(client_wrapper=self._client_wrapper)
        return self._fs

    @property
    def folders(self):
        if self._folders is None:
            from .folders.client import FoldersClient

            self._folders = FoldersClient(client_wrapper=self._client_wrapper)
        return self._folders

    @property
    def voice(self):
        if self._voice is None:
            from .voice.client import VoiceClient

            self._voice = VoiceClient(client_wrapper=self._client_wrapper)
        return self._voice

    @property
    def scan(self):
        if self._scan is None:
            from .scan.client import ScanClient

            self._scan = ScanClient(client_wrapper=self._client_wrapper)
        return self._scan

    @property
    def audio_native(self):
        if self._audio_native is None:
            from .audio_native.client import AudioNativeClient

            self._audio_native = AudioNativeClient(client_wrapper=self._client_wrapper)
        return self._audio_native

    @property
    def library(self):
        if self._library is None:
            from .library.client import LibraryClient

            self._library = LibraryClient(client_wrapper=self._client_wrapper)
        return self._library

    @property
    def video(self):
        if self._video is None:
            from .video.client import VideoClient

            self._video = VideoClient(client_wrapper=self._client_wrapper)
        return self._video

    @property
    def watch_party(self):
        if self._watch_party is None:
            from .watch_party.client import WatchPartyClient

            self._watch_party = WatchPartyClient(client_wrapper=self._client_wrapper)
        return self._watch_party

    @property
    def render(self):
        if self._render is None:
            from .render.client import RenderClient

            self._render = RenderClient(client_wrapper=self._client_wrapper)
        return self._render

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def plugins(self):
        if self._plugins is None:
            from .plugins.client import PluginsClient

            self._plugins = PluginsClient(client_wrapper=self._client_wrapper)
        return self._plugins

    @property
    def cast(self):
        if self._cast is None:
            from .cast.client import CastClient

            self._cast = CastClient(client_wrapper=self._client_wrapper)
        return self._cast

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import ProfileClient

            self._profile = ProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def sync(self):
        if self._sync is None:
            from .sync.client import SyncClient

            self._sync = SyncClient(client_wrapper=self._client_wrapper)
        return self._sync

    @property
    def subsonic(self):
        if self._subsonic is None:
            from .subsonic.client import SubsonicClient

            self._subsonic = SubsonicClient(client_wrapper=self._client_wrapper)
        return self._subsonic

    @property
    def media(self):
        if self._media is None:
            from .media.client import MediaClient

            self._media = MediaClient(client_wrapper=self._client_wrapper)
        return self._media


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



    host : typing.Optional[str]
        Server URL variable for 'host'. Defaults to 'localhost'.

    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '17899'.

    api_key : str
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
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        host: typing.Optional[str] = None,
        port: typing.Optional[str] = None,
        api_key: str,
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
        if host is not None or port is not None:
            _host = host if host is not None else "localhost"
            _port = port if port is not None else "17899"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://{host}:{port}",
            }
            _url_template = _environment_url_templates.get(environment, "http://{host}:{port}")
            if base_url is None:
                base_url = _url_template.format(host=_host, port=_port)
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            api_key=api_key,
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
        self._auth: typing.Optional[AsyncAuthClient] = None
        self._health: typing.Optional[AsyncHealthClient] = None
        self._metrics: typing.Optional[AsyncMetricsClient] = None
        self._audio: typing.Optional[AsyncAudioClient] = None
        self._pair: typing.Optional[AsyncPairClient] = None
        self._download: typing.Optional[AsyncDownloadClient] = None
        self._fs: typing.Optional[AsyncFsClient] = None
        self._folders: typing.Optional[AsyncFoldersClient] = None
        self._voice: typing.Optional[AsyncVoiceClient] = None
        self._scan: typing.Optional[AsyncScanClient] = None
        self._audio_native: typing.Optional[AsyncAudioNativeClient] = None
        self._library: typing.Optional[AsyncLibraryClient] = None
        self._video: typing.Optional[AsyncVideoClient] = None
        self._watch_party: typing.Optional[AsyncWatchPartyClient] = None
        self._render: typing.Optional[AsyncRenderClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._plugins: typing.Optional[AsyncPluginsClient] = None
        self._cast: typing.Optional[AsyncCastClient] = None
        self._profile: typing.Optional[AsyncProfileClient] = None
        self._sync: typing.Optional[AsyncSyncClient] = None
        self._subsonic: typing.Optional[AsyncSubsonicClient] = None
        self._media: typing.Optional[AsyncMediaClient] = None

    @property
    def auth(self):
        if self._auth is None:
            from .auth.client import AsyncAuthClient

            self._auth = AsyncAuthClient(client_wrapper=self._client_wrapper)
        return self._auth

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import AsyncMetricsClient

            self._metrics = AsyncMetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def audio(self):
        if self._audio is None:
            from .audio.client import AsyncAudioClient

            self._audio = AsyncAudioClient(client_wrapper=self._client_wrapper)
        return self._audio

    @property
    def pair(self):
        if self._pair is None:
            from .pair.client import AsyncPairClient

            self._pair = AsyncPairClient(client_wrapper=self._client_wrapper)
        return self._pair

    @property
    def download(self):
        if self._download is None:
            from .download.client import AsyncDownloadClient

            self._download = AsyncDownloadClient(client_wrapper=self._client_wrapper)
        return self._download

    @property
    def fs(self):
        if self._fs is None:
            from .fs.client import AsyncFsClient

            self._fs = AsyncFsClient(client_wrapper=self._client_wrapper)
        return self._fs

    @property
    def folders(self):
        if self._folders is None:
            from .folders.client import AsyncFoldersClient

            self._folders = AsyncFoldersClient(client_wrapper=self._client_wrapper)
        return self._folders

    @property
    def voice(self):
        if self._voice is None:
            from .voice.client import AsyncVoiceClient

            self._voice = AsyncVoiceClient(client_wrapper=self._client_wrapper)
        return self._voice

    @property
    def scan(self):
        if self._scan is None:
            from .scan.client import AsyncScanClient

            self._scan = AsyncScanClient(client_wrapper=self._client_wrapper)
        return self._scan

    @property
    def audio_native(self):
        if self._audio_native is None:
            from .audio_native.client import AsyncAudioNativeClient

            self._audio_native = AsyncAudioNativeClient(client_wrapper=self._client_wrapper)
        return self._audio_native

    @property
    def library(self):
        if self._library is None:
            from .library.client import AsyncLibraryClient

            self._library = AsyncLibraryClient(client_wrapper=self._client_wrapper)
        return self._library

    @property
    def video(self):
        if self._video is None:
            from .video.client import AsyncVideoClient

            self._video = AsyncVideoClient(client_wrapper=self._client_wrapper)
        return self._video

    @property
    def watch_party(self):
        if self._watch_party is None:
            from .watch_party.client import AsyncWatchPartyClient

            self._watch_party = AsyncWatchPartyClient(client_wrapper=self._client_wrapper)
        return self._watch_party

    @property
    def render(self):
        if self._render is None:
            from .render.client import AsyncRenderClient

            self._render = AsyncRenderClient(client_wrapper=self._client_wrapper)
        return self._render

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def plugins(self):
        if self._plugins is None:
            from .plugins.client import AsyncPluginsClient

            self._plugins = AsyncPluginsClient(client_wrapper=self._client_wrapper)
        return self._plugins

    @property
    def cast(self):
        if self._cast is None:
            from .cast.client import AsyncCastClient

            self._cast = AsyncCastClient(client_wrapper=self._client_wrapper)
        return self._cast

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import AsyncProfileClient

            self._profile = AsyncProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def sync(self):
        if self._sync is None:
            from .sync.client import AsyncSyncClient

            self._sync = AsyncSyncClient(client_wrapper=self._client_wrapper)
        return self._sync

    @property
    def subsonic(self):
        if self._subsonic is None:
            from .subsonic.client import AsyncSubsonicClient

            self._subsonic = AsyncSubsonicClient(client_wrapper=self._client_wrapper)
        return self._subsonic

    @property
    def media(self):
        if self._media is None:
            from .media.client import AsyncMediaClient

            self._media = AsyncMediaClient(client_wrapper=self._client_wrapper)
        return self._media


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
