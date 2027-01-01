

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .contacts.client import AsyncContactsClient, ContactsClient
    from .device_invites.client import AsyncDeviceInvitesClient, DeviceInvitesClient
    from .device_posture.client import AsyncDevicePostureClient, DevicePostureClient
    from .devices.client import AsyncDevicesClient, DevicesClient
    from .dns.client import AsyncDnsClient, DnsClient
    from .keys.client import AsyncKeysClient, KeysClient
    from .logging.client import AsyncLoggingClient, LoggingClient
    from .o_auth_apps.client import AsyncOAuthAppsClient, OAuthAppsClient
    from .policy_file.client import AsyncPolicyFileClient, PolicyFileClient
    from .services.client import AsyncServicesClient, ServicesClient
    from .tailnet_settings.client import AsyncTailnetSettingsClient, TailnetSettingsClient
    from .user_invites.client import AsyncUserInvitesClient, UserInvitesClient
    from .users.client import AsyncUsersClient, UsersClient
    from .webhooks.client import AsyncWebhooksClient, WebhooksClient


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
        self._devices: typing.Optional[DevicesClient] = None
        self._device_invites: typing.Optional[DeviceInvitesClient] = None
        self._user_invites: typing.Optional[UserInvitesClient] = None
        self._logging: typing.Optional[LoggingClient] = None
        self._dns: typing.Optional[DnsClient] = None
        self._keys: typing.Optional[KeysClient] = None
        self._policy_file: typing.Optional[PolicyFileClient] = None
        self._device_posture: typing.Optional[DevicePostureClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._contacts: typing.Optional[ContactsClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._tailnet_settings: typing.Optional[TailnetSettingsClient] = None
        self._services: typing.Optional[ServicesClient] = None
        self._o_auth_apps: typing.Optional[OAuthAppsClient] = None

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import DevicesClient

            self._devices = DevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def device_invites(self):
        if self._device_invites is None:
            from .device_invites.client import DeviceInvitesClient

            self._device_invites = DeviceInvitesClient(client_wrapper=self._client_wrapper)
        return self._device_invites

    @property
    def user_invites(self):
        if self._user_invites is None:
            from .user_invites.client import UserInvitesClient

            self._user_invites = UserInvitesClient(client_wrapper=self._client_wrapper)
        return self._user_invites

    @property
    def logging(self):
        if self._logging is None:
            from .logging.client import LoggingClient

            self._logging = LoggingClient(client_wrapper=self._client_wrapper)
        return self._logging

    @property
    def dns(self):
        if self._dns is None:
            from .dns.client import DnsClient

            self._dns = DnsClient(client_wrapper=self._client_wrapper)
        return self._dns

    @property
    def keys(self):
        if self._keys is None:
            from .keys.client import KeysClient

            self._keys = KeysClient(client_wrapper=self._client_wrapper)
        return self._keys

    @property
    def policy_file(self):
        if self._policy_file is None:
            from .policy_file.client import PolicyFileClient

            self._policy_file = PolicyFileClient(client_wrapper=self._client_wrapper)
        return self._policy_file

    @property
    def device_posture(self):
        if self._device_posture is None:
            from .device_posture.client import DevicePostureClient

            self._device_posture = DevicePostureClient(client_wrapper=self._client_wrapper)
        return self._device_posture

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def contacts(self):
        if self._contacts is None:
            from .contacts.client import ContactsClient

            self._contacts = ContactsClient(client_wrapper=self._client_wrapper)
        return self._contacts

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def tailnet_settings(self):
        if self._tailnet_settings is None:
            from .tailnet_settings.client import TailnetSettingsClient

            self._tailnet_settings = TailnetSettingsClient(client_wrapper=self._client_wrapper)
        return self._tailnet_settings

    @property
    def services(self):
        if self._services is None:
            from .services.client import ServicesClient

            self._services = ServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def o_auth_apps(self):
        if self._o_auth_apps is None:
            from .o_auth_apps.client import OAuthAppsClient

            self._o_auth_apps = OAuthAppsClient(client_wrapper=self._client_wrapper)
        return self._o_auth_apps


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
        self._devices: typing.Optional[AsyncDevicesClient] = None
        self._device_invites: typing.Optional[AsyncDeviceInvitesClient] = None
        self._user_invites: typing.Optional[AsyncUserInvitesClient] = None
        self._logging: typing.Optional[AsyncLoggingClient] = None
        self._dns: typing.Optional[AsyncDnsClient] = None
        self._keys: typing.Optional[AsyncKeysClient] = None
        self._policy_file: typing.Optional[AsyncPolicyFileClient] = None
        self._device_posture: typing.Optional[AsyncDevicePostureClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._contacts: typing.Optional[AsyncContactsClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._tailnet_settings: typing.Optional[AsyncTailnetSettingsClient] = None
        self._services: typing.Optional[AsyncServicesClient] = None
        self._o_auth_apps: typing.Optional[AsyncOAuthAppsClient] = None

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import AsyncDevicesClient

            self._devices = AsyncDevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def device_invites(self):
        if self._device_invites is None:
            from .device_invites.client import AsyncDeviceInvitesClient

            self._device_invites = AsyncDeviceInvitesClient(client_wrapper=self._client_wrapper)
        return self._device_invites

    @property
    def user_invites(self):
        if self._user_invites is None:
            from .user_invites.client import AsyncUserInvitesClient

            self._user_invites = AsyncUserInvitesClient(client_wrapper=self._client_wrapper)
        return self._user_invites

    @property
    def logging(self):
        if self._logging is None:
            from .logging.client import AsyncLoggingClient

            self._logging = AsyncLoggingClient(client_wrapper=self._client_wrapper)
        return self._logging

    @property
    def dns(self):
        if self._dns is None:
            from .dns.client import AsyncDnsClient

            self._dns = AsyncDnsClient(client_wrapper=self._client_wrapper)
        return self._dns

    @property
    def keys(self):
        if self._keys is None:
            from .keys.client import AsyncKeysClient

            self._keys = AsyncKeysClient(client_wrapper=self._client_wrapper)
        return self._keys

    @property
    def policy_file(self):
        if self._policy_file is None:
            from .policy_file.client import AsyncPolicyFileClient

            self._policy_file = AsyncPolicyFileClient(client_wrapper=self._client_wrapper)
        return self._policy_file

    @property
    def device_posture(self):
        if self._device_posture is None:
            from .device_posture.client import AsyncDevicePostureClient

            self._device_posture = AsyncDevicePostureClient(client_wrapper=self._client_wrapper)
        return self._device_posture

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def contacts(self):
        if self._contacts is None:
            from .contacts.client import AsyncContactsClient

            self._contacts = AsyncContactsClient(client_wrapper=self._client_wrapper)
        return self._contacts

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def tailnet_settings(self):
        if self._tailnet_settings is None:
            from .tailnet_settings.client import AsyncTailnetSettingsClient

            self._tailnet_settings = AsyncTailnetSettingsClient(client_wrapper=self._client_wrapper)
        return self._tailnet_settings

    @property
    def services(self):
        if self._services is None:
            from .services.client import AsyncServicesClient

            self._services = AsyncServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def o_auth_apps(self):
        if self._o_auth_apps is None:
            from .o_auth_apps.client import AsyncOAuthAppsClient

            self._o_auth_apps = AsyncOAuthAppsClient(client_wrapper=self._client_wrapper)
        return self._o_auth_apps


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
