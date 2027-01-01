

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .authentication_settings.client import AsyncAuthenticationSettingsClient, AuthenticationSettingsClient
    from .autoscale_settings.client import AsyncAutoscaleSettingsClient, AutoscaleSettingsClient
    from .content_cloud_settings.client import AsyncContentCloudSettingsClient, ContentCloudSettingsClient
    from .content_id_settings.client import AsyncContentIdSettingsClient, ContentIdSettingsClient
    from .device_context_segment_association.client import (
        AsyncDeviceContextSegmentAssociationClient,
        DeviceContextSegmentAssociationClient,
    )
    from .device_redistribution_collector_settings.client import (
        AsyncDeviceRedistributionCollectorSettingsClient,
        DeviceRedistributionCollectorSettingsClient,
    )
    from .general_settings.client import AsyncGeneralSettingsClient, GeneralSettingsClient
    from .high_availability_configurations.client import (
        AsyncHighAvailabilityConfigurationsClient,
        HighAvailabilityConfigurationsClient,
    )
    from .high_availability_devices.client import AsyncHighAvailabilityDevicesClient, HighAvailabilityDevicesClient
    from .login_banner_settings.client import AsyncLoginBannerSettingsClient, LoginBannerSettingsClient
    from .management_interface_settings.client import (
        AsyncManagementInterfaceSettingsClient,
        ManagementInterfaceSettingsClient,
    )
    from .service_route_settings.client import AsyncServiceRouteSettingsClient, ServiceRouteSettingsClient
    from .service_settings.client import AsyncServiceSettingsClient, ServiceSettingsClient
    from .session_settings.client import AsyncSessionSettingsClient, SessionSettingsClient
    from .session_timeouts_settings.client import AsyncSessionTimeoutsSettingsClient, SessionTimeoutsSettingsClient
    from .tcp_settings.client import AsyncTcpSettingsClient, TcpSettingsClient
    from .update_schedule_settings.client import AsyncUpdateScheduleSettingsClient, UpdateScheduleSettingsClient
    from .vpn_settings.client import AsyncVpnSettingsClient, VpnSettingsClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.PRODUCTION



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
        environment: FernApiEnvironment = FernApiEnvironment.PRODUCTION,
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
        self._autoscale_settings: typing.Optional[AutoscaleSettingsClient] = None
        self._authentication_settings: typing.Optional[AuthenticationSettingsClient] = None
        self._content_id_settings: typing.Optional[ContentIdSettingsClient] = None
        self._content_cloud_settings: typing.Optional[ContentCloudSettingsClient] = None
        self._device_context_segment_association: typing.Optional[DeviceContextSegmentAssociationClient] = None
        self._device_redistribution_collector_settings: typing.Optional[DeviceRedistributionCollectorSettingsClient] = (
            None
        )
        self._general_settings: typing.Optional[GeneralSettingsClient] = None
        self._high_availability_configurations: typing.Optional[HighAvailabilityConfigurationsClient] = None
        self._high_availability_devices: typing.Optional[HighAvailabilityDevicesClient] = None
        self._management_interface_settings: typing.Optional[ManagementInterfaceSettingsClient] = None
        self._login_banner_settings: typing.Optional[LoginBannerSettingsClient] = None
        self._service_route_settings: typing.Optional[ServiceRouteSettingsClient] = None
        self._service_settings: typing.Optional[ServiceSettingsClient] = None
        self._session_settings: typing.Optional[SessionSettingsClient] = None
        self._session_timeouts_settings: typing.Optional[SessionTimeoutsSettingsClient] = None
        self._tcp_settings: typing.Optional[TcpSettingsClient] = None
        self._update_schedule_settings: typing.Optional[UpdateScheduleSettingsClient] = None
        self._vpn_settings: typing.Optional[VpnSettingsClient] = None

    @property
    def autoscale_settings(self):
        if self._autoscale_settings is None:
            from .autoscale_settings.client import AutoscaleSettingsClient

            self._autoscale_settings = AutoscaleSettingsClient(client_wrapper=self._client_wrapper)
        return self._autoscale_settings

    @property
    def authentication_settings(self):
        if self._authentication_settings is None:
            from .authentication_settings.client import AuthenticationSettingsClient

            self._authentication_settings = AuthenticationSettingsClient(client_wrapper=self._client_wrapper)
        return self._authentication_settings

    @property
    def content_id_settings(self):
        if self._content_id_settings is None:
            from .content_id_settings.client import ContentIdSettingsClient

            self._content_id_settings = ContentIdSettingsClient(client_wrapper=self._client_wrapper)
        return self._content_id_settings

    @property
    def content_cloud_settings(self):
        if self._content_cloud_settings is None:
            from .content_cloud_settings.client import ContentCloudSettingsClient

            self._content_cloud_settings = ContentCloudSettingsClient(client_wrapper=self._client_wrapper)
        return self._content_cloud_settings

    @property
    def device_context_segment_association(self):
        if self._device_context_segment_association is None:
            from .device_context_segment_association.client import DeviceContextSegmentAssociationClient

            self._device_context_segment_association = DeviceContextSegmentAssociationClient(
                client_wrapper=self._client_wrapper
            )
        return self._device_context_segment_association

    @property
    def device_redistribution_collector_settings(self):
        if self._device_redistribution_collector_settings is None:
            from .device_redistribution_collector_settings.client import (
                DeviceRedistributionCollectorSettingsClient,
            )

            self._device_redistribution_collector_settings = DeviceRedistributionCollectorSettingsClient(
                client_wrapper=self._client_wrapper
            )
        return self._device_redistribution_collector_settings

    @property
    def general_settings(self):
        if self._general_settings is None:
            from .general_settings.client import GeneralSettingsClient

            self._general_settings = GeneralSettingsClient(client_wrapper=self._client_wrapper)
        return self._general_settings

    @property
    def high_availability_configurations(self):
        if self._high_availability_configurations is None:
            from .high_availability_configurations.client import HighAvailabilityConfigurationsClient

            self._high_availability_configurations = HighAvailabilityConfigurationsClient(
                client_wrapper=self._client_wrapper
            )
        return self._high_availability_configurations

    @property
    def high_availability_devices(self):
        if self._high_availability_devices is None:
            from .high_availability_devices.client import HighAvailabilityDevicesClient

            self._high_availability_devices = HighAvailabilityDevicesClient(client_wrapper=self._client_wrapper)
        return self._high_availability_devices

    @property
    def management_interface_settings(self):
        if self._management_interface_settings is None:
            from .management_interface_settings.client import ManagementInterfaceSettingsClient

            self._management_interface_settings = ManagementInterfaceSettingsClient(client_wrapper=self._client_wrapper)
        return self._management_interface_settings

    @property
    def login_banner_settings(self):
        if self._login_banner_settings is None:
            from .login_banner_settings.client import LoginBannerSettingsClient

            self._login_banner_settings = LoginBannerSettingsClient(client_wrapper=self._client_wrapper)
        return self._login_banner_settings

    @property
    def service_route_settings(self):
        if self._service_route_settings is None:
            from .service_route_settings.client import ServiceRouteSettingsClient

            self._service_route_settings = ServiceRouteSettingsClient(client_wrapper=self._client_wrapper)
        return self._service_route_settings

    @property
    def service_settings(self):
        if self._service_settings is None:
            from .service_settings.client import ServiceSettingsClient

            self._service_settings = ServiceSettingsClient(client_wrapper=self._client_wrapper)
        return self._service_settings

    @property
    def session_settings(self):
        if self._session_settings is None:
            from .session_settings.client import SessionSettingsClient

            self._session_settings = SessionSettingsClient(client_wrapper=self._client_wrapper)
        return self._session_settings

    @property
    def session_timeouts_settings(self):
        if self._session_timeouts_settings is None:
            from .session_timeouts_settings.client import SessionTimeoutsSettingsClient

            self._session_timeouts_settings = SessionTimeoutsSettingsClient(client_wrapper=self._client_wrapper)
        return self._session_timeouts_settings

    @property
    def tcp_settings(self):
        if self._tcp_settings is None:
            from .tcp_settings.client import TcpSettingsClient

            self._tcp_settings = TcpSettingsClient(client_wrapper=self._client_wrapper)
        return self._tcp_settings

    @property
    def update_schedule_settings(self):
        if self._update_schedule_settings is None:
            from .update_schedule_settings.client import UpdateScheduleSettingsClient

            self._update_schedule_settings = UpdateScheduleSettingsClient(client_wrapper=self._client_wrapper)
        return self._update_schedule_settings

    @property
    def vpn_settings(self):
        if self._vpn_settings is None:
            from .vpn_settings.client import VpnSettingsClient

            self._vpn_settings = VpnSettingsClient(client_wrapper=self._client_wrapper)
        return self._vpn_settings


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



        Defaults to FernApiEnvironment.PRODUCTION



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
        environment: FernApiEnvironment = FernApiEnvironment.PRODUCTION,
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
        self._autoscale_settings: typing.Optional[AsyncAutoscaleSettingsClient] = None
        self._authentication_settings: typing.Optional[AsyncAuthenticationSettingsClient] = None
        self._content_id_settings: typing.Optional[AsyncContentIdSettingsClient] = None
        self._content_cloud_settings: typing.Optional[AsyncContentCloudSettingsClient] = None
        self._device_context_segment_association: typing.Optional[AsyncDeviceContextSegmentAssociationClient] = None
        self._device_redistribution_collector_settings: typing.Optional[
            AsyncDeviceRedistributionCollectorSettingsClient
        ] = None
        self._general_settings: typing.Optional[AsyncGeneralSettingsClient] = None
        self._high_availability_configurations: typing.Optional[AsyncHighAvailabilityConfigurationsClient] = None
        self._high_availability_devices: typing.Optional[AsyncHighAvailabilityDevicesClient] = None
        self._management_interface_settings: typing.Optional[AsyncManagementInterfaceSettingsClient] = None
        self._login_banner_settings: typing.Optional[AsyncLoginBannerSettingsClient] = None
        self._service_route_settings: typing.Optional[AsyncServiceRouteSettingsClient] = None
        self._service_settings: typing.Optional[AsyncServiceSettingsClient] = None
        self._session_settings: typing.Optional[AsyncSessionSettingsClient] = None
        self._session_timeouts_settings: typing.Optional[AsyncSessionTimeoutsSettingsClient] = None
        self._tcp_settings: typing.Optional[AsyncTcpSettingsClient] = None
        self._update_schedule_settings: typing.Optional[AsyncUpdateScheduleSettingsClient] = None
        self._vpn_settings: typing.Optional[AsyncVpnSettingsClient] = None

    @property
    def autoscale_settings(self):
        if self._autoscale_settings is None:
            from .autoscale_settings.client import AsyncAutoscaleSettingsClient

            self._autoscale_settings = AsyncAutoscaleSettingsClient(client_wrapper=self._client_wrapper)
        return self._autoscale_settings

    @property
    def authentication_settings(self):
        if self._authentication_settings is None:
            from .authentication_settings.client import AsyncAuthenticationSettingsClient

            self._authentication_settings = AsyncAuthenticationSettingsClient(client_wrapper=self._client_wrapper)
        return self._authentication_settings

    @property
    def content_id_settings(self):
        if self._content_id_settings is None:
            from .content_id_settings.client import AsyncContentIdSettingsClient

            self._content_id_settings = AsyncContentIdSettingsClient(client_wrapper=self._client_wrapper)
        return self._content_id_settings

    @property
    def content_cloud_settings(self):
        if self._content_cloud_settings is None:
            from .content_cloud_settings.client import AsyncContentCloudSettingsClient

            self._content_cloud_settings = AsyncContentCloudSettingsClient(client_wrapper=self._client_wrapper)
        return self._content_cloud_settings

    @property
    def device_context_segment_association(self):
        if self._device_context_segment_association is None:
            from .device_context_segment_association.client import (
                AsyncDeviceContextSegmentAssociationClient,
            )

            self._device_context_segment_association = AsyncDeviceContextSegmentAssociationClient(
                client_wrapper=self._client_wrapper
            )
        return self._device_context_segment_association

    @property
    def device_redistribution_collector_settings(self):
        if self._device_redistribution_collector_settings is None:
            from .device_redistribution_collector_settings.client import (
                AsyncDeviceRedistributionCollectorSettingsClient,
            )

            self._device_redistribution_collector_settings = AsyncDeviceRedistributionCollectorSettingsClient(
                client_wrapper=self._client_wrapper
            )
        return self._device_redistribution_collector_settings

    @property
    def general_settings(self):
        if self._general_settings is None:
            from .general_settings.client import AsyncGeneralSettingsClient

            self._general_settings = AsyncGeneralSettingsClient(client_wrapper=self._client_wrapper)
        return self._general_settings

    @property
    def high_availability_configurations(self):
        if self._high_availability_configurations is None:
            from .high_availability_configurations.client import AsyncHighAvailabilityConfigurationsClient

            self._high_availability_configurations = AsyncHighAvailabilityConfigurationsClient(
                client_wrapper=self._client_wrapper
            )
        return self._high_availability_configurations

    @property
    def high_availability_devices(self):
        if self._high_availability_devices is None:
            from .high_availability_devices.client import AsyncHighAvailabilityDevicesClient

            self._high_availability_devices = AsyncHighAvailabilityDevicesClient(client_wrapper=self._client_wrapper)
        return self._high_availability_devices

    @property
    def management_interface_settings(self):
        if self._management_interface_settings is None:
            from .management_interface_settings.client import AsyncManagementInterfaceSettingsClient

            self._management_interface_settings = AsyncManagementInterfaceSettingsClient(
                client_wrapper=self._client_wrapper
            )
        return self._management_interface_settings

    @property
    def login_banner_settings(self):
        if self._login_banner_settings is None:
            from .login_banner_settings.client import AsyncLoginBannerSettingsClient

            self._login_banner_settings = AsyncLoginBannerSettingsClient(client_wrapper=self._client_wrapper)
        return self._login_banner_settings

    @property
    def service_route_settings(self):
        if self._service_route_settings is None:
            from .service_route_settings.client import AsyncServiceRouteSettingsClient

            self._service_route_settings = AsyncServiceRouteSettingsClient(client_wrapper=self._client_wrapper)
        return self._service_route_settings

    @property
    def service_settings(self):
        if self._service_settings is None:
            from .service_settings.client import AsyncServiceSettingsClient

            self._service_settings = AsyncServiceSettingsClient(client_wrapper=self._client_wrapper)
        return self._service_settings

    @property
    def session_settings(self):
        if self._session_settings is None:
            from .session_settings.client import AsyncSessionSettingsClient

            self._session_settings = AsyncSessionSettingsClient(client_wrapper=self._client_wrapper)
        return self._session_settings

    @property
    def session_timeouts_settings(self):
        if self._session_timeouts_settings is None:
            from .session_timeouts_settings.client import AsyncSessionTimeoutsSettingsClient

            self._session_timeouts_settings = AsyncSessionTimeoutsSettingsClient(client_wrapper=self._client_wrapper)
        return self._session_timeouts_settings

    @property
    def tcp_settings(self):
        if self._tcp_settings is None:
            from .tcp_settings.client import AsyncTcpSettingsClient

            self._tcp_settings = AsyncTcpSettingsClient(client_wrapper=self._client_wrapper)
        return self._tcp_settings

    @property
    def update_schedule_settings(self):
        if self._update_schedule_settings is None:
            from .update_schedule_settings.client import AsyncUpdateScheduleSettingsClient

            self._update_schedule_settings = AsyncUpdateScheduleSettingsClient(client_wrapper=self._client_wrapper)
        return self._update_schedule_settings

    @property
    def vpn_settings(self):
        if self._vpn_settings is None:
            from .vpn_settings.client import AsyncVpnSettingsClient

            self._vpn_settings = AsyncVpnSettingsClient(client_wrapper=self._client_wrapper)
        return self._vpn_settings


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
