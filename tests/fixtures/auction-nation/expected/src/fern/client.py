

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .accesscontrol.client import AccesscontrolClient, AsyncAccesscontrolClient
    from .auctions.client import AsyncAuctionsClient, AuctionsClient
    from .bid.client import AsyncBidClient, BidClient
    from .listings.client import AsyncListingsClient, ListingsClient
    from .roles.client import AsyncRolesClient, RolesClient
    from .todoitems.client import AsyncTodoitemsClient, TodoitemsClient
    from .todolists.client import AsyncTodolistsClient, TodolistsClient
    from .users.client import AsyncUsersClient, UsersClient
    from .weatherforecast.client import AsyncWeatherforecastClient, WeatherforecastClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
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
        self._auctions: typing.Optional[AuctionsClient] = None
        self._bid: typing.Optional[BidClient] = None
        self._listings: typing.Optional[ListingsClient] = None
        self._todoitems: typing.Optional[TodoitemsClient] = None
        self._todolists: typing.Optional[TodolistsClient] = None
        self._weatherforecast: typing.Optional[WeatherforecastClient] = None
        self._accesscontrol: typing.Optional[AccesscontrolClient] = None
        self._roles: typing.Optional[RolesClient] = None
        self._users: typing.Optional[UsersClient] = None

    @property
    def auctions(self):
        if self._auctions is None:
            from .auctions.client import AuctionsClient

            self._auctions = AuctionsClient(client_wrapper=self._client_wrapper)
        return self._auctions

    @property
    def bid(self):
        if self._bid is None:
            from .bid.client import BidClient

            self._bid = BidClient(client_wrapper=self._client_wrapper)
        return self._bid

    @property
    def listings(self):
        if self._listings is None:
            from .listings.client import ListingsClient

            self._listings = ListingsClient(client_wrapper=self._client_wrapper)
        return self._listings

    @property
    def todoitems(self):
        if self._todoitems is None:
            from .todoitems.client import TodoitemsClient

            self._todoitems = TodoitemsClient(client_wrapper=self._client_wrapper)
        return self._todoitems

    @property
    def todolists(self):
        if self._todolists is None:
            from .todolists.client import TodolistsClient

            self._todolists = TodolistsClient(client_wrapper=self._client_wrapper)
        return self._todolists

    @property
    def weatherforecast(self):
        if self._weatherforecast is None:
            from .weatherforecast.client import WeatherforecastClient

            self._weatherforecast = WeatherforecastClient(client_wrapper=self._client_wrapper)
        return self._weatherforecast

    @property
    def accesscontrol(self):
        if self._accesscontrol is None:
            from .accesscontrol.client import AccesscontrolClient

            self._accesscontrol = AccesscontrolClient(client_wrapper=self._client_wrapper)
        return self._accesscontrol

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import RolesClient

            self._roles = RolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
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
        self._auctions: typing.Optional[AsyncAuctionsClient] = None
        self._bid: typing.Optional[AsyncBidClient] = None
        self._listings: typing.Optional[AsyncListingsClient] = None
        self._todoitems: typing.Optional[AsyncTodoitemsClient] = None
        self._todolists: typing.Optional[AsyncTodolistsClient] = None
        self._weatherforecast: typing.Optional[AsyncWeatherforecastClient] = None
        self._accesscontrol: typing.Optional[AsyncAccesscontrolClient] = None
        self._roles: typing.Optional[AsyncRolesClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None

    @property
    def auctions(self):
        if self._auctions is None:
            from .auctions.client import AsyncAuctionsClient

            self._auctions = AsyncAuctionsClient(client_wrapper=self._client_wrapper)
        return self._auctions

    @property
    def bid(self):
        if self._bid is None:
            from .bid.client import AsyncBidClient

            self._bid = AsyncBidClient(client_wrapper=self._client_wrapper)
        return self._bid

    @property
    def listings(self):
        if self._listings is None:
            from .listings.client import AsyncListingsClient

            self._listings = AsyncListingsClient(client_wrapper=self._client_wrapper)
        return self._listings

    @property
    def todoitems(self):
        if self._todoitems is None:
            from .todoitems.client import AsyncTodoitemsClient

            self._todoitems = AsyncTodoitemsClient(client_wrapper=self._client_wrapper)
        return self._todoitems

    @property
    def todolists(self):
        if self._todolists is None:
            from .todolists.client import AsyncTodolistsClient

            self._todolists = AsyncTodolistsClient(client_wrapper=self._client_wrapper)
        return self._todolists

    @property
    def weatherforecast(self):
        if self._weatherforecast is None:
            from .weatherforecast.client import AsyncWeatherforecastClient

            self._weatherforecast = AsyncWeatherforecastClient(client_wrapper=self._client_wrapper)
        return self._weatherforecast

    @property
    def accesscontrol(self):
        if self._accesscontrol is None:
            from .accesscontrol.client import AsyncAccesscontrolClient

            self._accesscontrol = AsyncAccesscontrolClient(client_wrapper=self._client_wrapper)
        return self._accesscontrol

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import AsyncRolesClient

            self._roles = AsyncRolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users
