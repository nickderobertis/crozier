

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .actuator_service.client import ActuatorServiceClient, AsyncActuatorServiceClient
    from .apple_home.client import AppleHomeClient, AsyncAppleHomeClient
    from .develop.client import AsyncDevelopClient, DevelopClient
    from .devices.client import AsyncDevicesClient, DevicesClient
    from .eltako_automation_service.client import AsyncEltakoAutomationServiceClient, EltakoAutomationServiceClient
    from .en_ocean_service.client import AsyncEnOceanServiceClient, EnOceanServiceClient
    from .login.client import AsyncLoginClient, LoginClient
    from .matter_service.client import AsyncMatterServiceClient, MatterServiceClient
    from .products.client import AsyncProductsClient, ProductsClient
    from .system.client import AsyncSystemClient, SystemClient
    from .update_service.client import AsyncUpdateServiceClient, UpdateServiceClient
    from .user_management.client import AsyncUserManagementClient, UserManagementClient
    from .well_known_general_api_information.client import (
        AsyncWellKnownGeneralApiInformationClient,
        WellKnownGeneralApiInformationClient,
    )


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



    api_major_version : typing.Optional[str]
        Server URL variable for 'api_major_version'. Defaults to '0'.

    host : typing.Optional[str]
        Server URL variable for 'host'. Defaults to '192.168.8.196'.

    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '443'.

    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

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
        api_major_version: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        port: typing.Optional[str] = None,
        protocol: typing.Optional[str] = None,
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
        if api_major_version is not None or host is not None or port is not None or protocol is not None:
            _api_major_version = api_major_version if api_major_version is not None else "0"
            _host = host if host is not None else "192.168.8.196"
            _port = port if port is not None else "443"
            _protocol = protocol if protocol is not None else "https"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{host}:{port}/api/v{api_major_version}",
            }
            _url_template = _environment_url_templates.get(
                environment, "{protocol}://{host}:{port}/api/v{api_major_version}"
            )
            if base_url is None:
                base_url = _url_template.format(
                    api_major_version=_api_major_version, host=_host, port=_port, protocol=_protocol
                )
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
        self._well_known_general_api_information: typing.Optional[WellKnownGeneralApiInformationClient] = None
        self._devices: typing.Optional[DevicesClient] = None
        self._develop: typing.Optional[DevelopClient] = None
        self._apple_home: typing.Optional[AppleHomeClient] = None
        self._login: typing.Optional[LoginClient] = None
        self._products: typing.Optional[ProductsClient] = None
        self._actuator_service: typing.Optional[ActuatorServiceClient] = None
        self._eltako_automation_service: typing.Optional[EltakoAutomationServiceClient] = None
        self._update_service: typing.Optional[UpdateServiceClient] = None
        self._en_ocean_service: typing.Optional[EnOceanServiceClient] = None
        self._matter_service: typing.Optional[MatterServiceClient] = None
        self._system: typing.Optional[SystemClient] = None
        self._user_management: typing.Optional[UserManagementClient] = None

    @property
    def well_known_general_api_information(self):
        if self._well_known_general_api_information is None:
            from .well_known_general_api_information.client import WellKnownGeneralApiInformationClient

            self._well_known_general_api_information = WellKnownGeneralApiInformationClient(
                client_wrapper=self._client_wrapper
            )
        return self._well_known_general_api_information

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import DevicesClient

            self._devices = DevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def develop(self):
        if self._develop is None:
            from .develop.client import DevelopClient

            self._develop = DevelopClient(client_wrapper=self._client_wrapper)
        return self._develop

    @property
    def apple_home(self):
        if self._apple_home is None:
            from .apple_home.client import AppleHomeClient

            self._apple_home = AppleHomeClient(client_wrapper=self._client_wrapper)
        return self._apple_home

    @property
    def login(self):
        if self._login is None:
            from .login.client import LoginClient

            self._login = LoginClient(client_wrapper=self._client_wrapper)
        return self._login

    @property
    def products(self):
        if self._products is None:
            from .products.client import ProductsClient

            self._products = ProductsClient(client_wrapper=self._client_wrapper)
        return self._products

    @property
    def actuator_service(self):
        if self._actuator_service is None:
            from .actuator_service.client import ActuatorServiceClient

            self._actuator_service = ActuatorServiceClient(client_wrapper=self._client_wrapper)
        return self._actuator_service

    @property
    def eltako_automation_service(self):
        if self._eltako_automation_service is None:
            from .eltako_automation_service.client import EltakoAutomationServiceClient

            self._eltako_automation_service = EltakoAutomationServiceClient(client_wrapper=self._client_wrapper)
        return self._eltako_automation_service

    @property
    def update_service(self):
        if self._update_service is None:
            from .update_service.client import UpdateServiceClient

            self._update_service = UpdateServiceClient(client_wrapper=self._client_wrapper)
        return self._update_service

    @property
    def en_ocean_service(self):
        if self._en_ocean_service is None:
            from .en_ocean_service.client import EnOceanServiceClient

            self._en_ocean_service = EnOceanServiceClient(client_wrapper=self._client_wrapper)
        return self._en_ocean_service

    @property
    def matter_service(self):
        if self._matter_service is None:
            from .matter_service.client import MatterServiceClient

            self._matter_service = MatterServiceClient(client_wrapper=self._client_wrapper)
        return self._matter_service

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def user_management(self):
        if self._user_management is None:
            from .user_management.client import UserManagementClient

            self._user_management = UserManagementClient(client_wrapper=self._client_wrapper)
        return self._user_management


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



    api_major_version : typing.Optional[str]
        Server URL variable for 'api_major_version'. Defaults to '0'.

    host : typing.Optional[str]
        Server URL variable for 'host'. Defaults to '192.168.8.196'.

    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '443'.

    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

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
        api_major_version: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        port: typing.Optional[str] = None,
        protocol: typing.Optional[str] = None,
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
        if api_major_version is not None or host is not None or port is not None or protocol is not None:
            _api_major_version = api_major_version if api_major_version is not None else "0"
            _host = host if host is not None else "192.168.8.196"
            _port = port if port is not None else "443"
            _protocol = protocol if protocol is not None else "https"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{host}:{port}/api/v{api_major_version}",
            }
            _url_template = _environment_url_templates.get(
                environment, "{protocol}://{host}:{port}/api/v{api_major_version}"
            )
            if base_url is None:
                base_url = _url_template.format(
                    api_major_version=_api_major_version, host=_host, port=_port, protocol=_protocol
                )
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
        self._well_known_general_api_information: typing.Optional[AsyncWellKnownGeneralApiInformationClient] = None
        self._devices: typing.Optional[AsyncDevicesClient] = None
        self._develop: typing.Optional[AsyncDevelopClient] = None
        self._apple_home: typing.Optional[AsyncAppleHomeClient] = None
        self._login: typing.Optional[AsyncLoginClient] = None
        self._products: typing.Optional[AsyncProductsClient] = None
        self._actuator_service: typing.Optional[AsyncActuatorServiceClient] = None
        self._eltako_automation_service: typing.Optional[AsyncEltakoAutomationServiceClient] = None
        self._update_service: typing.Optional[AsyncUpdateServiceClient] = None
        self._en_ocean_service: typing.Optional[AsyncEnOceanServiceClient] = None
        self._matter_service: typing.Optional[AsyncMatterServiceClient] = None
        self._system: typing.Optional[AsyncSystemClient] = None
        self._user_management: typing.Optional[AsyncUserManagementClient] = None

    @property
    def well_known_general_api_information(self):
        if self._well_known_general_api_information is None:
            from .well_known_general_api_information.client import (
                AsyncWellKnownGeneralApiInformationClient,
            )

            self._well_known_general_api_information = AsyncWellKnownGeneralApiInformationClient(
                client_wrapper=self._client_wrapper
            )
        return self._well_known_general_api_information

    @property
    def devices(self):
        if self._devices is None:
            from .devices.client import AsyncDevicesClient

            self._devices = AsyncDevicesClient(client_wrapper=self._client_wrapper)
        return self._devices

    @property
    def develop(self):
        if self._develop is None:
            from .develop.client import AsyncDevelopClient

            self._develop = AsyncDevelopClient(client_wrapper=self._client_wrapper)
        return self._develop

    @property
    def apple_home(self):
        if self._apple_home is None:
            from .apple_home.client import AsyncAppleHomeClient

            self._apple_home = AsyncAppleHomeClient(client_wrapper=self._client_wrapper)
        return self._apple_home

    @property
    def login(self):
        if self._login is None:
            from .login.client import AsyncLoginClient

            self._login = AsyncLoginClient(client_wrapper=self._client_wrapper)
        return self._login

    @property
    def products(self):
        if self._products is None:
            from .products.client import AsyncProductsClient

            self._products = AsyncProductsClient(client_wrapper=self._client_wrapper)
        return self._products

    @property
    def actuator_service(self):
        if self._actuator_service is None:
            from .actuator_service.client import AsyncActuatorServiceClient

            self._actuator_service = AsyncActuatorServiceClient(client_wrapper=self._client_wrapper)
        return self._actuator_service

    @property
    def eltako_automation_service(self):
        if self._eltako_automation_service is None:
            from .eltako_automation_service.client import AsyncEltakoAutomationServiceClient

            self._eltako_automation_service = AsyncEltakoAutomationServiceClient(client_wrapper=self._client_wrapper)
        return self._eltako_automation_service

    @property
    def update_service(self):
        if self._update_service is None:
            from .update_service.client import AsyncUpdateServiceClient

            self._update_service = AsyncUpdateServiceClient(client_wrapper=self._client_wrapper)
        return self._update_service

    @property
    def en_ocean_service(self):
        if self._en_ocean_service is None:
            from .en_ocean_service.client import AsyncEnOceanServiceClient

            self._en_ocean_service = AsyncEnOceanServiceClient(client_wrapper=self._client_wrapper)
        return self._en_ocean_service

    @property
    def matter_service(self):
        if self._matter_service is None:
            from .matter_service.client import AsyncMatterServiceClient

            self._matter_service = AsyncMatterServiceClient(client_wrapper=self._client_wrapper)
        return self._matter_service

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def user_management(self):
        if self._user_management is None:
            from .user_management.client import AsyncUserManagementClient

            self._user_management = AsyncUserManagementClient(client_wrapper=self._client_wrapper)
        return self._user_management


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
