

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ok import Ok
from ..types.time_range import TimeRange
from ..types.video_flags import VideoFlags
from ..types.video_info import VideoInfo
from ..types.video_scan_result import VideoScanResult
from .raw_client import AsyncRawVideoClient, RawVideoClient
from .types.video_audio_tracks_extract_response import VideoAudioTracksExtractResponse
from .types.video_chapters_response import VideoChaptersResponse
from .types.video_credits_detect_response import VideoCreditsDetectResponse
from .types.video_crop_detect_response import VideoCropDetectResponse
from .types.video_intro_detect_request_engine import VideoIntroDetectRequestEngine
from .types.video_intro_fingerprint_response import VideoIntroFingerprintResponse
from .types.video_intro_match_response import VideoIntroMatchResponse
from .types.video_lookup_response import VideoLookupResponse
from .types.video_loudness_response import VideoLoudnessResponse
from .types.video_pre_remux_cancel_response import VideoPreRemuxCancelResponse
from .types.video_pre_remux_enqueue_response import VideoPreRemuxEnqueueResponse
from .types.video_pre_remux_jobs_response import VideoPreRemuxJobsResponse
from .types.video_pre_remux_status_response import VideoPreRemuxStatusResponse
from .types.video_probe_response import VideoProbeResponse
from .types.video_stream_pause_response import VideoStreamPauseResponse
from .types.video_stream_playlist_request_mode import VideoStreamPlaylistRequestMode
from .types.video_stream_playlist_request_q import VideoStreamPlaylistRequestQ
from .types.video_subs_download_request_provider import VideoSubsDownloadRequestProvider
from .types.video_subs_search_request_kind import VideoSubsSearchRequestKind
from .types.video_subs_search_response import VideoSubsSearchResponse


OMIT = typing.cast(typing.Any, ...)


class VideoClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVideoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVideoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVideoClient
        """
        return self._raw_client

    def probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> VideoProbeResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoProbeResponse
            Beacon

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.probe()
        """
        _response = self._raw_client.probe(request_options=request_options)
        return _response.data

    def get_flags(self, *, request_options: typing.Optional[RequestOptions] = None) -> VideoFlags:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoFlags
            Flags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.get_flags()
        """
        _response = self._raw_client.get_flags(request_options=request_options)
        return _response.data

    def set_flags(
        self,
        *,
        pre_remux_auto_on_scan: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoFlags:
        """
        Parameters
        ----------
        pre_remux_auto_on_scan : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoFlags
            Flags after update

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.set_flags()
        """
        _response = self._raw_client.set_flags(
            pre_remux_auto_on_scan=pre_remux_auto_on_scan, request_options=request_options
        )
        return _response.data

    def scan(
        self,
        *,
        roots: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoScanResult:
        """
        When `roots` is omitted or empty the configured scan folders are used.
        Answers from the persisted registry and never runs ffprobe inline.
        Roots with nothing registered yet get a background video scan job
        (`GET /scan/jobs/{id}`) and are listed in `pendingRoots`; call again
        once the job completes.

        Parameters
        ----------
        roots : typing.Optional[typing.Sequence[str]]
            Absolute folder paths.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoScanResult
            Scan result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.scan()
        """
        _response = self._raw_client.scan(roots=roots, request_options=request_options)
        return _response.data

    def file_info(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> VideoInfo:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoInfo
            File info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.file_info(
            file_id="fileId",
        )
        """
        _response = self._raw_client.file_info(file_id, request_options=request_options)
        return _response.data

    def lookup(self, *, path: str, request_options: typing.Optional[RequestOptions] = None) -> VideoLookupResponse:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoLookupResponse
            File id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.lookup(
            path="path",
        )
        """
        _response = self._raw_client.lookup(path=path, request_options=request_options)
        return _response.data

    def direct(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Supports HTTP Range.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Whole file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.direct(
            file_id="fileId",
        )
        """
        with self._raw_client.direct(file_id, t=t, u=u, range=range, request_options=request_options) as r:
            yield from r.data

    def stream_pause(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoStreamPauseResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoStreamPauseResponse
            Sessions destroyed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.stream_pause(
            file_id="fileId",
        )
        """
        _response = self._raw_client.stream_pause(file_id, t=t, u=u, request_options=request_options)
        return _response.data

    def stream_playlist(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        q: typing.Optional[VideoStreamPlaylistRequestQ] = None,
        start: typing.Optional[float] = None,
        caps: typing.Optional[str] = None,
        mode: typing.Optional[VideoStreamPlaylistRequestMode] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Spawns or reuses a transcode session. Segment URIs are rewritten to
        absolute `/video/stream/{fileId}/seg/{sessionKey}/...` URLs carrying
        `?t=` and `?u=`. While encoding, `#EXT-X-PLAYLIST-TYPE:EVENT` is injected.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        q : typing.Optional[VideoStreamPlaylistRequestQ]

        start : typing.Optional[float]
            Start offset in seconds.

        caps : typing.Optional[str]
            Comma-separated client capability list.

        mode : typing.Optional[VideoStreamPlaylistRequestMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.stream_playlist(
            file_id="fileId",
        )
        """
        _response = self._raw_client.stream_playlist(
            file_id, t=t, u=u, q=q, start=start, caps=caps, mode=mode, request_options=request_options
        )
        return _response.data

    def stream_segment(
        self,
        file_id: str,
        session_key: str,
        seg: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        session_key : str

        seg : str
            For example `seg_00001.ts`, `seg_00001.m4s` or `init.mp4`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Segment bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.stream_segment(
            file_id="fileId",
            session_key="sessionKey",
            seg="seg",
        )
        """
        with self._raw_client.stream_segment(file_id, session_key, seg, t=t, u=u, request_options=request_options) as r:
            yield from r.data

    def subtitle_track(
        self,
        file_id: str,
        track: int,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        track : int
            Zero-based subtitle stream index.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            WebVTT

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.subtitle_track(
            file_id="fileId",
            track=1,
        )
        """
        _response = self._raw_client.subtitle_track(file_id, track, t=t, u=u, request_options=request_options)
        return _response.data

    def tmdb_image(
        self,
        size: str,
        rest: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        size : str
            TMDB size token such as `w500` or `original`.

        rest : str
            Remaining TMDB image path (Express 5 splat, may contain slashes).

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Image

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.tmdb_image(
            size="size",
            rest="rest",
        )
        """
        with self._raw_client.tmdb_image(size, rest, t=t, u=u, request_options=request_options) as r:
            yield from r.data

    def discord_init(
        self, *, client_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Ok:
        """
        Parameters
        ----------
        client_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Initialised

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.discord_init()
        """
        _response = self._raw_client.discord_init(client_id=client_id, request_options=request_options)
        return _response.data

    def discord_presence(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Ok:
        """
        The body is forwarded to the RPC client unchanged.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.discord_presence(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.discord_presence(request=request, request_options=request_options)
        return _response.data

    def discord_shutdown(self, *, request_options: typing.Optional[RequestOptions] = None) -> Ok:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Shut down

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.discord_shutdown()
        """
        _response = self._raw_client.discord_shutdown(request_options=request_options)
        return _response.data

    def discord_stream(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[str]:
        """
        Events: `hello` (`{at}`), `state`, `presence`.

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        response = client.video.discord_stream()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.discord_stream(t=t, u=u, request_options=request_options) as r:
            yield from r.data

    def watch_events(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[str]:
        """
        Starts the watcher. Events: `hello` (`{at}`), `change`, `error` (`{message}`).

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        response = client.video.watch_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.watch_events(t=t, u=u, request_options=request_options) as r:
            yield from r.data

    def subs_search(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        year: typing.Optional[int] = None,
        imdb: typing.Optional[str] = None,
        tmdb: typing.Optional[int] = None,
        kind: typing.Optional[VideoSubsSearchRequestKind] = None,
        season: typing.Optional[int] = None,
        episode: typing.Optional[int] = None,
        lang: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoSubsSearchResponse:
        """
        Rate limited to 20 requests per minute.

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        title : typing.Optional[str]

        year : typing.Optional[int]

        imdb : typing.Optional[str]

        tmdb : typing.Optional[int]

        kind : typing.Optional[VideoSubsSearchRequestKind]

        season : typing.Optional[int]

        episode : typing.Optional[int]

        lang : typing.Optional[str]
            Comma-separated language codes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoSubsSearchResponse
            Results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.subs_search()
        """
        _response = self._raw_client.subs_search(
            t=t,
            u=u,
            title=title,
            year=year,
            imdb=imdb,
            tmdb=tmdb,
            kind=kind,
            season=season,
            episode=episode,
            lang=lang,
            request_options=request_options,
        )
        return _response.data

    def subs_download(
        self,
        *,
        provider: VideoSubsDownloadRequestProvider,
        id: str,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Rate limited to 20 requests per minute.

        Parameters
        ----------
        provider : VideoSubsDownloadRequestProvider

        id : str

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            WebVTT

        Examples
        --------
        from fern.video import VideoSubsDownloadRequestProvider

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.subs_download(
            provider=VideoSubsDownloadRequestProvider.OPENSUBTITLES,
            id="id",
        )
        """
        _response = self._raw_client.subs_download(provider=provider, id=id, t=t, u=u, request_options=request_options)
        return _response.data

    def intro_detect(
        self,
        file_id: str,
        *,
        engine: typing.Optional[VideoIntroDetectRequestEngine] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeRange:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        engine : typing.Optional[VideoIntroDetectRequestEngine]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeRange
            Intro range, or an empty object when none was found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.intro_detect(
            file_id="fileId",
        )
        """
        _response = self._raw_client.intro_detect(file_id, engine=engine, request_options=request_options)
        return _response.data

    def chapters(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoChaptersResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoChaptersResponse
            Chapters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.chapters(
            file_id="fileId",
        )
        """
        _response = self._raw_client.chapters(file_id, request_options=request_options)
        return _response.data

    def recap_detect(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TimeRange:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeRange
            Recap range, or an empty object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.recap_detect(
            file_id="fileId",
        )
        """
        _response = self._raw_client.recap_detect(file_id, request_options=request_options)
        return _response.data

    def credits_detect(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoCreditsDetectResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoCreditsDetectResponse
            Credits start, or an empty object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.credits_detect(
            file_id="fileId",
        )
        """
        _response = self._raw_client.credits_detect(file_id, request_options=request_options)
        return _response.data

    def loudness(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoLoudnessResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoLoudnessResponse
            Loudness, or an empty object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.loudness(
            file_id="fileId",
        )
        """
        _response = self._raw_client.loudness(file_id, request_options=request_options)
        return _response.data

    def crop_detect(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoCropDetectResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoCropDetectResponse
            Crop rectangle, or an empty object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.crop_detect(
            file_id="fileId",
        )
        """
        _response = self._raw_client.crop_detect(file_id, request_options=request_options)
        return _response.data

    def thumbs_sprite(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        A 12x12 grid of 160x90 tiles, generated lazily and cached on disk.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Sprite

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.thumbs_sprite(
            file_id="fileId",
        )
        """
        with self._raw_client.thumbs_sprite(file_id, t=t, u=u, request_options=request_options) as r:
            yield from r.data

    def thumbs_vtt(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            WebVTT

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.thumbs_vtt(
            file_id="fileId",
        )
        """
        _response = self._raw_client.thumbs_vtt(file_id, t=t, u=u, request_options=request_options)
        return _response.data

    def audio_tracks_extract(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoAudioTracksExtractResponse:
        """
        Idempotent; produces AAC 192k `.m4a` files.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoAudioTracksExtractResponse
            Produced files

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.audio_tracks_extract(
            file_id="fileId",
        )
        """
        _response = self._raw_client.audio_tracks_extract(file_id, request_options=request_options)
        return _response.data

    def intro_fingerprint(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoIntroFingerprintResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoIntroFingerprintResponse
            Fingerprint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.intro_fingerprint(
            file_id="fileId",
        )
        """
        _response = self._raw_client.intro_fingerprint(file_id, request_options=request_options)
        return _response.data

    def intro_match(
        self, *, reference: str, target: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoIntroMatchResponse:
        """
        Parameters
        ----------
        reference : str

        target : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoIntroMatchResponse
            Match, or null when nothing aligned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.intro_match(
            reference="reference",
            target="target",
        )
        """
        _response = self._raw_client.intro_match(reference=reference, target=target, request_options=request_options)
        return _response.data

    def pre_remux_jobs(self, *, request_options: typing.Optional[RequestOptions] = None) -> VideoPreRemuxJobsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxJobsResponse
            Jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.pre_remux_jobs()
        """
        _response = self._raw_client.pre_remux_jobs(request_options=request_options)
        return _response.data

    def pre_remux_events(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[str]:
        """
        Events: `hello` (`{jobs}`), `change`. Note that this route is registered
        after `GET /video/preremux/{fileId}` and is therefore shadowed by it.

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        response = client.video.pre_remux_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.pre_remux_events(t=t, u=u, request_options=request_options) as r:
            yield from r.data

    def pre_remux_status(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxStatusResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxStatusResponse
            Job or sidecar info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.pre_remux_status(
            file_id="fileId",
        )
        """
        _response = self._raw_client.pre_remux_status(file_id, request_options=request_options)
        return _response.data

    def pre_remux_enqueue(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxEnqueueResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxEnqueueResponse
            Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.pre_remux_enqueue(
            file_id="fileId",
        )
        """
        _response = self._raw_client.pre_remux_enqueue(file_id, request_options=request_options)
        return _response.data

    def pre_remux_cancel(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxCancelResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxCancelResponse
            Cancel result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.video.pre_remux_cancel(
            file_id="fileId",
        )
        """
        _response = self._raw_client.pre_remux_cancel(file_id, request_options=request_options)
        return _response.data


class AsyncVideoClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVideoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVideoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVideoClient
        """
        return self._raw_client

    async def probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> VideoProbeResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoProbeResponse
            Beacon

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.probe(request_options=request_options)
        return _response.data

    async def get_flags(self, *, request_options: typing.Optional[RequestOptions] = None) -> VideoFlags:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoFlags
            Flags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.get_flags()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_flags(request_options=request_options)
        return _response.data

    async def set_flags(
        self,
        *,
        pre_remux_auto_on_scan: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoFlags:
        """
        Parameters
        ----------
        pre_remux_auto_on_scan : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoFlags
            Flags after update

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.set_flags()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_flags(
            pre_remux_auto_on_scan=pre_remux_auto_on_scan, request_options=request_options
        )
        return _response.data

    async def scan(
        self,
        *,
        roots: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoScanResult:
        """
        When `roots` is omitted or empty the configured scan folders are used.
        Answers from the persisted registry and never runs ffprobe inline.
        Roots with nothing registered yet get a background video scan job
        (`GET /scan/jobs/{id}`) and are listed in `pendingRoots`; call again
        once the job completes.

        Parameters
        ----------
        roots : typing.Optional[typing.Sequence[str]]
            Absolute folder paths.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoScanResult
            Scan result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.scan()


        asyncio.run(main())
        """
        _response = await self._raw_client.scan(roots=roots, request_options=request_options)
        return _response.data

    async def file_info(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> VideoInfo:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoInfo
            File info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.file_info(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.file_info(file_id, request_options=request_options)
        return _response.data

    async def lookup(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoLookupResponse:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoLookupResponse
            File id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.lookup(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lookup(path=path, request_options=request_options)
        return _response.data

    async def direct(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Supports HTTP Range.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Whole file

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.direct(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.direct(file_id, t=t, u=u, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def stream_pause(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoStreamPauseResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoStreamPauseResponse
            Sessions destroyed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.stream_pause(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_pause(file_id, t=t, u=u, request_options=request_options)
        return _response.data

    async def stream_playlist(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        q: typing.Optional[VideoStreamPlaylistRequestQ] = None,
        start: typing.Optional[float] = None,
        caps: typing.Optional[str] = None,
        mode: typing.Optional[VideoStreamPlaylistRequestMode] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Spawns or reuses a transcode session. Segment URIs are rewritten to
        absolute `/video/stream/{fileId}/seg/{sessionKey}/...` URLs carrying
        `?t=` and `?u=`. While encoding, `#EXT-X-PLAYLIST-TYPE:EVENT` is injected.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        q : typing.Optional[VideoStreamPlaylistRequestQ]

        start : typing.Optional[float]
            Start offset in seconds.

        caps : typing.Optional[str]
            Comma-separated client capability list.

        mode : typing.Optional[VideoStreamPlaylistRequestMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.stream_playlist(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_playlist(
            file_id, t=t, u=u, q=q, start=start, caps=caps, mode=mode, request_options=request_options
        )
        return _response.data

    async def stream_segment(
        self,
        file_id: str,
        session_key: str,
        seg: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        session_key : str

        seg : str
            For example `seg_00001.ts`, `seg_00001.m4s` or `init.mp4`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Segment bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.stream_segment(
                file_id="fileId",
                session_key="sessionKey",
                seg="seg",
            )


        asyncio.run(main())
        """
        async with self._raw_client.stream_segment(
            file_id, session_key, seg, t=t, u=u, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def subtitle_track(
        self,
        file_id: str,
        track: int,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        track : int
            Zero-based subtitle stream index.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            WebVTT

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.subtitle_track(
                file_id="fileId",
                track=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.subtitle_track(file_id, track, t=t, u=u, request_options=request_options)
        return _response.data

    async def tmdb_image(
        self,
        size: str,
        rest: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        size : str
            TMDB size token such as `w500` or `original`.

        rest : str
            Remaining TMDB image path (Express 5 splat, may contain slashes).

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Image

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.tmdb_image(
                size="size",
                rest="rest",
            )


        asyncio.run(main())
        """
        async with self._raw_client.tmdb_image(size, rest, t=t, u=u, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def discord_init(
        self, *, client_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Ok:
        """
        Parameters
        ----------
        client_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Initialised

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.discord_init()


        asyncio.run(main())
        """
        _response = await self._raw_client.discord_init(client_id=client_id, request_options=request_options)
        return _response.data

    async def discord_presence(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Ok:
        """
        The body is forwarded to the RPC client unchanged.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.discord_presence(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.discord_presence(request=request, request_options=request_options)
        return _response.data

    async def discord_shutdown(self, *, request_options: typing.Optional[RequestOptions] = None) -> Ok:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Shut down

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.discord_shutdown()


        asyncio.run(main())
        """
        _response = await self._raw_client.discord_shutdown(request_options=request_options)
        return _response.data

    async def discord_stream(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[str]:
        """
        Events: `hello` (`{at}`), `state`, `presence`.

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            response = client.video.discord_stream()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.discord_stream(t=t, u=u, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def watch_events(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[str]:
        """
        Starts the watcher. Events: `hello` (`{at}`), `change`, `error` (`{message}`).

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            response = client.video.watch_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.watch_events(t=t, u=u, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def subs_search(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        year: typing.Optional[int] = None,
        imdb: typing.Optional[str] = None,
        tmdb: typing.Optional[int] = None,
        kind: typing.Optional[VideoSubsSearchRequestKind] = None,
        season: typing.Optional[int] = None,
        episode: typing.Optional[int] = None,
        lang: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VideoSubsSearchResponse:
        """
        Rate limited to 20 requests per minute.

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        title : typing.Optional[str]

        year : typing.Optional[int]

        imdb : typing.Optional[str]

        tmdb : typing.Optional[int]

        kind : typing.Optional[VideoSubsSearchRequestKind]

        season : typing.Optional[int]

        episode : typing.Optional[int]

        lang : typing.Optional[str]
            Comma-separated language codes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoSubsSearchResponse
            Results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.subs_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.subs_search(
            t=t,
            u=u,
            title=title,
            year=year,
            imdb=imdb,
            tmdb=tmdb,
            kind=kind,
            season=season,
            episode=episode,
            lang=lang,
            request_options=request_options,
        )
        return _response.data

    async def subs_download(
        self,
        *,
        provider: VideoSubsDownloadRequestProvider,
        id: str,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Rate limited to 20 requests per minute.

        Parameters
        ----------
        provider : VideoSubsDownloadRequestProvider

        id : str

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            WebVTT

        Examples
        --------
        import asyncio

        from fern.video import VideoSubsDownloadRequestProvider

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.subs_download(
                provider=VideoSubsDownloadRequestProvider.OPENSUBTITLES,
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.subs_download(
            provider=provider, id=id, t=t, u=u, request_options=request_options
        )
        return _response.data

    async def intro_detect(
        self,
        file_id: str,
        *,
        engine: typing.Optional[VideoIntroDetectRequestEngine] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeRange:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        engine : typing.Optional[VideoIntroDetectRequestEngine]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeRange
            Intro range, or an empty object when none was found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.intro_detect(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.intro_detect(file_id, engine=engine, request_options=request_options)
        return _response.data

    async def chapters(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoChaptersResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoChaptersResponse
            Chapters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.chapters(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.chapters(file_id, request_options=request_options)
        return _response.data

    async def recap_detect(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TimeRange:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeRange
            Recap range, or an empty object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.recap_detect(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.recap_detect(file_id, request_options=request_options)
        return _response.data

    async def credits_detect(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoCreditsDetectResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoCreditsDetectResponse
            Credits start, or an empty object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.credits_detect(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credits_detect(file_id, request_options=request_options)
        return _response.data

    async def loudness(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoLoudnessResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoLoudnessResponse
            Loudness, or an empty object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.loudness(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.loudness(file_id, request_options=request_options)
        return _response.data

    async def crop_detect(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoCropDetectResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoCropDetectResponse
            Crop rectangle, or an empty object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.crop_detect(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.crop_detect(file_id, request_options=request_options)
        return _response.data

    async def thumbs_sprite(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        A 12x12 grid of 160x90 tiles, generated lazily and cached on disk.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Sprite

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.thumbs_sprite(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.thumbs_sprite(file_id, t=t, u=u, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def thumbs_vtt(
        self,
        file_id: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            WebVTT

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.thumbs_vtt(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.thumbs_vtt(file_id, t=t, u=u, request_options=request_options)
        return _response.data

    async def audio_tracks_extract(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoAudioTracksExtractResponse:
        """
        Idempotent; produces AAC 192k `.m4a` files.

        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoAudioTracksExtractResponse
            Produced files

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.audio_tracks_extract(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.audio_tracks_extract(file_id, request_options=request_options)
        return _response.data

    async def intro_fingerprint(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoIntroFingerprintResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoIntroFingerprintResponse
            Fingerprint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.intro_fingerprint(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.intro_fingerprint(file_id, request_options=request_options)
        return _response.data

    async def intro_match(
        self, *, reference: str, target: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoIntroMatchResponse:
        """
        Parameters
        ----------
        reference : str

        target : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoIntroMatchResponse
            Match, or null when nothing aligned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.intro_match(
                reference="reference",
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.intro_match(
            reference=reference, target=target, request_options=request_options
        )
        return _response.data

    async def pre_remux_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxJobsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxJobsResponse
            Jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.pre_remux_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.pre_remux_jobs(request_options=request_options)
        return _response.data

    async def pre_remux_events(
        self,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[str]:
        """
        Events: `hello` (`{jobs}`), `change`. Note that this route is registered
        after `GET /video/preremux/{fileId}` and is therefore shadowed by it.

        Parameters
        ----------
        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            response = client.video.pre_remux_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.pre_remux_events(t=t, u=u, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def pre_remux_status(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxStatusResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxStatusResponse
            Job or sidecar info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.pre_remux_status(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pre_remux_status(file_id, request_options=request_options)
        return _response.data

    async def pre_remux_enqueue(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxEnqueueResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxEnqueueResponse
            Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.pre_remux_enqueue(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pre_remux_enqueue(file_id, request_options=request_options)
        return _response.data

    async def pre_remux_cancel(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoPreRemuxCancelResponse:
        """
        Parameters
        ----------
        file_id : str
            Opaque id returned by `/video/scan` or `/video/lookup`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoPreRemuxCancelResponse
            Cancel result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.video.pre_remux_cancel(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pre_remux_cancel(file_id, request_options=request_options)
        return _response.data
