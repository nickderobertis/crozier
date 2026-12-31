

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationMqttOptionalExposedCapabilitiesItem(enum.StrEnum):
    CONSUMABLE_MONITORING_CAPABILITY = "ConsumableMonitoringCapability"
    CURRENT_STATISTICS_CAPABILITY = "CurrentStatisticsCapability"
    TOTAL_STATISTICS_CAPABILITY = "TotalStatisticsCapability"
    SPEAKER_VOLUME_CONTROL_CAPABILITY = "SpeakerVolumeControlCapability"
    KEY_LOCK_CAPABILITY = "KeyLockCapability"
    OBSTACLE_AVOIDANCE_CONTROL_CAPABILITY = "ObstacleAvoidanceControlCapability"

    def visit(
        self,
        consumable_monitoring_capability: typing.Callable[[], T_Result],
        current_statistics_capability: typing.Callable[[], T_Result],
        total_statistics_capability: typing.Callable[[], T_Result],
        speaker_volume_control_capability: typing.Callable[[], T_Result],
        key_lock_capability: typing.Callable[[], T_Result],
        obstacle_avoidance_control_capability: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationMqttOptionalExposedCapabilitiesItem.CONSUMABLE_MONITORING_CAPABILITY:
            return consumable_monitoring_capability()
        if self is ConfigurationMqttOptionalExposedCapabilitiesItem.CURRENT_STATISTICS_CAPABILITY:
            return current_statistics_capability()
        if self is ConfigurationMqttOptionalExposedCapabilitiesItem.TOTAL_STATISTICS_CAPABILITY:
            return total_statistics_capability()
        if self is ConfigurationMqttOptionalExposedCapabilitiesItem.SPEAKER_VOLUME_CONTROL_CAPABILITY:
            return speaker_volume_control_capability()
        if self is ConfigurationMqttOptionalExposedCapabilitiesItem.KEY_LOCK_CAPABILITY:
            return key_lock_capability()
        if self is ConfigurationMqttOptionalExposedCapabilitiesItem.OBSTACLE_AVOIDANCE_CONTROL_CAPABILITY:
            return obstacle_avoidance_control_capability()
