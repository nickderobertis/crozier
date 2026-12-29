

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .declarations.client import AsyncDeclarationsClient, DeclarationsClient
    from .delivery_partners.client import AsyncDeliveryPartnersClient, DeliveryPartnersClient
    from .participants.client import AsyncParticipantsClient, ParticipantsClient
    from .partnerships.client import AsyncPartnershipsClient, PartnershipsClient
    from .schools.client import AsyncSchoolsClient, SchoolsClient
    from .statements.client import AsyncStatementsClient, StatementsClient
    from .transfers.client import AsyncTransfersClient, TransfersClient
    from .unfunded_mentors.client import AsyncUnfundedMentorsClient, UnfundedMentorsClient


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
        self._declarations: typing.Optional[DeclarationsClient] = None
        self._delivery_partners: typing.Optional[DeliveryPartnersClient] = None
        self._participants: typing.Optional[ParticipantsClient] = None
        self._partnerships: typing.Optional[PartnershipsClient] = None
        self._schools: typing.Optional[SchoolsClient] = None
        self._statements: typing.Optional[StatementsClient] = None
        self._transfers: typing.Optional[TransfersClient] = None
        self._unfunded_mentors: typing.Optional[UnfundedMentorsClient] = None

    @property
    def declarations(self):
        if self._declarations is None:
            from .declarations.client import DeclarationsClient

            self._declarations = DeclarationsClient(client_wrapper=self._client_wrapper)
        return self._declarations

    @property
    def delivery_partners(self):
        if self._delivery_partners is None:
            from .delivery_partners.client import DeliveryPartnersClient

            self._delivery_partners = DeliveryPartnersClient(client_wrapper=self._client_wrapper)
        return self._delivery_partners

    @property
    def participants(self):
        if self._participants is None:
            from .participants.client import ParticipantsClient

            self._participants = ParticipantsClient(client_wrapper=self._client_wrapper)
        return self._participants

    @property
    def partnerships(self):
        if self._partnerships is None:
            from .partnerships.client import PartnershipsClient

            self._partnerships = PartnershipsClient(client_wrapper=self._client_wrapper)
        return self._partnerships

    @property
    def schools(self):
        if self._schools is None:
            from .schools.client import SchoolsClient

            self._schools = SchoolsClient(client_wrapper=self._client_wrapper)
        return self._schools

    @property
    def statements(self):
        if self._statements is None:
            from .statements.client import StatementsClient

            self._statements = StatementsClient(client_wrapper=self._client_wrapper)
        return self._statements

    @property
    def transfers(self):
        if self._transfers is None:
            from .transfers.client import TransfersClient

            self._transfers = TransfersClient(client_wrapper=self._client_wrapper)
        return self._transfers

    @property
    def unfunded_mentors(self):
        if self._unfunded_mentors is None:
            from .unfunded_mentors.client import UnfundedMentorsClient

            self._unfunded_mentors = UnfundedMentorsClient(client_wrapper=self._client_wrapper)
        return self._unfunded_mentors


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
        self._declarations: typing.Optional[AsyncDeclarationsClient] = None
        self._delivery_partners: typing.Optional[AsyncDeliveryPartnersClient] = None
        self._participants: typing.Optional[AsyncParticipantsClient] = None
        self._partnerships: typing.Optional[AsyncPartnershipsClient] = None
        self._schools: typing.Optional[AsyncSchoolsClient] = None
        self._statements: typing.Optional[AsyncStatementsClient] = None
        self._transfers: typing.Optional[AsyncTransfersClient] = None
        self._unfunded_mentors: typing.Optional[AsyncUnfundedMentorsClient] = None

    @property
    def declarations(self):
        if self._declarations is None:
            from .declarations.client import AsyncDeclarationsClient

            self._declarations = AsyncDeclarationsClient(client_wrapper=self._client_wrapper)
        return self._declarations

    @property
    def delivery_partners(self):
        if self._delivery_partners is None:
            from .delivery_partners.client import AsyncDeliveryPartnersClient

            self._delivery_partners = AsyncDeliveryPartnersClient(client_wrapper=self._client_wrapper)
        return self._delivery_partners

    @property
    def participants(self):
        if self._participants is None:
            from .participants.client import AsyncParticipantsClient

            self._participants = AsyncParticipantsClient(client_wrapper=self._client_wrapper)
        return self._participants

    @property
    def partnerships(self):
        if self._partnerships is None:
            from .partnerships.client import AsyncPartnershipsClient

            self._partnerships = AsyncPartnershipsClient(client_wrapper=self._client_wrapper)
        return self._partnerships

    @property
    def schools(self):
        if self._schools is None:
            from .schools.client import AsyncSchoolsClient

            self._schools = AsyncSchoolsClient(client_wrapper=self._client_wrapper)
        return self._schools

    @property
    def statements(self):
        if self._statements is None:
            from .statements.client import AsyncStatementsClient

            self._statements = AsyncStatementsClient(client_wrapper=self._client_wrapper)
        return self._statements

    @property
    def transfers(self):
        if self._transfers is None:
            from .transfers.client import AsyncTransfersClient

            self._transfers = AsyncTransfersClient(client_wrapper=self._client_wrapper)
        return self._transfers

    @property
    def unfunded_mentors(self):
        if self._unfunded_mentors is None:
            from .unfunded_mentors.client import AsyncUnfundedMentorsClient

            self._unfunded_mentors = AsyncUnfundedMentorsClient(client_wrapper=self._client_wrapper)
        return self._unfunded_mentors
