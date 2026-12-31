

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2robot_capabilities_wifi_configuration_capability_response_details_frequency import (
    GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetailsFrequency,
)


class GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetails(UniversalBaseModel):
    ssid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Wireless network name
    """

    bssid: typing.Optional[str] = None
    downspeed: typing.Optional[float] = None
    upspeed: typing.Optional[float] = None
    signal: typing.Optional[float] = None
    ips: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    IP addresses
    """

    frequency: typing.Optional[GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetailsFrequency] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
