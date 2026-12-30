

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .events.client import AsyncEventsClient, EventsClient
    from .legs.client import AsyncLegsClient, LegsClient
    from .observability.client import AsyncObservabilityClient, ObservabilityClient
    from .rooms.client import AsyncRoomsClient, RoomsClient
    from .sip_registrations.client import AsyncSipRegistrationsClient, SipRegistrationsClient
    from .sip_trunks.client import AsyncSipTrunksClient, SipTrunksClient
    from .web_rtc.client import AsyncWebRtcClient, WebRtcClient
    from .webrtc.client import AsyncWebrtcClient, WebrtcClient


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
        self._legs: typing.Optional[LegsClient] = None
        self._web_rtc: typing.Optional[WebRtcClient] = None
        self._rooms: typing.Optional[RoomsClient] = None
        self._sip_registrations: typing.Optional[SipRegistrationsClient] = None
        self._sip_trunks: typing.Optional[SipTrunksClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._webrtc: typing.Optional[WebrtcClient] = None
        self._observability: typing.Optional[ObservabilityClient] = None

    @property
    def legs(self):
        if self._legs is None:
            from .legs.client import LegsClient

            self._legs = LegsClient(client_wrapper=self._client_wrapper)
        return self._legs

    @property
    def web_rtc(self):
        if self._web_rtc is None:
            from .web_rtc.client import WebRtcClient

            self._web_rtc = WebRtcClient(client_wrapper=self._client_wrapper)
        return self._web_rtc

    @property
    def rooms(self):
        if self._rooms is None:
            from .rooms.client import RoomsClient

            self._rooms = RoomsClient(client_wrapper=self._client_wrapper)
        return self._rooms

    @property
    def sip_registrations(self):
        if self._sip_registrations is None:
            from .sip_registrations.client import SipRegistrationsClient

            self._sip_registrations = SipRegistrationsClient(client_wrapper=self._client_wrapper)
        return self._sip_registrations

    @property
    def sip_trunks(self):
        if self._sip_trunks is None:
            from .sip_trunks.client import SipTrunksClient

            self._sip_trunks = SipTrunksClient(client_wrapper=self._client_wrapper)
        return self._sip_trunks

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def webrtc(self):
        if self._webrtc is None:
            from .webrtc.client import WebrtcClient

            self._webrtc = WebrtcClient(client_wrapper=self._client_wrapper)
        return self._webrtc

    @property
    def observability(self):
        if self._observability is None:
            from .observability.client import ObservabilityClient

            self._observability = ObservabilityClient(client_wrapper=self._client_wrapper)
        return self._observability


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
        self._legs: typing.Optional[AsyncLegsClient] = None
        self._web_rtc: typing.Optional[AsyncWebRtcClient] = None
        self._rooms: typing.Optional[AsyncRoomsClient] = None
        self._sip_registrations: typing.Optional[AsyncSipRegistrationsClient] = None
        self._sip_trunks: typing.Optional[AsyncSipTrunksClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._webrtc: typing.Optional[AsyncWebrtcClient] = None
        self._observability: typing.Optional[AsyncObservabilityClient] = None

    @property
    def legs(self):
        if self._legs is None:
            from .legs.client import AsyncLegsClient

            self._legs = AsyncLegsClient(client_wrapper=self._client_wrapper)
        return self._legs

    @property
    def web_rtc(self):
        if self._web_rtc is None:
            from .web_rtc.client import AsyncWebRtcClient

            self._web_rtc = AsyncWebRtcClient(client_wrapper=self._client_wrapper)
        return self._web_rtc

    @property
    def rooms(self):
        if self._rooms is None:
            from .rooms.client import AsyncRoomsClient

            self._rooms = AsyncRoomsClient(client_wrapper=self._client_wrapper)
        return self._rooms

    @property
    def sip_registrations(self):
        if self._sip_registrations is None:
            from .sip_registrations.client import AsyncSipRegistrationsClient

            self._sip_registrations = AsyncSipRegistrationsClient(client_wrapper=self._client_wrapper)
        return self._sip_registrations

    @property
    def sip_trunks(self):
        if self._sip_trunks is None:
            from .sip_trunks.client import AsyncSipTrunksClient

            self._sip_trunks = AsyncSipTrunksClient(client_wrapper=self._client_wrapper)
        return self._sip_trunks

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def webrtc(self):
        if self._webrtc is None:
            from .webrtc.client import AsyncWebrtcClient

            self._webrtc = AsyncWebrtcClient(client_wrapper=self._client_wrapper)
        return self._webrtc

    @property
    def observability(self):
        if self._observability is None:
            from .observability.client import AsyncObservabilityClient

            self._observability = AsyncObservabilityClient(client_wrapper=self._client_wrapper)
        return self._observability


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
