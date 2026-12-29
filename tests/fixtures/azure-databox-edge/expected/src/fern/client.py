

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .alerts.client import AlertsClient, AsyncAlertsClient
    from .bandwidthschedules.client import AsyncBandwidthschedulesClient, BandwidthschedulesClient
    from .devices.client import AsyncDevicesClient, DevicesClient
    from .jobs.client import AsyncJobsClient, JobsClient
    from .operations.client import AsyncOperationsClient, OperationsClient
    from .operationsstatus.client import AsyncOperationsstatusClient, OperationsstatusClient
    from .orders.client import AsyncOrdersClient, OrdersClient
    from .roles.client import AsyncRolesClient, RolesClient
    from .shares.client import AsyncSharesClient, SharesClient
    from .storageaccountcredentials.client import AsyncStorageaccountcredentialsClient, StorageaccountcredentialsClient
    from .triggers.client import AsyncTriggersClient, TriggersClient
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
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._operations: typing.Optional[OperationsClient] = None
        self._devices: typing.Optional[DevicesClient] = None
        self._alerts: typing.Optional[AlertsClient] = None
        self._bandwidthschedules: typing.Optional[BandwidthschedulesClient] = None
        self._jobs: typing.Optional[JobsClient] = None
        self._operationsstatus: typing.Optional[OperationsstatusClient] = None
        self._orders: typing.Optional[OrdersClient] = None
        self._roles: typing.Optional[RolesClient] = None
        self._shares: typing.Optional[SharesClient] = None
        self._storageaccountcredentials: typing.Optional[StorageaccountcredentialsClient] = None
        self._triggers: typing.Optional[TriggersClient] = None
        self._users: typing.Optional[UsersClient] = None

    @property
    def operations(self):
        if self._operations is None:
            from .operations.client import OperationsClient

            self._operations = OperationsClient(client_wrapper=self._client_wrapper)
        return self._operations

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import DevicesClient

            self._devices = DevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def alerts(self):
        if self._alerts is None:
            from .alerts.client import AlertsClient

            self._alerts = AlertsClient(client_wrapper=self._client_wrapper)
        return self._alerts

    @property
    def bandwidthschedules(self):
        if self._bandwidthschedules is None:
            from .bandwidthschedules.client import BandwidthschedulesClient

            self._bandwidthschedules = BandwidthschedulesClient(client_wrapper=self._client_wrapper)
        return self._bandwidthschedules

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import JobsClient

            self._jobs = JobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def operationsstatus(self):
        if self._operationsstatus is None:
            from .operationsstatus.client import OperationsstatusClient

            self._operationsstatus = OperationsstatusClient(client_wrapper=self._client_wrapper)
        return self._operationsstatus

    @property
    def orders(self):
        if self._orders is None:
            from .orders.client import OrdersClient

            self._orders = OrdersClient(client_wrapper=self._client_wrapper)
        return self._orders

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import RolesClient

            self._roles = RolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import SharesClient

            self._shares = SharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def storageaccountcredentials(self):
        if self._storageaccountcredentials is None:
            from .storageaccountcredentials.client import StorageaccountcredentialsClient

            self._storageaccountcredentials = StorageaccountcredentialsClient(client_wrapper=self._client_wrapper)
        return self._storageaccountcredentials

    @property
    def triggers(self):
        if self._triggers is None:
            from .triggers.client import TriggersClient

            self._triggers = TriggersClient(client_wrapper=self._client_wrapper)
        return self._triggers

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
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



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
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._operations: typing.Optional[AsyncOperationsClient] = None
        self._devices: typing.Optional[AsyncDevicesClient] = None
        self._alerts: typing.Optional[AsyncAlertsClient] = None
        self._bandwidthschedules: typing.Optional[AsyncBandwidthschedulesClient] = None
        self._jobs: typing.Optional[AsyncJobsClient] = None
        self._operationsstatus: typing.Optional[AsyncOperationsstatusClient] = None
        self._orders: typing.Optional[AsyncOrdersClient] = None
        self._roles: typing.Optional[AsyncRolesClient] = None
        self._shares: typing.Optional[AsyncSharesClient] = None
        self._storageaccountcredentials: typing.Optional[AsyncStorageaccountcredentialsClient] = None
        self._triggers: typing.Optional[AsyncTriggersClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None

    @property
    def operations(self):
        if self._operations is None:
            from .operations.client import AsyncOperationsClient

            self._operations = AsyncOperationsClient(client_wrapper=self._client_wrapper)
        return self._operations

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import AsyncDevicesClient

            self._devices = AsyncDevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def alerts(self):
        if self._alerts is None:
            from .alerts.client import AsyncAlertsClient

            self._alerts = AsyncAlertsClient(client_wrapper=self._client_wrapper)
        return self._alerts

    @property
    def bandwidthschedules(self):
        if self._bandwidthschedules is None:
            from .bandwidthschedules.client import AsyncBandwidthschedulesClient

            self._bandwidthschedules = AsyncBandwidthschedulesClient(client_wrapper=self._client_wrapper)
        return self._bandwidthschedules

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import AsyncJobsClient

            self._jobs = AsyncJobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def operationsstatus(self):
        if self._operationsstatus is None:
            from .operationsstatus.client import AsyncOperationsstatusClient

            self._operationsstatus = AsyncOperationsstatusClient(client_wrapper=self._client_wrapper)
        return self._operationsstatus

    @property
    def orders(self):
        if self._orders is None:
            from .orders.client import AsyncOrdersClient

            self._orders = AsyncOrdersClient(client_wrapper=self._client_wrapper)
        return self._orders

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import AsyncRolesClient

            self._roles = AsyncRolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import AsyncSharesClient

            self._shares = AsyncSharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def storageaccountcredentials(self):
        if self._storageaccountcredentials is None:
            from .storageaccountcredentials.client import AsyncStorageaccountcredentialsClient

            self._storageaccountcredentials = AsyncStorageaccountcredentialsClient(client_wrapper=self._client_wrapper)
        return self._storageaccountcredentials

    @property
    def triggers(self):
        if self._triggers is None:
            from .triggers.client import AsyncTriggersClient

            self._triggers = AsyncTriggersClient(client_wrapper=self._client_wrapper)
        return self._triggers

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
