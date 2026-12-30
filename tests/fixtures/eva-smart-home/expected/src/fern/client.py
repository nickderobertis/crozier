

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .devices.client import AsyncDevicesClient, DevicesClient
    from .features.client import AsyncFeaturesClient, FeaturesClient
    from .gateway.client import AsyncGatewayClient, GatewayClient
    from .homes.client import AsyncHomesClient, HomesClient
    from .moods.client import AsyncMoodsClient, MoodsClient
    from .notifications.client import AsyncNotificationsClient, NotificationsClient
    from .rooms_and_groups.client import AsyncRoomsAndGroupsClient, RoomsAndGroupsClient
    from .rules.client import AsyncRulesClient, RulesClient
    from .support.client import AsyncSupportClient, SupportClient
    from .users.client import AsyncUsersClient, UsersClient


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



    username : typing.Union[str, typing.Callable[[], str]]
    password : typing.Union[str, typing.Callable[[], str]]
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
        username="YOUR_USERNAME",
        password="YOUR_PASSWORD",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        username: typing.Union[str, typing.Callable[[], str]],
        password: typing.Union[str, typing.Callable[[], str]],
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
            username=username,
            password=password,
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
        self._users: typing.Optional[UsersClient] = None
        self._homes: typing.Optional[HomesClient] = None
        self._rooms_and_groups: typing.Optional[RoomsAndGroupsClient] = None
        self._devices: typing.Optional[DevicesClient] = None
        self._moods: typing.Optional[MoodsClient] = None
        self._rules: typing.Optional[RulesClient] = None
        self._gateway: typing.Optional[GatewayClient] = None
        self._features: typing.Optional[FeaturesClient] = None
        self._notifications: typing.Optional[NotificationsClient] = None
        self._support: typing.Optional[SupportClient] = None

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def homes(self):
        if self._homes is None:
            from .homes.client import HomesClient

            self._homes = HomesClient(client_wrapper=self._client_wrapper)
        return self._homes

    @property
    def rooms_and_groups(self):
        if self._rooms_and_groups is None:
            from .rooms_and_groups.client import RoomsAndGroupsClient

            self._rooms_and_groups = RoomsAndGroupsClient(client_wrapper=self._client_wrapper)
        return self._rooms_and_groups

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import DevicesClient

            self._devices = DevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def moods(self):
        if self._moods is None:
            from .moods.client import MoodsClient

            self._moods = MoodsClient(client_wrapper=self._client_wrapper)
        return self._moods

    @property
    def rules(self):
        if self._rules is None:
            from .rules.client import RulesClient

            self._rules = RulesClient(client_wrapper=self._client_wrapper)
        return self._rules

    @property
    def gateway(self):
        if self._gateway is None:
            from .gateway.client import GatewayClient

            self._gateway = GatewayClient(client_wrapper=self._client_wrapper)
        return self._gateway

    @property
    def features(self):
        if self._features is None:
            from .features.client import FeaturesClient

            self._features = FeaturesClient(client_wrapper=self._client_wrapper)
        return self._features

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import NotificationsClient

            self._notifications = NotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def support(self):
        if self._support is None:
            from .support.client import SupportClient

            self._support = SupportClient(client_wrapper=self._client_wrapper)
        return self._support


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



    username : typing.Union[str, typing.Callable[[], str]]
    password : typing.Union[str, typing.Callable[[], str]]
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
        username="YOUR_USERNAME",
        password="YOUR_PASSWORD",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        username: typing.Union[str, typing.Callable[[], str]],
        password: typing.Union[str, typing.Callable[[], str]],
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
            username=username,
            password=password,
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
        self._users: typing.Optional[AsyncUsersClient] = None
        self._homes: typing.Optional[AsyncHomesClient] = None
        self._rooms_and_groups: typing.Optional[AsyncRoomsAndGroupsClient] = None
        self._devices: typing.Optional[AsyncDevicesClient] = None
        self._moods: typing.Optional[AsyncMoodsClient] = None
        self._rules: typing.Optional[AsyncRulesClient] = None
        self._gateway: typing.Optional[AsyncGatewayClient] = None
        self._features: typing.Optional[AsyncFeaturesClient] = None
        self._notifications: typing.Optional[AsyncNotificationsClient] = None
        self._support: typing.Optional[AsyncSupportClient] = None

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def homes(self):
        if self._homes is None:
            from .homes.client import AsyncHomesClient

            self._homes = AsyncHomesClient(client_wrapper=self._client_wrapper)
        return self._homes

    @property
    def rooms_and_groups(self):
        if self._rooms_and_groups is None:
            from .rooms_and_groups.client import AsyncRoomsAndGroupsClient

            self._rooms_and_groups = AsyncRoomsAndGroupsClient(client_wrapper=self._client_wrapper)
        return self._rooms_and_groups

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import AsyncDevicesClient

            self._devices = AsyncDevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def moods(self):
        if self._moods is None:
            from .moods.client import AsyncMoodsClient

            self._moods = AsyncMoodsClient(client_wrapper=self._client_wrapper)
        return self._moods

    @property
    def rules(self):
        if self._rules is None:
            from .rules.client import AsyncRulesClient

            self._rules = AsyncRulesClient(client_wrapper=self._client_wrapper)
        return self._rules

    @property
    def gateway(self):
        if self._gateway is None:
            from .gateway.client import AsyncGatewayClient

            self._gateway = AsyncGatewayClient(client_wrapper=self._client_wrapper)
        return self._gateway

    @property
    def features(self):
        if self._features is None:
            from .features.client import AsyncFeaturesClient

            self._features = AsyncFeaturesClient(client_wrapper=self._client_wrapper)
        return self._features

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import AsyncNotificationsClient

            self._notifications = AsyncNotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def support(self):
        if self._support is None:
            from .support.client import AsyncSupportClient

            self._support = AsyncSupportClient(client_wrapper=self._client_wrapper)
        return self._support


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
