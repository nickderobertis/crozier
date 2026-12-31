

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItemDetails(UniversalBaseModel):
    ssid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Wireless network name
    """

    signal: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
