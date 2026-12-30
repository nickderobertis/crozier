

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .basic_control_capability.client import AsyncBasicControlCapabilityClient, BasicControlCapabilityClient
    from .carpet_mode_control_capability.client import (
        AsyncCarpetModeControlCapabilityClient,
        CarpetModeControlCapabilityClient,
    )
    from .combined_virtual_restrictions_capability.client import (
        AsyncCombinedVirtualRestrictionsCapabilityClient,
        CombinedVirtualRestrictionsCapabilityClient,
    )
    from .consumable_monitoring_capability.client import (
        AsyncConsumableMonitoringCapabilityClient,
        ConsumableMonitoringCapabilityClient,
    )
    from .current_statistics_capability.client import (
        AsyncCurrentStatisticsCapabilityClient,
        CurrentStatisticsCapabilityClient,
    )
    from .do_not_disturb_capability.client import AsyncDoNotDisturbCapabilityClient, DoNotDisturbCapabilityClient
    from .fan_speed_control_capability.client import (
        AsyncFanSpeedControlCapabilityClient,
        FanSpeedControlCapabilityClient,
    )
    from .locate_capability.client import AsyncLocateCapabilityClient, LocateCapabilityClient
    from .manual_control_capability.client import AsyncManualControlCapabilityClient, ManualControlCapabilityClient
    from .map_reset_capability.client import AsyncMapResetCapabilityClient, MapResetCapabilityClient
    from .map_segment_edit_capability.client import AsyncMapSegmentEditCapabilityClient, MapSegmentEditCapabilityClient
    from .map_segment_rename_capability.client import (
        AsyncMapSegmentRenameCapabilityClient,
        MapSegmentRenameCapabilityClient,
    )
    from .map_segmentation_capability.client import (
        AsyncMapSegmentationCapabilityClient,
        MapSegmentationCapabilityClient,
    )
    from .mqtt.client import AsyncMqttClient, MqttClient
    from .network_advertisement.client import AsyncNetworkAdvertisementClient, NetworkAdvertisementClient
    from .ntp.client import AsyncNtpClient, NtpClient
    from .operation_mode_control_capability.client import (
        AsyncOperationModeControlCapabilityClient,
        OperationModeControlCapabilityClient,
    )
    from .persistent_map_control_capability.client import (
        AsyncPersistentMapControlCapabilityClient,
        PersistentMapControlCapabilityClient,
    )
    from .quirks_capability.client import AsyncQuirksCapabilityClient, QuirksCapabilityClient
    from .robot.client import AsyncRobotClient, RobotClient
    from .speaker_test_capability.client import AsyncSpeakerTestCapabilityClient, SpeakerTestCapabilityClient
    from .speaker_volume_control_capability.client import (
        AsyncSpeakerVolumeControlCapabilityClient,
        SpeakerVolumeControlCapabilityClient,
    )
    from .system.client import AsyncSystemClient, SystemClient
    from .timers.client import AsyncTimersClient, TimersClient
    from .updater.client import AsyncUpdaterClient, UpdaterClient
    from .valetudo.client import AsyncValetudoClient, ValetudoClient
    from .valetudo_events.client import AsyncValetudoEventsClient, ValetudoEventsClient
    from .voice_pack_management_capability.client import (
        AsyncVoicePackManagementCapabilityClient,
        VoicePackManagementCapabilityClient,
    )
    from .water_usage_control_capability.client import (
        AsyncWaterUsageControlCapabilityClient,
        WaterUsageControlCapabilityClient,
    )
    from .wifi_configuration_capability.client import (
        AsyncWifiConfigurationCapabilityClient,
        WifiConfigurationCapabilityClient,
    )
    from .wifi_scan_capability.client import AsyncWifiScanCapabilityClient, WifiScanCapabilityClient
    from .zone_cleaning_capability.client import AsyncZoneCleaningCapabilityClient, ZoneCleaningCapabilityClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._robot: typing.Optional[RobotClient] = None
        self._mqtt: typing.Optional[MqttClient] = None
        self._network_advertisement: typing.Optional[NetworkAdvertisementClient] = None
        self._ntp: typing.Optional[NtpClient] = None
        self._system: typing.Optional[SystemClient] = None
        self._timers: typing.Optional[TimersClient] = None
        self._updater: typing.Optional[UpdaterClient] = None
        self._valetudo_events: typing.Optional[ValetudoEventsClient] = None
        self._valetudo: typing.Optional[ValetudoClient] = None
        self._basic_control_capability: typing.Optional[BasicControlCapabilityClient] = None
        self._combined_virtual_restrictions_capability: typing.Optional[CombinedVirtualRestrictionsCapabilityClient] = (
            None
        )
        self._consumable_monitoring_capability: typing.Optional[ConsumableMonitoringCapabilityClient] = None
        self._do_not_disturb_capability: typing.Optional[DoNotDisturbCapabilityClient] = None
        self._locate_capability: typing.Optional[LocateCapabilityClient] = None
        self._manual_control_capability: typing.Optional[ManualControlCapabilityClient] = None
        self._map_reset_capability: typing.Optional[MapResetCapabilityClient] = None
        self._map_segmentation_capability: typing.Optional[MapSegmentationCapabilityClient] = None
        self._map_segment_edit_capability: typing.Optional[MapSegmentEditCapabilityClient] = None
        self._map_segment_rename_capability: typing.Optional[MapSegmentRenameCapabilityClient] = None
        self._fan_speed_control_capability: typing.Optional[FanSpeedControlCapabilityClient] = None
        self._water_usage_control_capability: typing.Optional[WaterUsageControlCapabilityClient] = None
        self._operation_mode_control_capability: typing.Optional[OperationModeControlCapabilityClient] = None
        self._quirks_capability: typing.Optional[QuirksCapabilityClient] = None
        self._carpet_mode_control_capability: typing.Optional[CarpetModeControlCapabilityClient] = None
        self._persistent_map_control_capability: typing.Optional[PersistentMapControlCapabilityClient] = None
        self._speaker_test_capability: typing.Optional[SpeakerTestCapabilityClient] = None
        self._speaker_volume_control_capability: typing.Optional[SpeakerVolumeControlCapabilityClient] = None
        self._current_statistics_capability: typing.Optional[CurrentStatisticsCapabilityClient] = None
        self._voice_pack_management_capability: typing.Optional[VoicePackManagementCapabilityClient] = None
        self._wifi_configuration_capability: typing.Optional[WifiConfigurationCapabilityClient] = None
        self._wifi_scan_capability: typing.Optional[WifiScanCapabilityClient] = None
        self._zone_cleaning_capability: typing.Optional[ZoneCleaningCapabilityClient] = None

    @property
    def robot(self):
        if self._robot is None:
            from .robot.client import RobotClient

            self._robot = RobotClient(client_wrapper=self._client_wrapper)
        return self._robot

    @property
    def mqtt(self):
        if self._mqtt is None:
            from .mqtt.client import MqttClient

            self._mqtt = MqttClient(client_wrapper=self._client_wrapper)
        return self._mqtt

    @property
    def network_advertisement(self):
        if self._network_advertisement is None:
            from .network_advertisement.client import NetworkAdvertisementClient

            self._network_advertisement = NetworkAdvertisementClient(client_wrapper=self._client_wrapper)
        return self._network_advertisement

    @property
    def ntp(self):
        if self._ntp is None:
            from .ntp.client import NtpClient

            self._ntp = NtpClient(client_wrapper=self._client_wrapper)
        return self._ntp

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def timers(self):
        if self._timers is None:
            from .timers.client import TimersClient

            self._timers = TimersClient(client_wrapper=self._client_wrapper)
        return self._timers

    @property
    def updater(self):
        if self._updater is None:
            from .updater.client import UpdaterClient

            self._updater = UpdaterClient(client_wrapper=self._client_wrapper)
        return self._updater

    @property
    def valetudo_events(self):
        if self._valetudo_events is None:
            from .valetudo_events.client import ValetudoEventsClient

            self._valetudo_events = ValetudoEventsClient(client_wrapper=self._client_wrapper)
        return self._valetudo_events

    @property
    def valetudo(self):
        if self._valetudo is None:
            from .valetudo.client import ValetudoClient

            self._valetudo = ValetudoClient(client_wrapper=self._client_wrapper)
        return self._valetudo

    @property
    def basic_control_capability(self):
        if self._basic_control_capability is None:
            from .basic_control_capability.client import BasicControlCapabilityClient

            self._basic_control_capability = BasicControlCapabilityClient(client_wrapper=self._client_wrapper)
        return self._basic_control_capability

    @property
    def combined_virtual_restrictions_capability(self):
        if self._combined_virtual_restrictions_capability is None:
            from .combined_virtual_restrictions_capability.client import (
                CombinedVirtualRestrictionsCapabilityClient,
            )

            self._combined_virtual_restrictions_capability = CombinedVirtualRestrictionsCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._combined_virtual_restrictions_capability

    @property
    def consumable_monitoring_capability(self):
        if self._consumable_monitoring_capability is None:
            from .consumable_monitoring_capability.client import ConsumableMonitoringCapabilityClient

            self._consumable_monitoring_capability = ConsumableMonitoringCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._consumable_monitoring_capability

    @property
    def do_not_disturb_capability(self):
        if self._do_not_disturb_capability is None:
            from .do_not_disturb_capability.client import DoNotDisturbCapabilityClient

            self._do_not_disturb_capability = DoNotDisturbCapabilityClient(client_wrapper=self._client_wrapper)
        return self._do_not_disturb_capability

    @property
    def locate_capability(self):
        if self._locate_capability is None:
            from .locate_capability.client import LocateCapabilityClient

            self._locate_capability = LocateCapabilityClient(client_wrapper=self._client_wrapper)
        return self._locate_capability

    @property
    def manual_control_capability(self):
        if self._manual_control_capability is None:
            from .manual_control_capability.client import ManualControlCapabilityClient

            self._manual_control_capability = ManualControlCapabilityClient(client_wrapper=self._client_wrapper)
        return self._manual_control_capability

    @property
    def map_reset_capability(self):
        if self._map_reset_capability is None:
            from .map_reset_capability.client import MapResetCapabilityClient

            self._map_reset_capability = MapResetCapabilityClient(client_wrapper=self._client_wrapper)
        return self._map_reset_capability

    @property
    def map_segmentation_capability(self):
        if self._map_segmentation_capability is None:
            from .map_segmentation_capability.client import MapSegmentationCapabilityClient

            self._map_segmentation_capability = MapSegmentationCapabilityClient(client_wrapper=self._client_wrapper)
        return self._map_segmentation_capability

    @property
    def map_segment_edit_capability(self):
        if self._map_segment_edit_capability is None:
            from .map_segment_edit_capability.client import MapSegmentEditCapabilityClient

            self._map_segment_edit_capability = MapSegmentEditCapabilityClient(client_wrapper=self._client_wrapper)
        return self._map_segment_edit_capability

    @property
    def map_segment_rename_capability(self):
        if self._map_segment_rename_capability is None:
            from .map_segment_rename_capability.client import MapSegmentRenameCapabilityClient

            self._map_segment_rename_capability = MapSegmentRenameCapabilityClient(client_wrapper=self._client_wrapper)
        return self._map_segment_rename_capability

    @property
    def fan_speed_control_capability(self):
        if self._fan_speed_control_capability is None:
            from .fan_speed_control_capability.client import FanSpeedControlCapabilityClient

            self._fan_speed_control_capability = FanSpeedControlCapabilityClient(client_wrapper=self._client_wrapper)
        return self._fan_speed_control_capability

    @property
    def water_usage_control_capability(self):
        if self._water_usage_control_capability is None:
            from .water_usage_control_capability.client import WaterUsageControlCapabilityClient

            self._water_usage_control_capability = WaterUsageControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._water_usage_control_capability

    @property
    def operation_mode_control_capability(self):
        if self._operation_mode_control_capability is None:
            from .operation_mode_control_capability.client import OperationModeControlCapabilityClient

            self._operation_mode_control_capability = OperationModeControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._operation_mode_control_capability

    @property
    def quirks_capability(self):
        if self._quirks_capability is None:
            from .quirks_capability.client import QuirksCapabilityClient

            self._quirks_capability = QuirksCapabilityClient(client_wrapper=self._client_wrapper)
        return self._quirks_capability

    @property
    def carpet_mode_control_capability(self):
        if self._carpet_mode_control_capability is None:
            from .carpet_mode_control_capability.client import CarpetModeControlCapabilityClient

            self._carpet_mode_control_capability = CarpetModeControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._carpet_mode_control_capability

    @property
    def persistent_map_control_capability(self):
        if self._persistent_map_control_capability is None:
            from .persistent_map_control_capability.client import PersistentMapControlCapabilityClient

            self._persistent_map_control_capability = PersistentMapControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._persistent_map_control_capability

    @property
    def speaker_test_capability(self):
        if self._speaker_test_capability is None:
            from .speaker_test_capability.client import SpeakerTestCapabilityClient

            self._speaker_test_capability = SpeakerTestCapabilityClient(client_wrapper=self._client_wrapper)
        return self._speaker_test_capability

    @property
    def speaker_volume_control_capability(self):
        if self._speaker_volume_control_capability is None:
            from .speaker_volume_control_capability.client import SpeakerVolumeControlCapabilityClient

            self._speaker_volume_control_capability = SpeakerVolumeControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._speaker_volume_control_capability

    @property
    def current_statistics_capability(self):
        if self._current_statistics_capability is None:
            from .current_statistics_capability.client import CurrentStatisticsCapabilityClient

            self._current_statistics_capability = CurrentStatisticsCapabilityClient(client_wrapper=self._client_wrapper)
        return self._current_statistics_capability

    @property
    def voice_pack_management_capability(self):
        if self._voice_pack_management_capability is None:
            from .voice_pack_management_capability.client import VoicePackManagementCapabilityClient

            self._voice_pack_management_capability = VoicePackManagementCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._voice_pack_management_capability

    @property
    def wifi_configuration_capability(self):
        if self._wifi_configuration_capability is None:
            from .wifi_configuration_capability.client import WifiConfigurationCapabilityClient

            self._wifi_configuration_capability = WifiConfigurationCapabilityClient(client_wrapper=self._client_wrapper)
        return self._wifi_configuration_capability

    @property
    def wifi_scan_capability(self):
        if self._wifi_scan_capability is None:
            from .wifi_scan_capability.client import WifiScanCapabilityClient

            self._wifi_scan_capability = WifiScanCapabilityClient(client_wrapper=self._client_wrapper)
        return self._wifi_scan_capability

    @property
    def zone_cleaning_capability(self):
        if self._zone_cleaning_capability is None:
            from .zone_cleaning_capability.client import ZoneCleaningCapabilityClient

            self._zone_cleaning_capability = ZoneCleaningCapabilityClient(client_wrapper=self._client_wrapper)
        return self._zone_cleaning_capability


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._robot: typing.Optional[AsyncRobotClient] = None
        self._mqtt: typing.Optional[AsyncMqttClient] = None
        self._network_advertisement: typing.Optional[AsyncNetworkAdvertisementClient] = None
        self._ntp: typing.Optional[AsyncNtpClient] = None
        self._system: typing.Optional[AsyncSystemClient] = None
        self._timers: typing.Optional[AsyncTimersClient] = None
        self._updater: typing.Optional[AsyncUpdaterClient] = None
        self._valetudo_events: typing.Optional[AsyncValetudoEventsClient] = None
        self._valetudo: typing.Optional[AsyncValetudoClient] = None
        self._basic_control_capability: typing.Optional[AsyncBasicControlCapabilityClient] = None
        self._combined_virtual_restrictions_capability: typing.Optional[
            AsyncCombinedVirtualRestrictionsCapabilityClient
        ] = None
        self._consumable_monitoring_capability: typing.Optional[AsyncConsumableMonitoringCapabilityClient] = None
        self._do_not_disturb_capability: typing.Optional[AsyncDoNotDisturbCapabilityClient] = None
        self._locate_capability: typing.Optional[AsyncLocateCapabilityClient] = None
        self._manual_control_capability: typing.Optional[AsyncManualControlCapabilityClient] = None
        self._map_reset_capability: typing.Optional[AsyncMapResetCapabilityClient] = None
        self._map_segmentation_capability: typing.Optional[AsyncMapSegmentationCapabilityClient] = None
        self._map_segment_edit_capability: typing.Optional[AsyncMapSegmentEditCapabilityClient] = None
        self._map_segment_rename_capability: typing.Optional[AsyncMapSegmentRenameCapabilityClient] = None
        self._fan_speed_control_capability: typing.Optional[AsyncFanSpeedControlCapabilityClient] = None
        self._water_usage_control_capability: typing.Optional[AsyncWaterUsageControlCapabilityClient] = None
        self._operation_mode_control_capability: typing.Optional[AsyncOperationModeControlCapabilityClient] = None
        self._quirks_capability: typing.Optional[AsyncQuirksCapabilityClient] = None
        self._carpet_mode_control_capability: typing.Optional[AsyncCarpetModeControlCapabilityClient] = None
        self._persistent_map_control_capability: typing.Optional[AsyncPersistentMapControlCapabilityClient] = None
        self._speaker_test_capability: typing.Optional[AsyncSpeakerTestCapabilityClient] = None
        self._speaker_volume_control_capability: typing.Optional[AsyncSpeakerVolumeControlCapabilityClient] = None
        self._current_statistics_capability: typing.Optional[AsyncCurrentStatisticsCapabilityClient] = None
        self._voice_pack_management_capability: typing.Optional[AsyncVoicePackManagementCapabilityClient] = None
        self._wifi_configuration_capability: typing.Optional[AsyncWifiConfigurationCapabilityClient] = None
        self._wifi_scan_capability: typing.Optional[AsyncWifiScanCapabilityClient] = None
        self._zone_cleaning_capability: typing.Optional[AsyncZoneCleaningCapabilityClient] = None

    @property
    def robot(self):
        if self._robot is None:
            from .robot.client import AsyncRobotClient

            self._robot = AsyncRobotClient(client_wrapper=self._client_wrapper)
        return self._robot

    @property
    def mqtt(self):
        if self._mqtt is None:
            from .mqtt.client import AsyncMqttClient

            self._mqtt = AsyncMqttClient(client_wrapper=self._client_wrapper)
        return self._mqtt

    @property
    def network_advertisement(self):
        if self._network_advertisement is None:
            from .network_advertisement.client import AsyncNetworkAdvertisementClient

            self._network_advertisement = AsyncNetworkAdvertisementClient(client_wrapper=self._client_wrapper)
        return self._network_advertisement

    @property
    def ntp(self):
        if self._ntp is None:
            from .ntp.client import AsyncNtpClient

            self._ntp = AsyncNtpClient(client_wrapper=self._client_wrapper)
        return self._ntp

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def timers(self):
        if self._timers is None:
            from .timers.client import AsyncTimersClient

            self._timers = AsyncTimersClient(client_wrapper=self._client_wrapper)
        return self._timers

    @property
    def updater(self):
        if self._updater is None:
            from .updater.client import AsyncUpdaterClient

            self._updater = AsyncUpdaterClient(client_wrapper=self._client_wrapper)
        return self._updater

    @property
    def valetudo_events(self):
        if self._valetudo_events is None:
            from .valetudo_events.client import AsyncValetudoEventsClient

            self._valetudo_events = AsyncValetudoEventsClient(client_wrapper=self._client_wrapper)
        return self._valetudo_events

    @property
    def valetudo(self):
        if self._valetudo is None:
            from .valetudo.client import AsyncValetudoClient

            self._valetudo = AsyncValetudoClient(client_wrapper=self._client_wrapper)
        return self._valetudo

    @property
    def basic_control_capability(self):
        if self._basic_control_capability is None:
            from .basic_control_capability.client import AsyncBasicControlCapabilityClient

            self._basic_control_capability = AsyncBasicControlCapabilityClient(client_wrapper=self._client_wrapper)
        return self._basic_control_capability

    @property
    def combined_virtual_restrictions_capability(self):
        if self._combined_virtual_restrictions_capability is None:
            from .combined_virtual_restrictions_capability.client import (
                AsyncCombinedVirtualRestrictionsCapabilityClient,
            )

            self._combined_virtual_restrictions_capability = AsyncCombinedVirtualRestrictionsCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._combined_virtual_restrictions_capability

    @property
    def consumable_monitoring_capability(self):
        if self._consumable_monitoring_capability is None:
            from .consumable_monitoring_capability.client import AsyncConsumableMonitoringCapabilityClient

            self._consumable_monitoring_capability = AsyncConsumableMonitoringCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._consumable_monitoring_capability

    @property
    def do_not_disturb_capability(self):
        if self._do_not_disturb_capability is None:
            from .do_not_disturb_capability.client import AsyncDoNotDisturbCapabilityClient

            self._do_not_disturb_capability = AsyncDoNotDisturbCapabilityClient(client_wrapper=self._client_wrapper)
        return self._do_not_disturb_capability

    @property
    def locate_capability(self):
        if self._locate_capability is None:
            from .locate_capability.client import AsyncLocateCapabilityClient

            self._locate_capability = AsyncLocateCapabilityClient(client_wrapper=self._client_wrapper)
        return self._locate_capability

    @property
    def manual_control_capability(self):
        if self._manual_control_capability is None:
            from .manual_control_capability.client import AsyncManualControlCapabilityClient

            self._manual_control_capability = AsyncManualControlCapabilityClient(client_wrapper=self._client_wrapper)
        return self._manual_control_capability

    @property
    def map_reset_capability(self):
        if self._map_reset_capability is None:
            from .map_reset_capability.client import AsyncMapResetCapabilityClient

            self._map_reset_capability = AsyncMapResetCapabilityClient(client_wrapper=self._client_wrapper)
        return self._map_reset_capability

    @property
    def map_segmentation_capability(self):
        if self._map_segmentation_capability is None:
            from .map_segmentation_capability.client import AsyncMapSegmentationCapabilityClient

            self._map_segmentation_capability = AsyncMapSegmentationCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._map_segmentation_capability

    @property
    def map_segment_edit_capability(self):
        if self._map_segment_edit_capability is None:
            from .map_segment_edit_capability.client import AsyncMapSegmentEditCapabilityClient

            self._map_segment_edit_capability = AsyncMapSegmentEditCapabilityClient(client_wrapper=self._client_wrapper)
        return self._map_segment_edit_capability

    @property
    def map_segment_rename_capability(self):
        if self._map_segment_rename_capability is None:
            from .map_segment_rename_capability.client import AsyncMapSegmentRenameCapabilityClient

            self._map_segment_rename_capability = AsyncMapSegmentRenameCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._map_segment_rename_capability

    @property
    def fan_speed_control_capability(self):
        if self._fan_speed_control_capability is None:
            from .fan_speed_control_capability.client import AsyncFanSpeedControlCapabilityClient

            self._fan_speed_control_capability = AsyncFanSpeedControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._fan_speed_control_capability

    @property
    def water_usage_control_capability(self):
        if self._water_usage_control_capability is None:
            from .water_usage_control_capability.client import AsyncWaterUsageControlCapabilityClient

            self._water_usage_control_capability = AsyncWaterUsageControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._water_usage_control_capability

    @property
    def operation_mode_control_capability(self):
        if self._operation_mode_control_capability is None:
            from .operation_mode_control_capability.client import (
                AsyncOperationModeControlCapabilityClient,
            )

            self._operation_mode_control_capability = AsyncOperationModeControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._operation_mode_control_capability

    @property
    def quirks_capability(self):
        if self._quirks_capability is None:
            from .quirks_capability.client import AsyncQuirksCapabilityClient

            self._quirks_capability = AsyncQuirksCapabilityClient(client_wrapper=self._client_wrapper)
        return self._quirks_capability

    @property
    def carpet_mode_control_capability(self):
        if self._carpet_mode_control_capability is None:
            from .carpet_mode_control_capability.client import AsyncCarpetModeControlCapabilityClient

            self._carpet_mode_control_capability = AsyncCarpetModeControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._carpet_mode_control_capability

    @property
    def persistent_map_control_capability(self):
        if self._persistent_map_control_capability is None:
            from .persistent_map_control_capability.client import (
                AsyncPersistentMapControlCapabilityClient,
            )

            self._persistent_map_control_capability = AsyncPersistentMapControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._persistent_map_control_capability

    @property
    def speaker_test_capability(self):
        if self._speaker_test_capability is None:
            from .speaker_test_capability.client import AsyncSpeakerTestCapabilityClient

            self._speaker_test_capability = AsyncSpeakerTestCapabilityClient(client_wrapper=self._client_wrapper)
        return self._speaker_test_capability

    @property
    def speaker_volume_control_capability(self):
        if self._speaker_volume_control_capability is None:
            from .speaker_volume_control_capability.client import (
                AsyncSpeakerVolumeControlCapabilityClient,
            )

            self._speaker_volume_control_capability = AsyncSpeakerVolumeControlCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._speaker_volume_control_capability

    @property
    def current_statistics_capability(self):
        if self._current_statistics_capability is None:
            from .current_statistics_capability.client import AsyncCurrentStatisticsCapabilityClient

            self._current_statistics_capability = AsyncCurrentStatisticsCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._current_statistics_capability

    @property
    def voice_pack_management_capability(self):
        if self._voice_pack_management_capability is None:
            from .voice_pack_management_capability.client import AsyncVoicePackManagementCapabilityClient

            self._voice_pack_management_capability = AsyncVoicePackManagementCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._voice_pack_management_capability

    @property
    def wifi_configuration_capability(self):
        if self._wifi_configuration_capability is None:
            from .wifi_configuration_capability.client import AsyncWifiConfigurationCapabilityClient

            self._wifi_configuration_capability = AsyncWifiConfigurationCapabilityClient(
                client_wrapper=self._client_wrapper
            )
        return self._wifi_configuration_capability

    @property
    def wifi_scan_capability(self):
        if self._wifi_scan_capability is None:
            from .wifi_scan_capability.client import AsyncWifiScanCapabilityClient

            self._wifi_scan_capability = AsyncWifiScanCapabilityClient(client_wrapper=self._client_wrapper)
        return self._wifi_scan_capability

    @property
    def zone_cleaning_capability(self):
        if self._zone_cleaning_capability is None:
            from .zone_cleaning_capability.client import AsyncZoneCleaningCapabilityClient

            self._zone_cleaning_capability = AsyncZoneCleaningCapabilityClient(client_wrapper=self._client_wrapper)
        return self._zone_cleaning_capability
