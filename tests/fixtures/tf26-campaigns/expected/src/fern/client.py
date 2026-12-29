

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.export_request_format import ExportRequestFormat
from .types.export_request_source import ExportRequestSource

if typing.TYPE_CHECKING:
    from .auth.client import AsyncAuthClient, AuthClient
    from .automations.client import AsyncAutomationsClient, AutomationsClient
    from .banks.client import AsyncBanksClient, BanksClient
    from .chat.client import AsyncChatClient, ChatClient
    from .compare.client import AsyncCompareClient, CompareClient
    from .compare_tables.client import AsyncCompareTablesClient, CompareTablesClient
    from .components.client import AsyncComponentsClient, ComponentsClient
    from .models.client import AsyncModelsClient, ModelsClient
    from .profile.client import AsyncProfileClient, ProfileClient
    from .search.client import AsyncSearchClient, SearchClient
    from .system.client import AsyncSystemClient, SystemClient
    from .voice.client import AsyncVoiceClient, VoiceClient

OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._auth: typing.Optional[AuthClient] = None
        self._profile: typing.Optional[ProfileClient] = None
        self._automations: typing.Optional[AutomationsClient] = None
        self._banks: typing.Optional[BanksClient] = None
        self._compare: typing.Optional[CompareClient] = None
        self._components: typing.Optional[ComponentsClient] = None
        self._compare_tables: typing.Optional[CompareTablesClient] = None
        self._search: typing.Optional[SearchClient] = None
        self._chat: typing.Optional[ChatClient] = None
        self._models: typing.Optional[ModelsClient] = None
        self._voice: typing.Optional[VoiceClient] = None
        self._system: typing.Optional[SystemClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def export(
        self,
        *,
        format: ExportRequestFormat,
        source: ExportRequestSource,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Turn a table or a report into a file.

        Held in memory and returned whole rather than streamed. These are documents,
        not feeds: the PDF writer has to lay out every page before it knows what page
        two looks like, and a `Content-Length` is what lets the browser show a real
        progress bar instead of an indeterminate spinner.

        Parameters
        ----------
        format : ExportRequestFormat

        source : ExportRequestSource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            The file.

        Examples
        --------
        from fern import ExportRequestFormat, ExportRequestSource_Report, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.export(
            format=ExportRequestFormat.CSV,
            source=ExportRequestSource_Report(
                report_id="report_id",
            ),
        )
        """
        _response = self._raw_client.export(format=format, source=source, request_options=request_options)
        return _response.data

    @property
    def auth(self):
        if self._auth is None:
            from .auth.client import AuthClient

            self._auth = AuthClient(client_wrapper=self._client_wrapper)
        return self._auth

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import ProfileClient

            self._profile = ProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def automations(self):
        if self._automations is None:
            from .automations.client import AutomationsClient

            self._automations = AutomationsClient(client_wrapper=self._client_wrapper)
        return self._automations

    @property
    def banks(self):
        if self._banks is None:
            from .banks.client import BanksClient

            self._banks = BanksClient(client_wrapper=self._client_wrapper)
        return self._banks

    @property
    def compare(self):
        if self._compare is None:
            from .compare.client import CompareClient

            self._compare = CompareClient(client_wrapper=self._client_wrapper)
        return self._compare

    @property
    def components(self):
        if self._components is None:
            from .components.client import ComponentsClient

            self._components = ComponentsClient(client_wrapper=self._client_wrapper)
        return self._components

    @property
    def compare_tables(self):
        if self._compare_tables is None:
            from .compare_tables.client import CompareTablesClient

            self._compare_tables = CompareTablesClient(client_wrapper=self._client_wrapper)
        return self._compare_tables

    @property
    def search(self):
        if self._search is None:
            from .search.client import SearchClient

            self._search = SearchClient(client_wrapper=self._client_wrapper)
        return self._search

    @property
    def chat(self):
        if self._chat is None:
            from .chat.client import ChatClient

            self._chat = ChatClient(client_wrapper=self._client_wrapper)
        return self._chat

    @property
    def models(self):
        if self._models is None:
            from .models.client import ModelsClient

            self._models = ModelsClient(client_wrapper=self._client_wrapper)
        return self._models

    @property
    def voice(self):
        if self._voice is None:
            from .voice.client import VoiceClient

            self._voice = VoiceClient(client_wrapper=self._client_wrapper)
        return self._voice

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system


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

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._auth: typing.Optional[AsyncAuthClient] = None
        self._profile: typing.Optional[AsyncProfileClient] = None
        self._automations: typing.Optional[AsyncAutomationsClient] = None
        self._banks: typing.Optional[AsyncBanksClient] = None
        self._compare: typing.Optional[AsyncCompareClient] = None
        self._components: typing.Optional[AsyncComponentsClient] = None
        self._compare_tables: typing.Optional[AsyncCompareTablesClient] = None
        self._search: typing.Optional[AsyncSearchClient] = None
        self._chat: typing.Optional[AsyncChatClient] = None
        self._models: typing.Optional[AsyncModelsClient] = None
        self._voice: typing.Optional[AsyncVoiceClient] = None
        self._system: typing.Optional[AsyncSystemClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def export(
        self,
        *,
        format: ExportRequestFormat,
        source: ExportRequestSource,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Turn a table or a report into a file.

        Held in memory and returned whole rather than streamed. These are documents,
        not feeds: the PDF writer has to lay out every page before it knows what page
        two looks like, and a `Content-Length` is what lets the browser show a real
        progress bar instead of an indeterminate spinner.

        Parameters
        ----------
        format : ExportRequestFormat

        source : ExportRequestSource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            The file.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ExportRequestFormat, ExportRequestSource_Report

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.export(
                format=ExportRequestFormat.CSV,
                source=ExportRequestSource_Report(
                    report_id="report_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export(format=format, source=source, request_options=request_options)
        return _response.data

    @property
    def auth(self):
        if self._auth is None:
            from .auth.client import AsyncAuthClient

            self._auth = AsyncAuthClient(client_wrapper=self._client_wrapper)
        return self._auth

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import AsyncProfileClient

            self._profile = AsyncProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def automations(self):
        if self._automations is None:
            from .automations.client import AsyncAutomationsClient

            self._automations = AsyncAutomationsClient(client_wrapper=self._client_wrapper)
        return self._automations

    @property
    def banks(self):
        if self._banks is None:
            from .banks.client import AsyncBanksClient

            self._banks = AsyncBanksClient(client_wrapper=self._client_wrapper)
        return self._banks

    @property
    def compare(self):
        if self._compare is None:
            from .compare.client import AsyncCompareClient

            self._compare = AsyncCompareClient(client_wrapper=self._client_wrapper)
        return self._compare

    @property
    def components(self):
        if self._components is None:
            from .components.client import AsyncComponentsClient

            self._components = AsyncComponentsClient(client_wrapper=self._client_wrapper)
        return self._components

    @property
    def compare_tables(self):
        if self._compare_tables is None:
            from .compare_tables.client import AsyncCompareTablesClient

            self._compare_tables = AsyncCompareTablesClient(client_wrapper=self._client_wrapper)
        return self._compare_tables

    @property
    def search(self):
        if self._search is None:
            from .search.client import AsyncSearchClient

            self._search = AsyncSearchClient(client_wrapper=self._client_wrapper)
        return self._search

    @property
    def chat(self):
        if self._chat is None:
            from .chat.client import AsyncChatClient

            self._chat = AsyncChatClient(client_wrapper=self._client_wrapper)
        return self._chat

    @property
    def models(self):
        if self._models is None:
            from .models.client import AsyncModelsClient

            self._models = AsyncModelsClient(client_wrapper=self._client_wrapper)
        return self._models

    @property
    def voice(self):
        if self._voice is None:
            from .voice.client import AsyncVoiceClient

            self._voice = AsyncVoiceClient(client_wrapper=self._client_wrapper)
        return self._voice

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system
