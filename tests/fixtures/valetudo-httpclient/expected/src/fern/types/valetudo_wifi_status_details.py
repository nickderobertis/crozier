

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_wifi_status_details_frequency import ValetudoWifiStatusDetailsFrequency


class ValetudoWifiStatusDetails(UniversalBaseModel):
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

    frequency: typing.Optional[ValetudoWifiStatusDetailsFrequency] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
