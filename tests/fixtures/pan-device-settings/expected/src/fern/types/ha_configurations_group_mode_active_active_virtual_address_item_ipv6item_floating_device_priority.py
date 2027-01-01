

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloatingDevicePriority(UniversalBaseModel):
    """
    Device priority settings for failover
    """

    device0: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="device_0"),
        pydantic.Field(alias="device_0", description="Priority value for device 0"),
    ] = None
    """
    Priority value for device 0
    """

    device1: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="device_1"),
        pydantic.Field(alias="device_1", description="Priority value for device 1"),
    ] = None
    """
    Priority value for device 1
    """

    failover_on_link_down: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Failover when link goes down
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
